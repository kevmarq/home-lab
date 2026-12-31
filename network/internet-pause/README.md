# Internet pause dashboard

> ### 💬 In plain words
> A page in Home Assistant with one internet switch per phone, tablet, TV or computer. Switch it off and that device has no internet, even with a VPN. It can still use things at home. Cameras, smart plugs and the inverter can never be paused by accident.
>
> **Status, 31 Dec 2026: the page exists, but the router part is NOT installed, so nothing is blocked.** Planned after 2 Jan, when we know which router version we keep.

```mermaid
flowchart LR
    U["🧑 Switch in<br/>Home Assistant"] --> F["📄 List of paused devices"]
    F -- "router looks every 15 s" --> R["📶 Router"]
    R -- "paused" --> X["❌ Internet"]
    R -- "always" --> H["🏠 Things at home"]
```

| File | Where it goes | What it does |
|---|---|---|
| [ha-pause](ha-pause) | router `/usr/bin/ha-pause` | reads the list and blocks |
| [internet_pause.py](internet_pause.py) | Home Assistant `/config/` | writes the list |

## Rules

- Devices are recognised by hardware (MAC) address. **No static IP needed.** Phones must use a *Fixed* Wi-Fi address, not *Rotating*.
- Devices with a reserved address are protected, except those named in `ALLOW` (TV, mini PC).
- If Home Assistant is off, the last list stays. After a router restart nothing is paused until it answers.
- Emergency off, on the router: `ha-pause --off`, and remove its cron line.

## Tested here

Pause, resume, damaged list, Home Assistant off, emergency off, protected camera, allowed TV: all as expected.
**Not tested yet:** the real router, including stopping a video that is already playing (flow offloading).

## Not covered

- Mobile data, and the Globe modem's own Wi-Fi if it is on
- A phone that changes its Wi-Fi address, until "new devices need approval" is added
- Upstairs access points are covered, because their internet also goes through the router

## Still to do

- [x] Names: start with the names the router shows (unnamed ones as "Unknown .173"). Kevin renames them later in Home Assistant. Switch IDs are neutral (`device_01`...) so renaming breaks nothing.
- [ ] Kevin: any schedules (can also be added later)
- [x] Dashboard "Internet Access" (admins only) with 19 switches, 31 Dec 16:18. **The switches block nothing yet.**
- [ ] Schedules and "allow 30 minutes" in Home Assistant
- [ ] Private address and settings in `/etc/ha-pause.conf` (never in this repo)
- [ ] Install after 2 Jan, with Kevin's yes, and test on one phone first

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
