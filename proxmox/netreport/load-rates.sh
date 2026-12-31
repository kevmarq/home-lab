#!/bin/bash
# Runs on the laptop server, once: adds the past PALECO rates to container 109.
set -euo pipefail
cd /root/netreport/pkg
R=$(pct exec 109 -- curl -s http://127.0.0.1:9105/metrics < /dev/null | awk '/^home_rate_php /{print $2}'); [ -n "$R" ]
python3 rates.py "$R"; pct push 109 rates.om /root/netreport/rates.om; rm rates.om
cat > /tmp/l.sh <<'S'
set -euo pipefail
[ ! -e /root/netreport/rates-loaded ] || { echo "already loaded"; exit 1; }
cd /root/netreport; rm -rf blocks; mkdir blocks
promtool tsdb create-blocks-from --max-block-duration=1000h openmetrics -q rates.om blocks
n=$(ls blocks | wc -l); [ "$n" -gt 5 ]
chown -R prometheus: blocks; systemctl stop prometheus; mv blocks/* /var/lib/prometheus/metrics2/; touch rates-loaded; rm -rf blocks rates.om
systemctl start prometheus; systemctl restart netreport; sleep 5; systemctl is-active prometheus netreport; echo "$n blocks loaded, current rate used after the last bill"
S
pct push 109 /tmp/l.sh /root/netreport/load-rates.sh; rm /tmp/l.sh; pct exec 109 -- bash /root/netreport/load-rates.sh < /dev/null
