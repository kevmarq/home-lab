# 2026-12-28 — Home Assistant moved to the laptop server

> ### 💬 In plain words
> Home Assistant (the "brain" for our smart devices) has moved from the small Raspberry Pi to the laptop server, which has much more memory. The old one is off and kept as a spare. The address is the same as before, so phones and bookmarks should keep working.

**Status: done. The new system answers at <http://192.168.88.245:8123>.**

```mermaid
flowchart LR
    A["Old: Raspberry Pi<br/>off, kept as a spare"] -- "backup copied" --> B["✅ New: laptop server"]
    B --> C["✅ Took over the address<br/>192.168.88.245"]
```

## What happened

- New Home Assistant: version 2026.12.3, virtual machine 100, 4 GB memory, 32 GB disk.
- Restore ran 16:29:32 to about 16:31. All steps reached 100% with no errors: settings, folders, SSH app, Tailscale app.
- The browser kept showing "Restore in progress" because that page used port 80, which stops once the restore is done. The restored system is at <http://192.168.88.186:8123>.

## Address moved to .245

- The new system first had 192.168.88.186 from the automatic pool.
- Router: its hardware address was added to the existing .245 reservation, next to the old Pi's.
- After a restart it still renewed .186, so its saved lease was set aside and its network reconnected. It then got .245.

```sh
# On the laptop server
qm guest exec 100 -- sh -c 'nmcli dev disconnect enp6s18; cd /var/lib/NetworkManager && mv internal-*-enp6s18.lease old-186.bak; nmcli con up "Supervisor enp6s18"'
```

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

Shut down the new one first (`qm shutdown 100` on the laptop server), then plug in the Raspberry Pi. It gets the same address, 192.168.88.245. **Never run both at once.**
