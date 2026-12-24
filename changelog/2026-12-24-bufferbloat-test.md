# 2026-12-24 — Bufferbloat test

> ### 💬 In plain words
> We tested whether the internet gets slow to respond when someone is downloading or uploading a lot. Result: **good (grade B)**. Browsing, calls and streaming should stay smooth. Only online gaming may feel a delay during big downloads.

```mermaid
flowchart LR
    A["Internet idle<br/>18 ms"] --> B["Big upload<br/>+3 ms: excellent"]
    A --> C["Big download<br/>+40 ms: moderate"]
```

| Measure | Result |
|---|---|
| Grade (Waveform) | **B** |
| Delay when idle | 18 ms |
| Added while downloading / uploading | +40 ms / +3 ms |
| Speed down / up | 104.1 / 101.5 Mbps |

- One test at about 09:12 from a MacBook in Chrome, probably over Wi-Fi. Wi-Fi can add to the delay, so repeat by cable before changing anything.
- Queue management (SQM) is not needed for now.

## Improved to grade A

**In plain words:** one built-in router setting was turned on so it works less hard. The internet now stays responsive during big downloads, at the same speed.

| | Before | After, test 1 | After, test 2 |
|---|---|---|---|
| Grade | B | **A** | **A** |
| Added while downloading | +40 ms | +14 ms | +9 ms |
| Added while uploading | +3 ms | +0 ms | +2 ms |
| Speed down / up (Mbps) | 104 / 102 | 105 / 116 | 115 / 102 |

Measured from the router itself during a download: internet delay went from about 34 ms to 11–12 ms (idle: 11 ms).

**Change:** software flow offloading turned on (Network → Firewall → Routing/NAT Offloading), 24 Dec at about 09:18.

**Keep in mind:** do not combine it with SQM. If SQM is installed later, turn this off first.

**To undo:**

```sh
uci set firewall.@defaults[0].flow_offloading='0'
uci changes firewall   # preview
uci commit firewall && service firewall restart
```
