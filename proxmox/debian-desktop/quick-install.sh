(
set -e
ID=108; IP=192.168.88.235; U=kevin
if ping -c1 -W1 $IP >/dev/null; then echo "$IP is already in use"; exit 1; fi
pveam update
T=$(pveam available --section system | awk '/debian-13-standard/{print $2}' | sort -V | tail -1)
pveam download local $T
pct create $ID local:vztmpl/$T --hostname desktop --cores 2 --memory 3072 --swap 512 --rootfs local-lvm:16 --unprivileged 1 --features nesting=1 --onboot 1 --nameserver 192.168.88.1 --net0 name=eth0,bridge=vmbr0,ip=$IP/24,gw=192.168.88.1
pct start $ID; sleep 10
pct exec $ID -- bash -c "set -e; export DEBIAN_FRONTEND=noninteractive; apt-get update; apt-get install -y xfce4 xfce4-terminal dbus-x11 xrdp xorgxrdp firefox-esr sudo; adduser --disabled-password --gecos '' $U; adduser $U sudo; adduser xrdp ssl-cert; echo startxfce4 > /home/$U/.xsession; chown $U: /home/$U/.xsession; systemctl enable xrdp; systemctl restart xrdp"
echo "Choose a password for $U:"
until pct exec $ID -- passwd $U; do :; done
echo "DONE: open $IP in Windows App, user $U"
)
