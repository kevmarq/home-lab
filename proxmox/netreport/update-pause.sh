#!/bin/bash
# Runs on the laptop server: adds the pause part to container 109 (31 Dec 2026).
set -euo pipefail
cd "$(dirname "$0")"
pct push 109 collector.py /usr/local/bin/netreport --perms 755
pct exec 109 -- sh -c '[ -f /etc/netreport/pause_key ] || ssh-keygen -q -t ed25519 -N "" -C netreport-pause -f /etc/netreport/pause_key; chown netreport: /etc/netreport/pause_key*'
{ tr -d '\n' < router-pause-key-prefix.txt; echo " $(pct exec 109 -- cat /etc/netreport/pause_key.pub)"; } > /root/netreport/pause-line.txt
echo READY
