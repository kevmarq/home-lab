#!/usr/bin/env bash
# Rebuild the PALECO rate reader container. Run on the laptop server as root,
# from this folder:   bash install.sh           (preview only)
#                     bash install.sh --apply   (build it)
set -euo pipefail
cd "$(dirname "$0")"

CTID="${CTID:-106}"
STORAGE="${STORAGE:-local-lvm}"
TEMPLATE="${TEMPLATE:-$(pveam list local | awk '/debian-13-standard.*_amd64/{print $1}' | sort -V | tail -1)}"

[ -n "$TEMPLATE" ] || { echo "No Debian 13 template. Run: pveam update; pveam available | grep debian-13"; exit 1; }
if pct status "$CTID" >/dev/null 2>&1 || qm status "$CTID" >/dev/null 2>&1; then
  echo "Number $CTID is already used. Nothing changed. Choose another: CTID=110 bash install.sh"; exit 1
fi

echo "Will create container $CTID (paleco-rate): 1 core, 256 MB memory, 3 GB disk on $STORAGE"
echo "Template: $TEMPLATE"
[ "${1:-}" = "--apply" ] || { echo "Preview only. Add --apply to build it."; exit 0; }

# The webhook_id is private. Find it in Home Assistant: the automation
# "Energy: Auto-update PALECO rate" -> When -> Webhook.
read -rsp "Webhook ID (typing is hidden): " HOOK; echo
[[ "$HOOK" =~ ^[A-Za-z0-9_-]{16,}$ ]] || { echo "That does not look like a webhook ID. Nothing changed."; exit 1; }
read -rp "Last month already in Home Assistant (YYYY-MM): " MONTH
[[ "$MONTH" =~ ^20[0-9]{2}-(0[1-9]|1[0-2])$ ]] || { echo "Wrong month format. Nothing changed."; exit 1; }
read -rp "Current rate (example 12.9578): " RATE
[[ "$RATE" =~ ^[0-9]{1,2}\.[0-9]{4}$ ]] || { echo "Wrong rate format. Nothing changed."; exit 1; }

pct create "$CTID" "$TEMPLATE" --hostname paleco-rate --cores 1 --memory 256 --swap 256 \
  --rootfs "$STORAGE:3" --net0 name=eth0,bridge=vmbr0,ip=dhcp --unprivileged 1 \
  --features nesting=1 --onboot 1 --timezone Asia/Manila --tags automation \
  --description "Reads the monthly PALECO rate and sends it to Home Assistant. See home-lab/proxmox/paleco-rate"
pct start "$CTID"
sleep 10
pct exec "$CTID" -- bash -c 'export DEBIAN_FRONTEND=noninteractive
  apt-get update -qq
  apt-get install -y -qq --no-install-recommends tesseract-ocr python3-pil ca-certificates
  useradd -r -M -s /usr/sbin/nologin paleco
  install -d -o paleco /var/lib/paleco-rate'

pct push "$CTID" paleco_rate.py /usr/local/bin/paleco_rate.py --perms 755
pct push "$CTID" paleco-rate.service /etc/systemd/system/paleco-rate.service --perms 644
pct push "$CTID" paleco-rate.timer /etc/systemd/system/paleco-rate.timer --perms 644
printf 'WEBHOOK_URL=http://192.168.88.245:8123/api/webhook/%s\n' "$HOOK" |
  pct exec "$CTID" -- bash -c 'umask 077; cat > /etc/paleco-rate.env'
printf '{"month":"%s","rate":%s,"last_ok":%s}\n' "$MONTH" "$RATE" "$(date +%s)" |
  pct exec "$CTID" -- bash -c 'cat > /var/lib/paleco-rate/state.json; chown paleco /var/lib/paleco-rate/state.json'

echo "Reading the 3 newest pictures (nothing is sent):"
pct exec "$CTID" -- python3 /usr/local/bin/paleco_rate.py --test 3
pct exec "$CTID" -- systemctl daemon-reload
pct exec "$CTID" -- systemctl enable --now paleco-rate.timer
echo "Done. Next check:"
pct exec "$CTID" -- systemctl list-timers paleco-rate.timer --no-pager
