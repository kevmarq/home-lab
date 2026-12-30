(
set -ex
ID=108; IP=192.168.88.235
if pct config $ID | grep "arch: arm64" && pct config $ID | grep "hostname: desktop"; then
  pct stop $ID || true
  pct destroy $ID --purge
  pveam remove local:vztmpl/debian-13-standard_13.6-1_arm64.tar.zst || true
fi
if pct status $ID; then
  pct config $ID | grep "hostname: desktop"
  pct set $ID --memory 4096
  pct start $ID || true
else
  if ping -c1 -W1 $IP; then echo "$IP is already in use"; exit 1; fi
  pveam update
  T=$(pveam available --section system | awk '/debian-13-standard.*_amd64/{print $2}' | sort -V | tail -1)
  pveam download local $T
  pct create $ID local:vztmpl/$T --hostname desktop --cores 2 --memory 4096 --swap 512 --rootfs local-lvm:24 --unprivileged 1 --features nesting=1 --onboot 1 --nameserver 192.168.88.1 --net0 name=eth0,bridge=vmbr0,ip=$IP/24,gw=192.168.88.1
  pct start $ID
fi
sleep 10
pct exec $ID -- bash -c '
set -ex
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y xfce4 xfce4-terminal dbus-x11 xrdp xorgxrdp firefox-esr sudo curl gnupg git gnome-keyring libpam-gnome-keyring
id kevin || adduser --disabled-password --gecos "" kevin
adduser kevin sudo
adduser xrdp ssl-cert
echo startxfce4 > /home/kevin/.xsession
chown kevin: /home/kevin/.xsession
K=/usr/share/keyrings/claude-desktop-archive-keyring.asc
curl -fsSLo $K https://downloads.claude.ai/claude-desktop/key.asc
gpg --show-keys $K | grep 31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE
echo "deb [arch=amd64,arm64 signed-by=$K] https://downloads.claude.ai/claude-desktop/apt/stable stable main" > /etc/apt/sources.list.d/claude-desktop.list
apt-get update
apt-get install -y --no-install-recommends claude-desktop
runuser -l kevin -c "curl -fsSL https://claude.ai/install.sh | bash"
grep -q .local/bin /home/kevin/.bashrc || echo "export PATH=\$HOME/.local/bin:\$PATH" >> /home/kevin/.bashrc
systemctl enable xrdp
systemctl restart xrdp
'
until pct exec $ID -- passwd kevin; do :; done
echo "DONE: open $IP in Windows App, user kevin"
)
