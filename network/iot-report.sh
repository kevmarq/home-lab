(
[ -f /etc/openwrt_release ] || { echo "STOP: this is not the router"; exit 1; }
W=/tmp/iot-report; mkdir -p $W; logread > $W/log; : > $W/st; : > $W/rows
for i in $(iwinfo | awk '/ESSID/{print $1}'); do
  n=$(iwinfo $i info | sed -n 's/.*ESSID: "\(.*\)".*/\1/p')
  iwinfo $i assoclist | awk -v n="$n" '/dBm/{print tolower($1),$2,n}' >> $W/st
done
uci show dhcp | tr -d "'" | awk -F= '
 /@host\[.*\.(name|mac|ip)=/{split($1,a,"]");k=a[1];f=a[2];sub(/^\./,"",f);v[k,f]=$2;s[k]=1}
 END{for(k in s){split(v[k,"mac"],m," ");print v[k,"ip"],tolower(m[1]),v[k,"name"]}}' |
 awk '{split($1,p,".");o=p[4];if((o>=31&&o<=38)||(o>=60&&o<=86)||o==246||o==250)print}' | sort -t. -k4n > $W/dev
echo "Checking $(wc -l < $W/dev) devices, about 2 minutes..."
while read -r ip mac name; do
  s=$(grep "^$mac " $W/st | head -1); sig=$(echo "$s" | awk '{print $2}'); net=$(echo "$s" | awk '{print $3}')
  d=$(grep -ic "AP-STA-DISCONNECTED $mac" $W/log)
  ip neigh flush to $ip dev br-lan >/dev/null 2>&1; r=NO
  for t in 1 2; do ping -c2 -W2 $ip </dev/null >/dev/null 2>&1 && { r=ok; break; }; done
  if [ -n "$s" ] && [ $r = ok ]; then c=OK; elif [ -n "$s" ]; then c=DEAF; elif [ $r = ok ]; then c=UPSTAIRS; else c=OFFLINE; fi
  [ $c = OK ] && [ "$d" -ge 5 ] && c=DROPS; [ $c = OK ] && [ "$sig" -le -72 ] && c=WEAK
  printf '%-8s %-4s %4s %4sx %-11.11s %.11s\n' $c ".${ip##*.}" "${sig:--}" "$d" "${net:--}" "$name" >> $W/rows
done < $W/dev
{ echo "=== PROBLEMS (state, address, signal, drops, wifi)"
grep -v '^OK ' $W/rows | sort -k1,1 -k4,4nr
echo "=== HEALTHY: $(grep -c '^OK ' $W/rows) of $(wc -l < $W/dev)"
echo "=== ROUTER"
echo "log from $(head -1 $W/log | awk '{print $2,$3,$4}') to $(date '+%b %d %H:%M')"
uptime | sed 's/^ *//'
echo "wifi restarts: $(grep -c 'AP-ENABLED' $W/log)  chip errors: $(grep -icE 'mt79.*(timeout|restart|reset)' $W/log)  cable drops: $(grep -icE 'link is down' $W/log)  out of memory: $(grep -icE 'out of memory|oom-kill' $W/log)"
echo "drop reasons:"; grep hostapd $W/log | grep -oE 'due to [a-z A-Z0-9]*|did not acknowledge [a-z ]*|EAPOL-4WAY-HS[A-Z-]*|AP-STA-POSSIBLE-PSK-MISMATCH' | sort | uniq -c | sort -rn | head -6
echo "busiest drop times:"; grep AP-STA-DISCONNECTED $W/log | awk '{print $2,$3,substr($4,1,5)}' | uniq -c | sort -rn | head -4
echo "=== END"; } | tee $W/report.txt
)
