# Why 12 kWp of panels shows about 8 kW

Checked 1 Jan 2027, about 12:45, read only.

> ### 💬 In plain words
> 12 kW is the factory rating: full sun straight at a cool panel. On a hot roof in January about 8 to 9 kW at noon is normal. Both groups of panels work about equally, and nothing is holding them back.

```mermaid
flowchart LR
  A["🏷️ 12 kWp on the label"] --> B["☀️ Lower sun in January"] --> C["🌡️ Hot panels"] --> D["🧹 Dust, wires, inverter"] --> E["⚡ about 8.2 kW seen"]
```

| Reading | Value |
|---|---|
| Total | 8,189 W (68 % of 12 kWp) |
| String 1 | 352.8 V, 11.2 A, 3,975 W |
| String 2 | 353.1 V, 11.9 A, 4,214 W |
| Best hour so far | 9.0 kW average, 8 Oct 2026, noon hour |
| Best hour in December | 8.2 kW average |

- **Not limited by the battery or house load:** the battery was at 68 % and still charging at 5.7 kW. When house use went up, solar stayed level and battery charging went down.
- Sun height at noon: about 57° on 1 Jan, close to overhead in late August and mid April (worked out from latitude 9.7°).
- **Not checked:** panel model, number, tilt, direction, dust and shade. The 12 kWp is Kevin's figure.
- **Look closer if:** one string is more than about 15 % below the other at noon under a clear sky, or a clear noon in March or April stays under 8 kW while the battery still has room.

## By month (readings start 26 Aug 2026)

| Month | Days counted | Average a day | Best day | Lowest day | Best hour |
|---|---|---|---|---|---|
| Aug (from 27th) | 5 | 40.6 kWh | 50.0 | 36.2 | 8.4 kW |
| Sep | 26 | 35.3 kWh | 49.1 | 18.2 | 8.9 kW |
| Oct | 28 | 28.8 kWh | 44.9 | 14.9 | 9.0 kW |
| Nov | 30 | 33.4 kWh | 55.9 | 15.2 | 8.7 kW |
| Dec | 31 | 40.0 kWh | 54.6 | 12.8 | 8.2 kW |

- Total 26 Aug to 31 Dec: 4,312 kWh.
- Days with missing daytime readings are left out of the averages.
- This is solar **used or stored**, not what the panels could give. With the battery full, the inverter holds solar back: about 2.5 daytime hours a day in Nov and Dec, 1 hour in Aug to Oct.
