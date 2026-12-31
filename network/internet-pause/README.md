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
- Only devices with a switch on the page can be paused. The container refuses anything else.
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
- A phone that changes its Wi-Fi address. New devices start with internet on (Kevin's choice)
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

## The device list is dynamic (31 Dec, 17:35)

```mermaid
flowchart TD
    N["📱 Device joins the Wi-Fi"] --> S["Gets a free switch,<br/>internet on"]
    S --> P["🔔 Kevin's phone is told"]
    S --> W{"Name?"}
    W -- "1st: chosen in Home Assistant" --> D["Shown on the page"]
    W -- "2nd: typed on the name page" --> D
    W -- "3rd: starting name, then the name the device sends" --> D
    D --> H{"Not seen for<br/>7 days?"}
    H -- "yes, not paused" --> X["Hidden until it returns"]
```

- **40 switches** are prepared (`switch.internet_device_01` to `40`). If all are used, the one away longest (over 60 days, not paused) is reused.
- *Online* = used the internet in the last 10 minutes. Otherwise the last time seen.
- Only devices that get an automatic address (.100 to .200) appear. Reserved devices never do, except the TV and mini PC.
- **Name page:** <http://192.168.88.236>, home network only. A device can only name itself. QR code: ![QR](../../proxmox/netreport/name-your-device-qr.png)
- A phone that changes its Wi-Fi address appears as a new device.
- The starting list with MACs is in [devices.json](../../proxmox/netreport/devices.json). `.174` turned out to be the Mac.
