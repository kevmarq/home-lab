# 2026-12-28 — Home Assistant copied to the laptop server

> ### 💬 In plain words
> Home Assistant (the "brain" for our smart devices) has been copied from the small Raspberry Pi to the laptop server, which has much more memory. **Both are running at the moment.** The old one must be stopped before we rely on the new one, or they will do the same jobs twice.

**Status: copy finished with no errors. Still to do: log in, check, then stop the old one.**

```mermaid
flowchart LR
    A["Old: Raspberry Pi<br/>192.168.88.245<br/>⚠️ still running"] -- "backup copied" --> B["✅ New: laptop server<br/>192.168.88.186"]
    B --> C["⏳ Log in and check"] --> D["⏳ Stop the old one"] --> E["⏳ Give the new one<br/>a fixed address"]
```

## What happened

- New Home Assistant: version 2026.12.3, virtual machine 100, 4 GB memory, 32 GB disk.
- Restore ran 16:29:32 to about 16:31. All steps reached 100% with no errors: settings, folders, SSH app, Tailscale app.
- The browser kept showing "Restore in progress" because that page used port 80, which stops once the restore is done. The restored system is at <http://192.168.88.186:8123>.

## Before relying on the new one

- Stop Home Assistant on the Pi, so automations and phone alerts do not run twice and both do not ask the inverter logger for data.
- Tailscale was copied too, so both may use the same Tailscale identity.
- Reserve a fixed address. 192.168.88.186 is from the automatic pool and can change.

## Monitor page changed to VM Monitor

- Page renamed from "Raspberry Pi Monitor" to **VM Monitor** (`/lovelace/vm-monitor`), with a server icon.
- Device renamed from `raspi3b` to **Home Assistant VM**.
- Processor temperature removed (a virtual machine cannot read it). Disk usage and processor load added.
- The memory graph before 2026-12-28 is from the Raspberry Pi.
- Old page saved in [dashboards/raspberry-pi-monitor.backup.json](../home-assistant/dashboards/raspberry-pi-monitor.backup.json).

## Readiness check (16:56)

- All 20 automations are on, and two ran on the new system. Inverter: 63 of 64 readings working.
- Unavailable: six Sonoff devices already known to be offline, two cast speakers, and Raspberry Pi leftovers (Bluetooth, power checker).

## How to undo

Keep using the Raspberry Pi (<http://192.168.88.245:8123>) and shut down the new one: `qm shutdown 100` on the laptop server.
