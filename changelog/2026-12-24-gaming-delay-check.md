# 2026-12-24 — Gaming delay check (Mobile Legends and Call of Duty)

> ### 💬 In plain words
> Mobile Legends on the iPhone was slow to respond (up to 143 ms). After the phone was restarted, it showed **35 ms**, which is excellent. The home internet and router tested fine. If a game lags again, **restart the phone first**.

```mermaid
flowchart LR
    P["📱 Phone"] -->|"2-5 ms<br/>5 GHz Wi-Fi"| R["Router"]
    R -->|"about 29 ms"| M["Mobile Legends server"]
    R -->|"about 41 ms, estimate"| C["Call of Duty server"]
```

| During a live match | Mobile Legends | Call of Duty |
|---|---|---|
| Device | iPhone SE 2 (`192.168.88.102`) | `192.168.88.135` |
| Wi-Fi | 5 GHz, -50 dBm | 5 GHz, -56 dBm (checked just before the match) |
| Router to phone | mostly 3-5 ms | 2-3 ms |
| Router to game server | 29-30 ms | Match server ignores pings; another server the game was using: 41 ms |
| Shown in the game | 35 ms | not recorded |

- **Cause not proven.** The restart is the likeliest fix. Changes to the iPhone's settings were also suggested, but it is not known which were made.
- An idle iPhone answers slowly (up to 109 ms) to save power. Only test it during a match.
- These were short tests and could miss an occasional spike.
- **No router settings were changed.**

## If a game lags

1. Move near the router and use 5 GHz Wi-Fi.
2. Turn off Low Power Mode, AirDrop, Handoff and any VPN on an iPhone.
3. Restart the phone.
4. Still slow? Compare with mobile data, and check while the lag is happening.

Two OPPO phones were on 2.4 GHz with a weak signal (-84 and -81 dBm), so they are the most likely to lag.
