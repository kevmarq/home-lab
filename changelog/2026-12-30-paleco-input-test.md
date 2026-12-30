# 2026-12-30 — Which side is the POWCT measuring?

> ### 💬 In plain words
> We switched the "Paleco Input" breaker off for about one minute and watched the numbers. The house meter dropped to zero while the house kept running on solar. So **the house meter shows power bought from PALECO**, not what the house uses. Everything was switched back on and is normal.

```mermaid
flowchart LR
    P["⚡ PALECO"] --> CT["📟 POWCT clamp"] --> B["Paleco Input breaker"] --> I["🔲 Inverter"]
    S["☀️ Solar"] --> I
    I --> H["🏠 House"]
```

| Time | Paleco Input | POWCT | Inverter grid voltage | House load | Solar | Battery |
|---|---|---|---|---|---|---|
| 15:25:44 | ON | 40 W, 1.71 A | 237 V | 990 W | 943 W | 100 % |
| 15:25:46 | **OFF** | **0 W, 0 A** | 0 V | 1,457 W | 1,475 W | 100 % |
| 15:26:12 | OFF | 0 W, 0 A | 0 V | 914 W | 905 W | 100 % |
| 15:26:52 | **ON** | 905 W, 4.64 A | not updated yet | 914 W | 905 W | 100 % |
| 15:27:44 | ON | 49 W, 2.24 A | 237 V | 946 W | 915 W | 99 % |

## What we learned

- **The clamp is on the PALECO side.** With Paleco Input off, nothing else drew power through it.
- The house kept running through the test.
- On reconnection, PALECO briefly carried about the whole house load (905 W), then dropped back within seconds.
- With the battery full and the sun out, the house still draws about **40–55 W** from PALECO. If constant, that is roughly 1–1.3 kWh a day.
- The POWCT **voltage** followed the inverter's output (about 230 V) while PALECO was disconnected. **Do not use POWCT voltage to detect a brownout.** Use the inverter's grid voltage.

Not tested: whether the clamp also sees PALECO power when the transfer switch (ATS) moves the house to its other side.
