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
- No settings were changed. Queue management (SQM) is not needed for now.
