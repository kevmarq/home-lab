# 2026-12-28 — Booking website for the transient (first setup)

> ### 💬 In plain words
> We are building our own booking website for K&E Transient Loft. It now runs on the laptop server, but **only people on our home Wi-Fi can open it**. It shows our 3 lofts, with our photos and prices.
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

## Rooms and prices
| | |
|---|---|
| Rooms | Loft 1, Loft 2, Loft 3 (same layout) |
| Promo rate | ₱800 a night for 2 guests. No electric stove or butane gas |
| Regular rate | ₱999 a night for 2 guests. Adds the electric stove, drinking water and coffee |
| Extra guest | ₱300 each per night, up to 5 guests in a room. Under 6 stay free |
| To reserve | 50% deposit by GCash or bank transfer, the rest at check-in (cash is fine) |
| Cancellation | Confirmed bookings are non-refundable. Date changes need our approval |
| Times | Check-in 2:00 PM to 11:00 PM, check-out 12:00 noon |

A backup from before this change is in container 107: `/root/backup-20261228-231105`. The one from before the two rates: `/root/backup-20261228-232732`.

## Checked
| Check | Result |
|---|---|
| Site opens from the Mac | Yes |
| Restart of the container | Site came back by itself |
| Settings, log and installer pages closed to visitors | Yes |
| Database reachable from other devices | No, as intended |

The router was not changed. The back office login is kept only inside the container (`/root/qloapps-login.txt`).

Still to do before real guests: GCash and bank details, email sending, backups outside the laptop, a secure web address, and the Booking.com calendars.
