# 2026-12-28 — Booking website for the transient (first setup)

> ### 💬 In plain words
> We are building our own booking website for K&E Transient Loft. It now runs on the laptop server, but **only people on our home Wi-Fi can open it**. It still shows a sample hotel, not our rooms.
>
> Please keep using Booking.com and Facebook for real guests.

```mermaid
flowchart LR
    P["📱 Our phones and computers<br/>home Wi-Fi"] --> S["🛏️ Booking site<br/>http://192.168.88.240"]
    I["🌐 Internet guests"] -. "not yet" .-x S
```

## What was added
- Container 107 `transient-web`: Debian 12, QloApps 1.8.0, 2 cores, 2 GB memory, 16 GB disk, fixed address 192.168.88.240.
- Our own add-on, Room iCal Sync, which will block nights booked on Booking.com. No Booking.com calendar is connected yet.
- Code and setup steps: private repo `kevmarq/transient-booking`.

## Checked
| Check | Result |
|---|---|
| Site opens from the Mac | Yes |
| Restart of the container | Site came back by itself |
| Settings, log and installer pages closed to visitors | Yes |
| Database reachable from other devices | No, as intended |

The router was not changed. The back office login is kept only inside the container (`/root/qloapps-login.txt`).
