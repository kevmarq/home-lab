# Is a bigger solar battery worth it?

Checked 31 Dec 2026. An estimate only, nothing was bought or changed.

> ### 💬 In plain words
> Solar and the two batteries already cover most of the house, so the PALECO bill is small. A bigger battery can only save what is left of it. At today's use, doubling the battery saves about **₱1,300 a month at most** and takes **about 14 years or more** to pay for itself. It makes more sense for longer brownouts, or if we use much more power at night.

```mermaid
flowchart LR
  S["☀️ Solar"] --> H["🏠 House, by day"]
  S --> B["🔋 2 batteries, about 33 kWh"]
  B --> N["🌙 House, by night"]
  S -. "about 9 kWh a day wasted in Dec<br/>(estimate, battery full)" .-> X["🔋 Extra battery?"]
  X -. "about 3 kWh a day would be used" .-> N
  P["⚡ PALECO"] -- "after the battery runs low" --> N
```

## Result (₱13 per kWh)

| | +1 battery (16 kWh) | +2 batteries (33 kWh, double) |
|---|---|---|
| Price, battery only | ₱110,000 to 125,000 | ₱220,000 to 250,000 |
| Saved in December | 71 kWh, about ₱920 | 102 kWh, about ₱1,330 |
| Saved per year at December's pace | about ₱11,100 | about ₱15,900 |
| Payback at December's pace | 10 to 11 years | 14 to 16 years |
| Saved per year at the September to December average | about ₱6,800 | about ₱9,600 |
| Payback at that average | 16 to 18 years | 23 to 26 years |

## How it was worked out

- Hourly Home Assistant history, 26 Aug to 31 Dec 2026. Battery size checked from the data: 34 kWh for 0 to 100 %, against 32.8 kWh on the label.
- December: 166 kWh from the PALECO meter, about 104 kWh of it after the battery ran low (45 % or less). Only that part can be saved. The rest is a constant small draw and imports while the battery was still charged.
- Every hour was replayed with extra storage, 79 % usable (stop at 21 %), about 12 % lost, charged only from solar that is now wasted.
- **Weakest point:** wasted solar is not measured, only estimated from sunny hours before the battery fills. With 30 % less sun potential, December savings are 59 and 96 kWh.
- No data yet for March to June with solar. Price per kWh kept flat. No installation, wiring or battery ageing included.
- Price source: solarinstallers.ph, an extra 16 kWh module from budget installers.
