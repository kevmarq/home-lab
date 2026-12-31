# Internet use in Home Assistant

> **Changed 31 Dec 2026:** the sender no longer runs on the router. The [netreport container](../../proxmox/netreport/README.md) sends the same readings. The router script and schedule below are kept for reference. Per-device use is there too.

> ### 💬 In plain words
> Home Assistant now has an **Internet** page (the 🌐 globe icon on Overview). It shows how fast the internet is being used right now, and how much data we used today and this month. If the internet feels slow, look there first: a high download number means something at home is using it.

```mermaid
flowchart LR
    G["🌐 Globe internet"] <--> R["📶 Main router<br/>counts all internet traffic"]
    R -- "every 15 seconds" --> H["🏡 Home Assistant<br/>speed · today · this month"]
    H --> P["📱 Internet page"]
```

## What it shows

| Reading | Meaning |
|---|---|
| Download / Upload | Average speed over the last 15 seconds, for the whole house. Short bursts look smaller than on a speed test |
| Today / This month | Download plus upload, in GB. Counting started 2026-12-29 at 18:36 |
| GB per day | Bar for each day. Fills in over time |

**Not included:** traffic that stays at home (cameras to the NVR), and anything connected directly to the Globe modem. It cannot tell **which** device is using the internet.

## Where things are

| What | Where |
|---|---|
| Program | router, `/usr/bin/ha-bandwidth` ([copy](ha-bandwidth)) |
| Schedule | router, `/etc/crontabs/root`, every 15 seconds (LuCI → System → Scheduled Tasks) |
| Private Home Assistant address | router, `/etc/ha-bandwidth.conf`, and `secrets.yaml` in Home Assistant. **Never put it in this repo** |
| Sensors | `configuration.yaml` in Home Assistant ([copy](homeassistant.yaml); the first part goes under `utility_meter:`) |

- No router password is stored in Home Assistant, and nothing new was opened on the router.
- The program and its address are listed in `/etc/sysupgrade.conf`, so a router upgrade that keeps settings keeps them.
- The router log level for scheduled jobs is 9, so a line is not logged every minute.
- Software flow offloading is on. The counter is still right: a 140 MB test file added 147 MB (network overhead and other devices). A per-device counter such as `nlbwmon` would miss traffic unless offloading is turned off.

## Commands (router shell)

```sh
ha-bandwidth --test   # show the numbers, send nothing
ha-bandwidth          # send now
crontab -l            # show the schedule
```

## Change how often it updates

On the router page, **System → Scheduled Tasks**, use one of these lines and press **Save**:

```
* * * * * for i in 0 15 15 15; do sleep $i; /usr/bin/ha-bandwidth; done   # every 15 seconds (now)
* * * * * for i in 0 30; do sleep $i; /usr/bin/ha-bandwidth; done         # every 30 seconds
* * * * * /usr/bin/ha-bandwidth                                           # every minute
```

Leave out the `#` note. Do not go below 10 seconds: under 5, the speed shows as 0.

## Install again (after a router reset)

```sh
# from the home-lab folder, on a computer that can sign in to the router
ssh root@192.168.88.1 'cat > /usr/bin/ha-bandwidth && chmod 755 /usr/bin/ha-bandwidth' < network/bandwidth/ha-bandwidth
ssh root@192.168.88.1
# then, on the router (take <private id> from secrets.yaml in Home Assistant):
umask 077; echo 'URL=http://192.168.88.245:8123/api/webhook/<private id>' > /etc/ha-bandwidth.conf
printf '%s\n' /usr/bin/ha-bandwidth /etc/ha-bandwidth.conf >> /etc/sysupgrade.conf
echo '* * * * * for i in 0 15 15 15; do sleep $i; /usr/bin/ha-bandwidth; done' >> /etc/crontabs/root
uci set system.@system[0].cronloglevel=9; uci commit system
/etc/init.d/cron enable; /etc/init.d/cron restart
```

## Turn it off

1. On the router: `sed -i '/ha-bandwidth/d' /etc/crontabs/root; /etc/init.d/cron restart`
2. In Home Assistant: delete the Internet page, remove the lines from `configuration.yaml`, then restart. The originals are next to it as `configuration.yaml.bak-20261229`, `secrets.yaml.bak-20261229` and `lovelace.lovelace.bak-20261229`.
