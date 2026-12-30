#!/usr/bin/env bash
# Debian 13 + Xfce + xrdp as a VM on the Proxmox laptop (pve).
#   bash install.sh           preview only, changes nothing
#   bash install.sh --apply   build it (asks for confirmation and a password)
set -euo pipefail

VMID=${VMID:-108}
NAME=${NAME:-desktop}
VMUSER=${VMUSER:-kevin}
IP=${IP:-192.168.88.235}
GW=192.168.88.1
STORAGE=${STORAGE:-local-lvm}
CORES=2 MEM=3072 DISK=32G
IMG=debian-13-generic-amd64.qcow2
URL=https://cloud.debian.org/images/cloud/trixie/latest
CACHE=/var/lib/vz/template/cache

say() { printf '%s\n' "$*"; }
die() { printf 'STOP: %s\n' "$*" >&2; exit 1; }

[ "$(id -u)" = 0 ] || die "run this as root on the Proxmox laptop"
command -v qm >/dev/null || die "this is not a Proxmox server"
[ "$(hostname)" = pve ] || die "expected host 'pve', this is '$(hostname)'"
[ ! -e "/etc/pve/qemu-server/$VMID.conf" ] && [ ! -e "/etc/pve/lxc/$VMID.conf" ] || die "number $VMID is already used"
pvesm status --storage "$STORAGE" >/dev/null 2>&1 || die "storage $STORAGE not found"
if ping -c 2 -W 1 "$IP" >/dev/null 2>&1 || [[ $(ip neigh show "$IP") == *lladdr* ]]; then
  die "address $IP is already in use"
fi

say "This will create:"
say "  VM $VMID '$NAME': Debian 13, Xfce, xrdp, Firefox"
say "  $CORES cores, $MEM MB memory, $DISK disk on $STORAGE"
say "  Address $IP (set inside the VM), starts with the laptop"
say "  Login user: $VMUSER"
say "It does not change Home Assistant or the containers."
say "Undo: qm stop $VMID; qm destroy $VMID --purge"
free -m | awk '/^Mem:/ {print "Free memory on the laptop now: " $7 " MB"}'

if [ "${1:-}" != --apply ]; then
  say "PREVIEW ONLY. Nothing was changed. Add --apply to build it."
  exit 0
fi

read -r -p "Type yes to build it: " ok
[ "$ok" = yes ] || die "cancelled, nothing was changed"
while :; do
  read -r -s -p "New password for $VMUSER (10+ characters): " P1; echo
  read -r -s -p "Again: " P2; echo
  if [ "$P1" != "$P2" ]; then say "They do not match."; continue; fi
  if [ "${#P1}" -lt 10 ]; then say "Too short."; continue; fi
  break
done

say "== 1/4 Download and check Debian"
mkdir -p "$CACHE"; cd "$CACHE"
wget -q "$URL/SHA512SUMS" -O debian13.SHA512SUMS
SUM=$(awk -v f="$IMG" '$2 == f {print $1}' debian13.SHA512SUMS)
[ -n "$SUM" ] || die "checksum for $IMG not found"
if ! echo "$SUM  $IMG" | sha512sum -c --status 2>/dev/null; then
  wget -q --show-progress "$URL/$IMG" -O "$IMG"
  echo "$SUM  $IMG" | sha512sum -c --status || die "download is damaged"
fi

say "== 2/4 Create the VM"
KEYDIR=$(mktemp -d)
trap 'rm -rf "$KEYDIR"' EXIT
ssh-keygen -q -t ed25519 -N '' -C debian-desktop-setup -f "$KEYDIR/key"
trap 'rm -rf "$KEYDIR"; say "Did not finish. To remove it: qm stop $VMID; qm destroy $VMID --purge"' EXIT
qm create "$VMID" --name "$NAME" --ostype l26 --cores "$CORES" --cpu host \
  --memory "$MEM" --balloon 1024 --net0 virtio,bridge=vmbr0 \
  --scsihw virtio-scsi-single --agent enabled=1 --onboot 1 --vga std --serial0 socket
qm set "$VMID" --scsi0 "$STORAGE:0,import-from=$CACHE/$IMG,discard=on,ssd=1,iothread=1"
qm disk resize "$VMID" scsi0 "$DISK"
qm set "$VMID" --ide2 "$STORAGE:cloudinit" --boot order=scsi0 --ciuser "$VMUSER" \
  --sshkeys "$KEYDIR/key.pub" --ipconfig0 "ip=$IP/24,gw=$GW" --nameserver "$GW"
qm start "$VMID"

SSH=(ssh -i "$KEYDIR/key" -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=5
     -o StrictHostKeyChecking=accept-new -o "UserKnownHostsFile=$KEYDIR/known" "$VMUSER@$IP")
say "== 3/4 Wait for the first start"
for n in $(seq 1 60); do
  if "${SSH[@]}" true 2>/dev/null; then break; fi
  [ "$n" -lt 60 ] || die "the VM did not answer at $IP"
  sleep 5
done
"${SSH[@]}" 'cloud-init status --wait >/dev/null || true'

say "== 4/4 Install the desktop (several minutes)"
"${SSH[@]}" 'sudo bash -s' <<EOF
set -e
export DEBIAN_FRONTEND=noninteractive
apt-get update -q
apt-get install -y -q xfce4 xfce4-terminal xorg dbus-x11 xrdp xorgxrdp firefox-esr qemu-guest-agent
adduser xrdp ssl-cert >/dev/null
adduser $VMUSER sudo >/dev/null
echo startxfce4 > /home/$VMUSER/.xsession
chown $VMUSER: /home/$VMUSER/.xsession
timedatectl set-timezone Asia/Manila
systemctl set-default multi-user.target
systemctl start qemu-guest-agent || true
systemctl enable xrdp
systemctl restart xrdp
systemctl is-active xrdp
EOF
printf '%s:%s\n' "$VMUSER" "$P1" | "${SSH[@]}" 'sudo chpasswd'
unset P1 P2
# From here on sudo asks for the password, and the setup key stops working.
# cloud-init is turned off so a later restart cannot lock the password again.
"${SSH[@]}" 'sudo sh -c "sed -i /debian-desktop-setup/d ~'"$VMUSER"'/.ssh/authorized_keys; rm -f /etc/sudoers.d/90-cloud-init-users; touch /etc/cloud/cloud-init.disabled"'
qm set "$VMID" --delete sshkeys >/dev/null

trap 'rm -rf "$KEYDIR"' EXIT
up=no
for n in $(seq 1 10); do
  if timeout 3 bash -c "</dev/tcp/$IP/3389" 2>/dev/null; then up=yes; break; fi
  sleep 2
done
if [ "$up" = yes ]; then
  say "DONE. Connect with Windows App to $IP as '$VMUSER'."
else
  die "built, but remote desktop does not answer on $IP:3389"
fi
