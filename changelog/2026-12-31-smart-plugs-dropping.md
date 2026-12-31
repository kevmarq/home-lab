# 2026-12-31 — Smart plugs dropping off the Wi-Fi

> ### 💬 In plain words
> Three smart plugs (freezer, internet outlet, garage/CCTV) lost their Wi-Fi and did not come back by themselves. When they dropped, the house power use did not change, so what is plugged into them kept its power. Only the remote control and power readings are missing. This started after the plugs were moved to `emilyn-iot` on 30 Dec. **Nothing has been changed yet.**

```mermaid
flowchart LR
    P["🔌 Sonoff S31 plug<br/>stops answering"] --> R["📶 Router removes it"]
    R --> X["❌ Plug does not rejoin"]
    P -. "still powers" .-> F["🧊 Freezer"]
```

## What was found (07:56 to about 08:10)

| Device | Pattern | Signal | Finding |
|---|---|---|---|
| Internet outlet (.64) | gone since 30 Dec 20:53:25 | was -31 | S31, stuck |
| Freezer (.68) | same second, 20:53:25; also dropped 20:17 | was -62 | S31, stuck |
| Garage / CCTV plug (.67) | gone since 31 Dec 02:35:56 | was -32 | S31, stuck |
| Refrigerator (.66) | off in Home Assistant 30 Dec 15:29 to 20:17 | -67 | S31, back |
| Water pump (.69) | dropped 00:07:00, back in 4 s | -72 | S31 |
| Washing machine (.71) | 36 drops on 31 Dec, but also 75 on 25 Dec | -75 | Old problem: weak signal |
| Inverter logger (.250) | rejoins about every 3 hours, within a second | -61 | OK |

- House load stayed at about 1,260 W at 20:53 and about 2,030 W at 02:36.
- All five are Sonoff S31, firmware 3.7.1. From 25 to 29 Dec they had almost no drops, apart from the router upgrade and one garage drop (28 Dec, 46 min).
- They were also steady for about 20 hours on the new router firmware. Trouble began after the move to `emilyn-iot` and *individual sending*, both on 30 Dec. **Which of the two is not proven.**
- Laundry and front house light (`emilyn`) had no Wi-Fi disconnects since 17:34 on 30 Dec, only short gaps in Home Assistant.
- Router log for the three: `disconnected due to excessive missing ACKs`, then `deauthenticated due to inactivity`. No failed password attempts afterwards.
- cam6 (.36) answers again, but very slowly (1.3 s).

## Proposed, not applied

1. `disassoc_low_ack=0` on `emilyn-iot`: the router stops removing a device that misses replies ([OpenWrt FAQ](https://openwrt.org/faq/disconnected_due_to_excessive_missing_acks)). It is a trial.
2. Unplug and replug the three stuck plugs, then make sure each is ON.
3. If S31s still get stuck, go back to OpenWrt 24.10.4.
