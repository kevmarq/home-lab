#!/bin/bash
# Runs on the laptop server (pve). Creates container 109 and installs everything in it.
set -euo pipefail
cd "$(dirname "$0")"
if ! pct status 109 >/dev/null 2>&1; then
  if ping -c2 -W1 192.168.88.236 >/dev/null 2>&1; then echo "STOP: .236 is already used"; exit 1; fi
  pct create 109 local:vztmpl/debian-13-standard_13.6-1_amd64.tar.zst --hostname netreport --unprivileged 1 --features nesting=1 \
    --cores 2 --memory 1024 --swap 512 --rootfs local-lvm:8 --onboot 1 \
    --net0 name=eth0,bridge=vmbr0,ip=192.168.88.236/24,gw=192.168.88.1 --nameserver 192.168.88.1
fi
pct status 109 | grep -q running || pct start 109; sleep 6
cp /root/router-upgrade/known known_hosts
tar cf - . | pct exec 109 -- bash -c 'mkdir -p -m 700 /root/netreport && tar xf - -C /root/netreport'
pct exec 109 -- bash /root/netreport/install.sh
