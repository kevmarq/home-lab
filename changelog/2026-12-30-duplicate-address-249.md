# 2026-12-30 — Two devices are using the laptop server's address

> ### 💬 In plain words
> The laptop server's "house number" on our network is `.249`. **Another box is using the same number.** That is why its page sometimes refuses to open. Home Assistant and the booking site have their own numbers and were not affected. Nothing has been changed yet.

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

## Fix (not done yet)

1. Find the Fiberhome box: look for the MAC on its label, or unplug the suspect and scan again.
2. Change its own LAN address to a free one, for example `.248`.
3. Reserve the new address in the router and add it to the IP plan.
