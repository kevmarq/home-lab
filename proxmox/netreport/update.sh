#!/bin/bash
# Runs on the laptop server: puts the current collector into container 109, and the package into Home Assistant (not loaded until restart).
set -euo pipefail
cd "$(dirname "$0")"
pct exec 109 -- sh -c 'cp -n /var/lib/netreport/state.json /root/netreport/state-before-dynamic.json; cp -n /usr/local/bin/netreport /root/netreport/netreport-before-dynamic' < /dev/null
pct push 109 collector.py /usr/local/bin/netreport --perms 755
pct push 109 bills.json /etc/netreport/bills.json --perms 644
for g in grafana/*.json; do pct push 109 "$g" "/var/lib/grafana/dashboards/$(basename "$g")" --perms 644; done
pct exec 109 -- sh -c 'mkdir -p /etc/systemd/system/netreport.service.d; printf "[Service]\nAmbientCapabilities=CAP_NET_BIND_SERVICE\nCapabilityBoundingSet=CAP_NET_BIND_SERVICE\n" > /etc/systemd/system/netreport.service.d/port80.conf; systemctl daemon-reload' < /dev/null
{ tr -d '\n' < router-key-prefix.txt; echo " $(pct exec 109 -- cat /etc/netreport/key.pub < /dev/null)"; } > /root/netreport/read-line.txt
python3 - <<'P'
import json,subprocess
D='/mnt/data/supervisor/homeassistant'
def g(cmd,inp=None):
    a=['qm','guest','exec','100']+(['--pass-stdin','1'] if inp is not None else [])+['--','sh','-c',cmd]
    r=json.loads(subprocess.run(a,input=inp if inp is not None else '',capture_output=True,text=True).stdout)
    assert r.get('exitcode')==0 and not r.get('out-truncated'),r
    return r.get('out-data','')
cur=g(f'cat {D}/configuration.yaml'); base=g(f'cat {D}/configuration.yaml.bak-20261231')
if 'packages:' in cur: print('configuration already uses the package')
else:
    assert cur.startswith(base) and '# Internet use per device, from the netreport container' in cur[len(base):len(base)+80], 'configuration.yaml was changed by someone else: stopped'
    new=base.rstrip('\n')+'\n\n# Internet use and pause per device (netreport container)\nhomeassistant:\n  packages:\n    netreport: !include netreport.yaml\n'
    g(f'cp -n {D}/configuration.yaml {D}/configuration.yaml.bak-20261231c; cat > {D}/c.new && mv {D}/c.new {D}/configuration.yaml',new)
pkg=open('homeassistant.yaml').read()
for i in range(0,len(pkg),30000): g(f'cat {">" if i==0 else ">>"} {D}/netreport.new',pkg[i:i+30000])
assert int(g(f'wc -c < {D}/netreport.new'))==len(pkg.encode()); g(f'mv {D}/netreport.new {D}/netreport.yaml'); print('home assistant files ready')
P
echo READY
