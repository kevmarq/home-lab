# 2026-12-21 — Why Home Assistant keeps restarting

> ### 💬 In plain words
> The small computer that runs Home Assistant (Raspberry Pi) **does not have enough memory**. When too much happens at once it freezes. A built-in safety timer notices the freeze and restarts it. The app is usually back in **about 10–15 minutes**, so please **wait and do not unplug it**.

**Status: cause found, not fixed yet.** No settings were changed.

## What happens

```mermaid
flowchart TD
    A[Memory suddenly fills up] --> B[Pi freezes: app stops responding]
    B --> C[Safety timer waits up to 5 minutes]
    C --> D[Pi restarts itself]
    D --> E[Home Assistant loads again]
```

## Evidence

- The Pi 3B+ has about 950 MB of memory. Home Assistant Core uses about 230 MB when freshly started, but held **440–560 MB (memory + swap)** at the five out-of-memory events examined in detail.
- Out-of-memory kills were found on 6, 9, 11, 12, 14, 15, 17, 19 and 20 December. Tailscale was often the process killed, but it was small (about 15–20 MB): a victim, not the cause.
- The hardware watchdog (safety timer) is set to 5 minutes.
- None of the restarts examined showed a normal shutdown.

| Restart | Last data before it | Gap | Reading |
|---|---|---|---|
| 12 Dec 20:53 | 20:44 | 9 min | Freeze (memory likely) |
| 12 Dec 21:24 | 21:10 | 14 min | Freeze (memory likely) |
| 13 Dec 09:20 | 09:11 | 9 min | Freeze (memory likely) |
| 15 Dec 21:26 | 21:17 | 9 min | Freeze, **out-of-memory logged** |
| 19 Dec 14:35 | 14:25 | 10 min | Freeze (memory likely) |
| 19 Dec 21:23 | 21:15 | 7 min | Freeze, **out-of-memory logged** |
| 21 Dec 07:53 | 07:52 | 1 min | **Different:** network dropped first; probably a power interruption |
| 21 Dec 14:50 | 14:45 | 5 min | Freeze during this check, after a 14-day history + activity query |

An earlier boot (6 Dec, 14:10) also ended within a minute of a logged out-of-memory kill.

## Unlikely causes

- Overheating: 52–63 °C over 19–21 December.
- Weak power supply: the Pi's under-voltage sensor shows no problem.
- SD card: no read/write errors found in the logs searched. Repeated unclean restarts still put the card at risk.

## Not known

- What triggered each earlier memory spike. Free memory looked normal in the last readings, so the spikes are fast.

## Recommended fix

1. Move Home Assistant to a computer with at least 4 GB memory, ideally with an SSD (restore from a full backup).
2. Until then: avoid long date ranges in **History** and **Activity**, and store less history in the recorder.
3. Put the Pi and router on a UPS, for restarts like 21 Dec 07:53.
