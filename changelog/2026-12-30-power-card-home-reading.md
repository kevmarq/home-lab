# 2026-12-30 — "Home" on the power card now shows the measured load

> ### 💬 In plain words
> The power picture on the Home page used to guess how much the house uses. It counted heat lost inside the inverter as if our appliances used it. It now shows the inverter's own measurement, so the number is lower and closer to the truth.

```mermaid
flowchart LR
    S["☀️ Solar 7.3 kW"] --> I["Inverter"]
    I --> B["🔋 Battery 6.4 kW"]
    I --> H["🏠 House 0.43 kW"]
    I -.-> L["♨️ Heat, inverter's own use<br/>and sensor error, about 0.5 kW"]
```

- Before: 959 W, worked out as solar + grid − battery charging.
- Now: `sensor.srne_hesp_12kw_inverter_load_l3_power` (426 W when checked).
- The lines on the picture no longer add up exactly. The difference is loss inside the inverter, largest around midday.
- The Energy page was not changed.

Setting, in Overview → Home → power flow card:

```yaml
home:
  entity: sensor.srne_hesp_12kw_inverter_load_l3_power
  override_state: true
```

**How to undo:** edit the card and remove the `override_state: true` line.
