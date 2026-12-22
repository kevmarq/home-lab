# 2026-12-22 — Light schedules moved to Home Assistant

> ### 💬 In plain words
> The outside and hallway lights turn on and off by themselves every day. This used to be done by the Tuya and eWeLink phone apps. Now **Home Assistant** does it from inside the house. You can still use the wall switches at any time.

**Status: created, first runs not checked yet.**

```mermaid
flowchart LR
    A["6:00 PM<br/>Front garage, Back garage<br/>and GF hallway ON"] --> B["5:00 AM<br/>GF hallway OFF"] --> C["5:30 AM<br/>Front and Back garage OFF"]
```

| Automation | Time (daily) | Lights |
|---|---|---|
| Lights: evening on | 18:00 | `switch.lights_local_switch_3` (Front), `switch.lights_local_switch_1` (Back), `switch.sonoff_100144391c_1` (GF hallway) |
| Lights: GF hallway off | 05:00 | `switch.sonoff_100144391c_1` |
| Lights: garage off | 05:30 | `switch.lights_local_switch_3`, `switch.lights_local_switch_1` |

## Notes

- Mid garage and 2F hallway lights are not on a schedule here.
- If the Pi is frozen or restarting at the exact time, that action is skipped until the next day.
- The phone app schedules stay on until these have run for one full night, then they should be turned off.
- To undo: Settings → Automations & scenes → turn off the three "Lights:" automations.
