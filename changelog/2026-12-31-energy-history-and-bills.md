# 2026-12-31 — Past energy data and PALECO bills in Grafana

> ### 💬 In plain words
> The *Home energy* page now goes back to **April 2025** and shows 12 PALECO bills beside what our own meter measured. **The two agree well:** PALECO billed 6,110 kWh, we measured 5,954 kWh (97 %). The difference is mostly days when our readings were missing.

```mermaid
flowchart LR
    H["🏡 Home Assistant<br/>hourly history"] --> G["📊 Home energy page"]
    B["🧾 12 PALECO bills<br/>Dec 2025 to Nov 2026"] --> G
```

## What was loaded

| Readings | From |
|---|---|
| Main PALECO wire, most plugs | 9 Apr 2025 |
| Solar, battery level, house, inverter import | 26 Aug 2026 |
| Battery energy | 5 Dec 2026 |
| Bedroom aircon | 22 Dec 2026 |

- About 1.7 million points, few MB. History is now kept for up to 10 years (was 400 days), 5 GB at most.
- Hourly averages, so old graphs look smoother than new ones.
- **Main PALECO wire:** worked out from its power readings, not from its own total (`sensor.house_meter`). That total had false jumps at midnight and was far off in some months. The bills confirmed that power is the better source. The container now keeps this total itself.
- **Plugs before 5 Dec 2026:** also worked out from power. A plug may have been used for something else in the past.
- The inverter's own counters restarted on 5 and 19 Sep 2026. Home Assistant had handled this correctly.
- **Missing:** about half of July 2026 and 6 days in late September.

## Bills

From the PALECO member portal, *Bill history*, read with Kevin's permission. Only months, readings, kWh and totals were kept, no account details. They are in [bills.json](../proxmox/netreport/bills.json).

- The first bill's start date is not shown on the portal, so 15 Nov 2025 is assumed.
- *PALECO cost* and *Solar saved* use the rate of each bill period. Before December 2025 the December 2025 rate is used, after the last bill the rate in Home Assistant.

**Add a new bill:** add an entry to `bills.json` (months, dates, kWh, total; our own kWh is optional), copy it to `/etc/netreport/bills.json` in container 109. It shows up within a minute.

**Undo:** container 109 has the data from before in `/root/netreport/prometheus-before-history.tar.gz`. Stop Prometheus, empty `/var/lib/prometheus/metrics2`, unpack it there, start Prometheus. Readings since 19:32 on 31 Dec would be lost.

Scripts: [history.py](../proxmox/netreport/history.py), [load-history.sh](../proxmox/netreport/load-history.sh), [rates.py](../proxmox/netreport/rates.py), [load-rates.sh](../proxmox/netreport/load-rates.sh). Both loaders refuse to run twice.
