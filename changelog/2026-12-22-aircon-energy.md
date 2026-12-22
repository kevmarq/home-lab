# 2026-12-22 — Aircon added to the energy dashboards

> ### 💬 In plain words
> We can now see **how much electricity the bedroom aircon uses**. In Home Assistant, tap **Device Energy** or **Energy** and look for **Aircon (bedroom)**. It only counts from the night of 22 December 2026, so earlier days are blank for the aircon. That is normal.

**Status: done.** The aircon itself works exactly as before.

## How it works

```mermaid
flowchart LR
    A["Bedroom aircon<br/>measures its own use"] -->|home Wi-Fi| B["Home Assistant"]
    B --> C["Energy<br/>part of the house total"]
    B --> D["Device Energy<br/>Today, Week, Month, Year"]
```

## What changed

| Place | Change |
|---|---|
| Energy → Individual devices | Added **Aircon (bedroom)**, counted under *House (inverter output)* so it is not counted twice |
| Device Energy | Added **Aircon (bedroom)** to the 5 device charts: Today, Week, Month (daily), Month (weekly totals), Year |

The "House vs solar vs grid" charts were not changed.

## Device details

| Item | Value |
|---|---|
| Unit | Midea, model code `00000Q1F` (44204), Bedroom |
| Integration | Midea AC LAN v2026.12.0 |
| Energy sensor used | `sensor.bedroom_air_conditioner_total_energy_consumption` (710.87 kWh at 20:40) |
| Live power | `sensor.bedroom_air_conditioner_realtime_power` |
| Sensor not used | `sensor.bedroom_air_conditioner_current_energy_consumption` — seems to count only the current run |

## Check done

- From 20:31:51 to 20:40:21 the energy sensor rose 0.07 kWh. The live power readings over the same time add up to about 0.06 kWh: a close match for a sensor that moves in 0.01 steps.
- Both numbers come from the aircon itself. They have **not** been compared with a separate meter.
- Home Assistant's energy validation reported no issues after the change.

## Notes

- The energy sensors first appeared at 20:31 on 22 December, so there is no earlier history.
- Indoor humidity shows *Unknown*.
- No new helper sensors were created, to keep the load on the Pi low.

## How to undo

1. Energy dashboard settings → Individual devices → delete **Aircon (bedroom)**.
2. Device Energy → pencil icon → edit each of the 5 device charts → remove **Aircon (bedroom)**.
