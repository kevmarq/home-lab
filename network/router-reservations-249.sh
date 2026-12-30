(
stop(){ echo "STOP: $1. Nothing changed"; exit 1; }
[ -f /etc/openwrt_release ] || stop "this is not the router"
[ -z "$(uci changes dhcp)" ] || stop "unsaved router changes exist"
sec(){ uci show dhcp | grep -i "\.mac='$1'" | sed 's/\.mac=.*//'; }
P=$(sec c0:18:50:5e:f4:e6); A=$(sec 84:06:fa:dd:3b:a0)
[ "$(uci -q get $P.ip)" = 192.168.88.249 ] || stop "pve entry not as expected"
[ "$(uci -q get $A.ip)" = 192.168.88.248 ] || stop "access point entry not as expected"
if uci show dhcp | grep -q "'192.168.88.230'"; then stop ".230 is already used"; fi
echo "=== PREVIEW"
echo "$(uci -q get $P.name): .249 -> .230"
echo "$(uci -q get $A.name): .248 -> .249"
echo "=== Other router settings that mention .249"
uci show | grep -F 192.168.88.249 | grep -vF "$P.ip=" || echo none
read -rp "Type yes to apply: " Y
[ "$Y" = yes ] || { echo "Nothing changed"; exit 0; }
cp /etc/config/dhcp /root/dhcp.before-230 || stop "backup failed"
uci set $P.ip=192.168.88.230 && uci set $A.ip=192.168.88.249 && uci commit dhcp && /etc/init.d/dnsmasq reload || { echo FAILED; exit 1; }
echo "=== RESULT"; uci show dhcp | grep -E "88\.(230|248|249)'"
sleep 3; pidof dnsmasq >/dev/null && nslookup openwrt.org 127.0.0.1 >/dev/null && echo "DONE: router OK" || echo "CHECK: name lookup failed"
)
