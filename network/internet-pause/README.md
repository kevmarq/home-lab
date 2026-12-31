# Internet pause dashboard

> ### 💬 In plain words
> In Home Assistant, the *Internet Access* page has one internet switch per phone, tablet, TV and computer. Switch it off and that device has no internet, even with a VPN. It can still use things at home. Cameras, smart plugs and the inverter cannot be paused.
>
> **Status: working since 31 Dec 2026, 16:58.**

```mermaid
flowchart LR
    U["🧑 Switch in<br/>Home Assistant"] --> C["📦 netreport .236"]
    C -- "key that can only<br/>change the pause list" --> R["📶 Router"]
    R -- "paused" --> X["❌ Internet"]
    R -- "always" --> H["🏠 Things at home"]
```

## Rules

- Works within a second or two. The status box on the page updates within 15 seconds.
- Devices are recognised by hardware (MAC) address. **No static IP needed.** Phones must use a *Fixed* Wi-Fi address, not *Rotating*.
- Only the 19 switches below can be paused. The container refuses anything else.
- The block sits before the router's fast path, so a playing video stops too. It is separate from the firewall.
- If Home Assistant or the laptop is off, paused devices **stay** paused. If the router restarts, everyone has internet until the container sends the list again (up to a minute; longer if the laptop is off).
- Paused devices keep their Wi-Fi and home address.

## Tested on the real router, 31 Dec

| Test | Result |
|---|---|
| Pause during a 99 MB download (container 109) | Download stopped at once |
| Home Assistant while paused | Reachable |
| Resume | Download continued and finished |
| Switch on the page | List on the router changed |
| Asking to pause the freezer plug and inverter (test copy) | Refused |

## Not covered

- Mobile data, and the Globe modem's own Wi-Fi if it is on
- A phone that changes its Wi-Fi address. "New devices need approval" is not built yet
- Schedules and "allow 30 minutes" are not built yet

## Emergency: give everyone internet

1. On the page: *Internet on for all*
2. If that does not work, on the router: `nft delete table netdev netpause`. The container puts it back within a minute, so also stop it on the laptop server: `pct stop 109`

## Turn it off for good

```sh
# router
sed -i '/netreport-pause$/d' /etc/dropbear/authorized_keys; sed -i '/netpause.nft/d' /etc/sysupgrade.conf
nft delete table netdev netpause; rm /etc/netpause.nft
```

Then in Home Assistant delete the automation *Internet pause: send switches*.

Files: [netpause.nft](../../proxmox/netreport/netpause.nft), [collector.py](../../proxmox/netreport/collector.py), [key text](../../proxmox/netreport/router-pause-key-prefix.txt).

## Switches

Names are the starting names; Kevin may rename them. The ID never changes.

| Switch | Starting name | MAC |
|---|---|---|
| `input_boolean.internet_device_01` | iPhone | 4E:07:BC:42:47:E9 |
| `input_boolean.internet_device_02` | OPPO Reno15 F | 4E:4D:07:34:FF:8B |
| `input_boolean.internet_device_03` | OPPO A3x | 5E:EA:70:32:A0:83 |
| `input_boolean.internet_device_04` | TECNO CAMON 40 Pro | 52:9D:2A:BB:F9:11 |
| `input_boolean.internet_device_05` | Phone Y70 | CA:42:0D:ED:D6:07 |
| `input_boolean.internet_device_06` | iPad | 2A:D8:22:DA:C7:7C |
| `input_boolean.internet_device_07` | Tablet Y700 | 92:19:80:84:C2:5C |
| `input_boolean.internet_device_08` | Samsung TV | 54:3A:D6:ED:9B:60 |
| `input_boolean.internet_device_09` | Mini PC | F4:28:9D:7D:21:6B |
| `input_boolean.internet_device_10` | PC DESKTOP-GUFODDT | 70:66:55:47:78:7F |
| `input_boolean.internet_device_11` | Unknown .101 | 3E:45:6B:64:DD:14 |
| `input_boolean.internet_device_12` | Unknown .102 | 42:75:A6:A5:FF:13 |
| `input_boolean.internet_device_13` | Unknown .173 | 0A:A3:C4:66:0B:61 |
| `input_boolean.internet_device_14` | Unknown .174 | F2:6B:E7:33:3D:18 |
| `input_boolean.internet_device_15` | Unknown .180 | 52:9E:DD:86:20:14 |
| `input_boolean.internet_device_16` | Unknown .181 | EA:09:CC:39:69:B2 |
| `input_boolean.internet_device_17` | Unknown .193 | 9E:DF:BD:AC:30:14 |
| `input_boolean.internet_device_18` | Unknown .196 | 4A:54:D0:26:DE:49 |
| `input_boolean.internet_device_19` | Unknown .198 | FE:2F:24:0E:47:75 |

**Undo:** Home Assistant → Settings → Dashboards → *Internet Access* → delete, then Settings → Devices & services → Helpers → delete the 19 switches.
