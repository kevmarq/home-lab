# 2026-12-30 — What does the "Paleco / Grid" breaker control?

> ### 💬 In plain words
> We switched off the "Paleco / Grid" breaker. The inverter **still had PALECO power**; only the backup side of the transfer switch lost it. So PALECO splits into **two separate paths** in the solar box, and **each has its own breaker**. Turning off one does not turn off the other.

```mermaid
flowchart LR
    P["⚡ PALECO<br/>(after taped joints)"] --> G["Paleco / Grid<br/>breaker"] --> R["Transfer switch<br/>backup side (R)"]
    P --> I["Paleco Input<br/>breaker"] --> V["🔲 Inverter"]
```

| | Paleco Input OFF (15:25) | Paleco / Grid OFF (about 15:39) |
|---|---|---|
| Inverter grid voltage | 0 V | **237 V** |
| Transfer switch *Ur* light | **On** | Off |
| POWCT | 0 W, 0 A | 39–61 W, about 1.76 A (unchanged) |
| House | Ran on solar | Ran on solar |

- Checked in three places: Home Assistant, the inverter's own screen (237 V at 15:39:39) and the transfer switch lights.
- **To cut PALECO to the equipment after these breakers, both must be OFF.** Even then, the wires on their supply side and the taped joints stay live.
- With Paleco / Grid OFF, the house has **no automatic backup** if the inverter stops. Keep it ON in normal use.
- **Restored at about 15:40:** Paleco / Grid, Paleco Input and Solar Output all ON; *Un*, *Non* and *Ur* lit, *Ron* off (seen in photo).
