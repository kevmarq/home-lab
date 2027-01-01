# 1 Jan 2027: blank peso boxes on the Home energy page

> ### 💬 In plain words
> The boxes *PALECO cost* and *Solar saved* were empty for most date filters. One hour last night had no electricity price stored, and that blanked the whole total. They now use the last known price for a missing hour. No data was changed.

```mermaid
flowchart LR
  A["⚡ Energy each hour"] --> C["× price that hour"]
  P["💲 No price at 7 PM, 31 Dec"] -- "before: total blank" --> C
  L["💲 Last known price, up to 3 hours old"] -- "now" --> C
  C --> T["₱ total in the box"]
```

- **Cause:** the loaded history ends about 18:00 and live readings start 19:01 on 31 Dec. The 19:00 price is missing, so `scalar(home_rate_php)` gave "not a number" and so did the sum. Every range that includes that hour was blank.
- **Fix:** `scalar(home_rate_php)` → `max(last_over_time(home_rate_php[3h]))` in both boxes, in [energy.json](../proxmox/netreport/grafana/energy.json).
- **Checked:** all quick date filters by query, and several on the page itself. Ranges that already worked give the same numbers as before.
- **Still normal:** *Last 5* and *Last 15 minutes* are usually blank, because the boxes add up once an hour. The graphs keep their one-hour gap.

**Undo:** in container 109, copy `/root/netreport/energy-20261231.json` over `/var/lib/grafana/dashboards/energy.json`.
