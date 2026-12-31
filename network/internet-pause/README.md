# Internet pause dashboard

> ### 💬 In plain words
> A page in Home Assistant with one internet switch per phone, tablet, TV or computer. Switch it off and that device has no internet, even with a VPN. It can still use things at home. Cameras, smart plugs and the inverter can never be paused by accident.
>
> **Status, 31 Dec 2026: prepared and tested on a pretend network. NOT installed.** Planned after 2 Jan, when we know which router version we keep.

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
- [ ] Dashboard, switches, schedules and "allow 30 minutes" in Home Assistant
- [ ] Private address and settings in `/etc/ha-pause.conf` (never in this repo)
- [ ] Install after 2 Jan, with Kevin's yes, and test on one phone first
