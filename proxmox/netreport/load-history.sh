#!/bin/bash
# Runs on the laptop server, once: loads history.om into container 109. Keeps a copy of the old data first.
set -euo pipefail
cd /root/netreport
python3 pkg/history.py make < /dev/null
pct push 109 history.om /root/netreport/history.om; pct push 109 meter_start.json /etc/netreport/meter_start.json --perms 644
cat > /tmp/l.sh <<'S'
set -euo pipefail
[ ! -e /root/netreport/history-loaded ] || { echo "already loaded"; exit 1; }
T=$(awk -F'"' '/^ARGS/{print $2}' /etc/default/prometheus); D=/var/lib/prometheus/metrics2
[ -d $D/wal ] || { echo "Prometheus folder not found"; exit 1; }
rm -rf /root/netreport/blocks; mkdir /root/netreport/blocks
promtool tsdb create-blocks-from --max-block-duration=1000h openmetrics -q /root/netreport/history.om /root/netreport/blocks
n=$(ls /root/netreport/blocks | wc -l); [ "$n" -gt 5 ]
systemctl stop prometheus netreport
tar czf /root/netreport/prometheus-before-history.tar.gz -C $D .
cp -n /etc/default/prometheus /root/netreport/prometheus-default-before-history
sed -i 's/retention.time=400d/retention.time=3650d/; s/retention.size=4GB/retention.size=5GB/' /etc/default/prometheus
chown -R prometheus: /root/netreport/blocks; mv /root/netreport/blocks/* $D/
touch /root/netreport/history-loaded; rm -rf /root/netreport/blocks /root/netreport/history.om
systemctl start prometheus; sleep 5; systemctl start netreport; systemctl is-active prometheus netreport; echo "$n blocks loaded"; du -sh $D; df -h / | tail -1
S
pct push 109 /tmp/l.sh /root/netreport/load.sh; rm /tmp/l.sh; pct exec 109 -- bash /root/netreport/load.sh < /dev/null
