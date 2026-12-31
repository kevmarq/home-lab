#!/bin/bash
# Runs inside the new container (Debian 13).
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
cd "$(dirname "$0")"
ln -sf /usr/share/zoneinfo/Asia/Manila /etc/localtime; echo Asia/Manila > /etc/timezone
apt-get -qq update; apt-get -qq -y install --no-install-recommends ca-certificates curl gnupg openssh-client python3 prometheus tzdata >/dev/null
install -d -m 755 /etc/apt/keyrings
curl -fsSL https://apt.grafana.com/gpg.key | gpg --dearmor --yes -o /etc/apt/keyrings/grafana.gpg
echo "deb [signed-by=/etc/apt/keyrings/grafana.gpg] https://apt.grafana.com stable main" > /etc/apt/sources.list.d/grafana.list
apt-get -qq update; apt-get -qq -y install --no-install-recommends grafana >/dev/null
id netreport >/dev/null 2>&1 || useradd -r -d /var/lib/netreport -s /usr/sbin/nologin netreport
install -d -o netreport -g netreport -m 700 /etc/netreport /var/lib/netreport
install -m 755 collector.py /usr/local/bin/netreport
install -o netreport -g netreport -m 600 devices.json known_hosts /etc/netreport/
[ -f /etc/netreport/key ] || ssh-keygen -q -t ed25519 -N '' -C netreport-read -f /etc/netreport/key
chown netreport: /etc/netreport/key*
cat > /etc/systemd/system/netreport.service <<'U'
[Unit]
Description=Reads internet use per device from the router
After=network-online.target
Wants=network-online.target
[Service]
User=netreport
ExecStart=/usr/local/bin/netreport
Restart=always
RestartSec=10
NoNewPrivileges=yes
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
ProtectSystem=strict
ReadWritePaths=/var/lib/netreport
[Install]
WantedBy=multi-user.target
U
cat > /etc/prometheus/prometheus.yml <<'P'
global: {scrape_interval: 15s}
scrape_configs:
  - job_name: netreport
    static_configs: [{targets: ['127.0.0.1:9105']}]
    metric_relabel_configs: [{action: labeldrop, regex: 'instance|job'}]
P
echo 'ARGS="--web.listen-address=127.0.0.1:9090 --storage.tsdb.retention.time=400d --storage.tsdb.retention.size=4GB"' > /etc/default/prometheus
cat > /etc/grafana/provisioning/datasources/netreport.yaml <<'G'
apiVersion: 1
datasources: [{name: netreport, uid: netreport, type: prometheus, url: 'http://127.0.0.1:9090', isDefault: true, jsonData: {timeInterval: 15s}}]
G
cat > /etc/grafana/provisioning/dashboards/netreport.yaml <<'G'
apiVersion: 1
providers: [{name: netreport, type: file, allowUiUpdates: true, options: {path: /var/lib/grafana/dashboards}}]
G
install -d -o grafana -g grafana /var/lib/grafana/dashboards
install -o grafana -g grafana -m 644 grafana/netreport.json /var/lib/grafana/dashboards/
if [ ! -f /root/grafana-login.txt ]; then
  umask 077; p=$(head -c 18 /dev/urandom | base64 | tr -d '/+='); printf 'user: admin\npassword: %s\n' "$p" > /root/grafana-login.txt
  mkdir -p /etc/systemd/system/grafana-server.service.d
  cat > /etc/systemd/system/grafana-server.service.d/netreport.conf <<G
[Service]
Environment=GF_SECURITY_ADMIN_PASSWORD=$p
Environment=GF_ANALYTICS_REPORTING_ENABLED=false
Environment=GF_USERS_ALLOW_SIGN_UP=false
Environment=GF_DASHBOARDS_DEFAULT_HOME_DASHBOARD_PATH=/var/lib/grafana/dashboards/netreport.json
G
fi
systemctl daemon-reload; systemctl enable -q netreport prometheus grafana-server; systemctl restart prometheus grafana-server
echo INSTALLED
