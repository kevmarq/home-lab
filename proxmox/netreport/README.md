# Internet use per device (container 109, `netreport`)

> ### 💬 In plain words
> We can now see how much internet each phone, TV or computer uses: right now, today and this month. It shows **amounts only**, never which websites or apps. The router only counts. A small box on the laptop server keeps the history and draws the reports.

```mermaid
flowchart LR
    D["📱💻📺 Devices"] --> R["📶 Router<br/>counts data, nothing else"]
    R --> I["🌐 Internet"]
    C["📦 netreport .236<br/>reads the counters every 15 s"] -- "read-only key" --> R
    C --> G["📊 Grafana reports<br/>up to about 13 months"]
    C --> H["🏡 Home Assistant<br/>Internet Access page"]
```

## Use it

- **Live:** Home Assistant → *Internet Access*
- **Reports:** <http://192.168.88.236:3000> (home network). Pick dates at the top right, devices at the top left.
- **Home energy:** <http://192.168.88.236:3000/d/homeenergy>. See [31 Dec](../../changelog/2026-12-31-energy-in-grafana.md).
- **Sign-in:** user `admin`. Show the password on the laptop server: `pct exec 109 -- cat /root/grafana-login.txt`

## Where things are

| Where | What |
|---|---|
| Router | `/etc/netreport.nft` (counting) and `/etc/netpause.nft` ([pausing](../../network/internet-pause/README.md)), kept on upgrades. Two keys: one can only read the counters and the address list, one can only change the pause list. **No scripts, no schedules** |
| Container 109 | `/usr/local/bin/netreport` (collector), Prometheus (history), Grafana (reports). 1 GB memory, 8 GB disk |
| Home Assistant | `/config/netreport.yaml` ([copy](homeassistant.yaml)) and three automations: *send device names*, *send switches*, *new device joined* |
| Private, not in this repo | `/etc/netreport/key`, `/etc/netreport/webhook`, `/root/grafana-login.txt` in the container |

## Good to know

- Test on 31 Dec: router total 214.8 MB, our count 207.2 MB (96 %). The rest is packet overhead and the router itself. It counts fast-path traffic too.
- The rules are **not** part of the firewall on purpose: a mistake there could stop the firewall at start-up. If they disappear, the container loads them again (tested).
- After a router restart, traffic is not counted until the next reading (about 15 seconds).
- If the laptop is off, internet still works. The router keeps counting, and the amounts are added to the day it comes back.
- Devices upstairs are included. Traffic that stays at home is not.
- A phone that changes its Wi-Fi address appears as "New device".
- Only Home Assistant and the container itself may read the collector. Grafana needs a sign-in. The name page (port 80) is open to the home network and shows a device only its own name.
- To update the collector or the Home Assistant file: copy this folder to the laptop server and run `bash update.sh`, then restart `netreport` and Home Assistant.

## Install again

On the laptop server, with this folder copied there: `bash create.sh`. Then put `netreport.nft` in `/etc/` on the router, add the container's key with the text of [router-key-prefix.txt](router-key-prefix.txt) in front, and run `systemctl restart netreport` in the container.

## Turn it off

```sh
# laptop server
pct stop 109                      # pct destroy 109 deletes it and its history
# router
nft delete table netdev netreport; rm /etc/netreport.nft
sed -i '/netreport-read$/d' /etc/dropbear/authorized_keys; sed -i '/netreport.nft/d' /etc/sysupgrade.conf
```

Home Assistant: restore `configuration.yaml.bak-20261231` and restart. The house speed readings also come from this container; the old router sender is kept in `/root/netreport/old-bandwidth-sender.tar.gz` on the laptop server.
