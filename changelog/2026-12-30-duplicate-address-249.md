# 2026-12-30 — Two devices are using the laptop server's address

> ### 💬 In plain words
> The laptop server's "house number" on our network is `.249`. **Another box is using the same number.** That is why its page sometimes refuses to open. The other box is one of our own Wi-Fi boxes upstairs. Home Assistant and the booking site have their own numbers and were not affected. **Solved at 22:42 the same day:** the laptop server now uses `.230`, and the Wi-Fi box keeps `.249`.

```mermaid
flowchart LR
    PC["🧑‍💻 Kevin's computer<br/>asks for .249"] --> Q{"Who answers<br/>first?"}
    Q -- "laptop server" --> OK["✅ Page opens"]
    Q -- "Fiberhome box" --> NO["❌ Connection refused"]
```

## Evidence

| Device answering for 192.168.88.249 | MAC |
|---|---|
| Laptop server (correct) | C0:18:50:5E:F4:E6 |
| **Unknown box, made by Fiberhome** (PLDT Wi-Fi boxes) | **84:06:FA:DD:3B:A0** |

This also probably explains the Windows mini PC problem from [2026-12-28](2026-12-28-proxmox-laptop.md).

## Address check

- Every address was asked who uses it. **Only .249 has two users.**
- No reserved address is inside the automatic range (.100–.200). The 8 devices found in that range are not on the reserved list.
- All other devices that answered match the [IP plan](../network/ip-plan.md).
- Only the main router (.1) answered as an address server. It offered .182, inside the range.
- 22 reserved devices did not answer and could not be checked. Some are switched off or asleep.

The unknown box probably has .249 typed into its own settings, so the router cannot see or prevent the clash.

## Laptop power saving and health

- Sleep modes masked, network port power saving off, processor set to `performance`. **Power saving is not the cause.**
- Temperatures 37–45 °C, SSD passed its health test with 4 % wear, battery 100 %.
- Network cable link dropped for up to 19 seconds at 17:12 on 29 Dec and 16:33 on 30 Dec.
- **No backup jobs.** Package updates fail because only the paid repository is set.
- One Python process in a container was stopped at 11:23 for using too much memory. Which container is not confirmed.

## The other device: an access point of ours

A Wi-Fi scan from the main router found the same MAC giving out our own Wi-Fi:

| Wi-Fi name | Band | Channel | MAC | Signal at the main router |
|---|---|---|---|---|
| `emilyn` | 2.4 GHz | 11 | 84:06:FA:DD:3B:A0 | -58 dBm |
| `emilyn` | 5 GHz | 132 | 84:06:FA:DD:3B:A8 | -71 dBm |
| `emilyn` (room 3, .252) | 2.4 GHz | 1 | 6C:A4:D1:DE:EE:80 | -83 dBm |

It is almost certainly the **2nd floor Room 1 access point**: it is the only other access point, and channel 11 is what we planned for Room 1. Our notes listed that one as offline with a different MAC (FC:3F:FC:78:0D:37). Check the label to be sure.

**Do not leave it unplugged:** it gives Wi-Fi to part of the 2nd floor.

## Fix

- [x] `.249` is reserved for the laptop server (since 28 Dec, confirmed).
- [x] `.248` reserved on the main router for 84:06:FA:DD:3B:A0 as `fiberhome-box`.
- [x] ~~Move the access point to .248~~ Not needed any more, see below.

```sh
# What was added on the router
uci add dhcp host
uci set dhcp.@host[-1].name='fiberhome-box'
uci add_list dhcp.@host[-1].mac='84:06:FA:DD:3B:A0'
uci set dhcp.@host[-1].ip='192.168.88.248'
uci commit dhcp && service dnsmasq restart
```

**Undo:** router page → Network → DHCP → `fiberhome-box` → Delete → Save & Apply.

## Solved, 22:42: the laptop server moved to .230

```mermaid
flowchart LR
    A[".249"] --> W["📶 Room 1 Wi-Fi box"]
    B[".230"] --> L["💻 Laptop server"]
```

- Changed with [change-address.sh](../proxmox/change-address.sh) (`/etc/network/interfaces` and `/etc/hosts`). Router and internet checks passed.
- New page address: <https://192.168.88.230:8006>
- Old files are kept on the laptop in `/root/ip-change`.
- Not checked yet: a restart of the laptop.
- [x] Reservations updated on the router at 22:43 with [router-reservations-249.sh](../network/router-reservations-249.sh): `pve` → .230, `fiberhome-box` → .249. Old list kept on the router as `/root/dhcp.before-230`.
