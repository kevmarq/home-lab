(
IP=192.168.88.230; U=/etc/systemd/system/second-address.service
if [ "$(hostname)" != pve ]; then echo "STOP: this is not pve"; exit 1; fi
if [ ! -x /usr/bin/ip ]; then echo "STOP: /usr/bin/ip not found"; exit 1; fi
if ! ip -4 addr show dev vmbr0 | grep -q "inet $IP/" && ping -c2 -W1 $IP >/dev/null; then echo "STOP: another device uses $IP"; exit 1; fi
T="[Unit]
Description=Second address $IP on vmbr0
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/bin/ip addr replace $IP/24 dev vmbr0

[Install]
WantedBy=multi-user.target"
echo "=== PREVIEW: addresses now"; ip -4 -br addr show dev vmbr0
echo "=== PREVIEW: will create $U"; echo "$T"
read -rp "Type yes to apply: " A
if [ "$A" != yes ]; then echo "Nothing changed"; exit 0; fi
echo "$T" > $U && systemctl daemon-reload && systemctl enable --now second-address.service || { echo "FAILED"; exit 1; }
echo "=== RESULT"; systemctl is-enabled second-address; systemctl is-active second-address; ip -4 -br addr show dev vmbr0
)
