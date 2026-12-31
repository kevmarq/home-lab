# 2026-12-31 — Home energy page in Grafana

> ### 💬 In plain words
> The report site now has a second page, **Home energy**: solar, house, battery and grid power, energy per day, which appliance uses the most, and roughly what PALECO power cost and what solar saved.

```mermaid
flowchart LR
    S["☀️ Inverter, meter,<br/>smart plugs"] --> H["🏡 Home Assistant"]
    H -- "with its 15-second check" --> C["📦 netreport .236"]
    C --> G["📊 Grafana<br/>Home energy"]
```

- Open <http://192.168.88.236:3000/d/homeenergy>. A link at the top right of each page goes to the other one.
- 27 readings, sent by Home Assistant inside the check it already made. No new password or key. No restart.
- If Home Assistant stops sending for 2 minutes, the graphs show a gap instead of old numbers.
- **Battery power:** above zero = giving power, below zero = charging.
- **Cost and savings are estimates:** energy times the PALECO rate that is set in Home Assistant *now*, for the whole chosen time.
- The water pump shows power but no energy total, because its plug reports none. The other two aircons have no meter.
- Data starts 31 Dec 2026, about 18:20.

## Next: past data and bills

> **Done the same evening:** see [past data and bills](2026-12-31-energy-history-and-bills.md).

Home Assistant already holds daily totals: house meter since 9 Apr 2025, inverter since 26 Aug 2026, plugs and battery since 5 Dec 2026, bedroom aircon since 22 Dec 2026. These can be loaded into Grafana together with old PALECO bills (dates, kWh, rate, total). Before that, the history limit of 400 days in container 109 must be raised.

**Undo:** remove `method` and `payload_template` from `/config/netreport.yaml`, reload REST entities, and delete `/var/lib/grafana/dashboards/energy.json` in container 109.
