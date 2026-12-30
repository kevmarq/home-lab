(
O=192.168.88.249; N=192.168.88.230; G=192.168.88.1; B=vmbr0
F=/etc/network/interfaces; H=/etc/hosts; D=/root/ip-change
stop(){ echo "STOP: $1. Nothing changed"; exit 1; }
[ "$(hostname)" = pve ] || stop "this is not pve"
case "$SSH_CONNECTION" in *" $N "*) ;; *) stop "connect Termius to $N first";; esac
[ ! -e $F.new ] || stop "a network change is already waiting in Proxmox"
[ "$(grep -cE "^[[:space:]]*address $O/24[[:space:]]*$" $F)" = 1 ] || stop "unexpected $F"
[ "$(grep -cE "^$O[[:space:]]" $H)" = 1 ] || stop "unexpected $H"
mkdir -p $D && cp $F $D/interfaces.old && cp $H $D/hosts.old || stop "backup failed"
sed "s|address $O/24|address $N/24|" $F > $D/interfaces.new
sed "s|^$O|$N|" $H > $D/hosts.new
echo "=== PREVIEW"
diff $F $D/interfaces.new; diff $H $D/hosts.new
read -rp "Type yes to apply: " A
[ "$A" = yes ] || { echo "Nothing changed"; exit 0; }
cat > $D/go.sh <<X
cp $D/interfaces.new $F; cp $D/hosts.new $H
ip addr del $O/24 dev $B
ip addr replace $N/24 dev $B
ip route replace default via $G dev $B proto kernel onlink
X
cat > $D/back.sh <<X
cp $D/interfaces.old $F; cp $D/hosts.old $H
ip addr del $N/24 dev $B
ip addr replace $O/24 dev $B
ip addr replace $N/24 dev $B
ip route replace default via $G dev $B proto kernel onlink
X
systemctl stop ip-back.timer 2>/dev/null
systemd-run -q --collect --unit=ip-back --on-active=180 bash $D/back.sh || stop "could not set the automatic undo"
systemd-run -q --collect --wait bash $D/go.sh
echo "=== CHECK"; ip -4 -br addr show dev $B; ip route show default
ping -c2 -W2 $G >/dev/null && echo "router OK" || echo "router FAILED"
ping -c2 -W2 1.1.1.1 >/dev/null && echo "internet OK" || echo "internet FAILED"
read -t 120 -rp "If both are OK, type keep (else it undoes itself): " K
if [ "$K" = keep ] && systemctl stop ip-back.timer; then
  systemctl disable --now second-address 2>/dev/null; rm -f /etc/systemd/system/second-address.service; systemctl daemon-reload
  ip addr replace $N/24 dev $B; ip route replace default via $G dev $B proto kernel onlink
  systemctl restart pvebanner 2>/dev/null
  echo "KEPT: the laptop is now $N"
else echo "NOT KEPT: it goes back to $O within 3 minutes"; fi
)
