# Home Assistant

> ### 💬 In plain words
> **Home Assistant** is a program on the laptop server that connects all our smart switches, plugs, the aircon, TV and the solar inverter in one app. It also **watches the electricity** and sends phone alerts like *"Brownout"*, *"Battery full — run heavy loads now"*, or *"Water pump running too long"*.
> This page lists what is connected and which alerts exist.

## Platform

| Item | Value |
|---|---|
| Hardware | Virtual machine 100 on the [laptop server](../proxmox/README.md): 2 cores, 4 GB memory, 32 GB disk (Raspberry Pi 3B+ until 2026-12-28, kept as a spare) |
| OS | Home Assistant OS 18.5 |
| Core / Supervisor | 2026.12.3 / 2026.12.0 |
| Address | `http://192.168.88.245:8123` (reservation name `hass-old`) |
| Storage | 116.5 GB, ~27.6 GB used |
| Time zone / currency | Asia/Manila / PHP |
| Add-ons | Terminal & SSH, Tailscale (remote access) |
| Entities | ~230 |

## Integrations

| Integration | What it covers |
|---|---|
| **Solarman** (davidrapan) | SRNE HESP 12 kW inverter via LSW-5 logger, local, profile ASF, ~5 s polling |
| **Sonoff** (eWeLink / LAN) | Switches, plugs with power metering, POWCT house meter, SPM submeter, ZBBridge + Zigbee temp/humidity sensor. **Local-only** since [2026-12-24](../changelog/2026-12-24-sonoff-local-only.md) |
| **Tuya Local** | 4-channel light switch: garage Front, Mid, Back and 2F hallway. Local control since [2026-12-22](../changelog/2026-12-22-local-lights-and-cleanup.md) |
| **Internet use** | Speed and data used, sent by the router every 15 seconds. See [network/bandwidth](../network/bandwidth/README.md) |
| **Tuya** (cloud) | **Disabled** 2026-12-22, kept as a fallback for the lights |
| **Midea AC LAN** | Bedroom air conditioner: control, temperatures, power and energy |
| **Samsung TV** | Samsung AU7000 55" |
| **Google Cast** | Nest Mini, speaker group, Chromecast |
| **Mobile App** | iPhone (notifications, presence) |
| **Utility Meter** | `house meter` |
| **Integration (Riemann sum)** | Energy (kWh) from power for: Refrigerator, Chest Freezer, Washing Machine, Internet Outlet, Garage Lights/CCTV, Living Room Outlet |
| **Template** | Battery Energy Charged Total, Battery Energy Discharged Total, Solar Surplus Power, Self Sufficiency Today, Grid Status |
| System Monitor, RPi Power Supply Checker, Bluetooth, Met (weather), Sun, go2rtc, Backup | System |

## Devices (Sonoff)

| Device | Model |
|---|---|
| house meter | POWCT (CT clamp on one thick yellow cable in the [house panel](../electrical/README.md); measures the PALECO side, [tested 2026-12-30](../changelog/2026-12-30-paleco-input-test.md)) |
| Submeter Controller / submeter-Relay-1 | SPM-Main / GD32-SM4 |
| Refrigerator, refrigerator chest, internet outlet, water pump, Garage lights/CCTV/bodega/hallway, Stand fan | S31 (US) power-metering plugs |
| electric fan 2 | S31 Lite |
| washing machine automatic, living room outlet | S40 |
| Laundry Rear house, exhaust fan, switch-aircon, Parking area light | BASIC R3 |
| Outside Light, Living room light, front house | TX3C wall switches |
| led light | L2 |
| ZBBridge + Temperature/Humidity Sensor | Zigbee |

## Energy dashboard

| Source | Entity |
|---|---|
| Grid import | `sensor.srne_hesp_12kw_inverter_total_energy_import` |
| Grid price | `input_number.paleco_residential_rate` (PHP/kWh, updated by [paleco-rate](../proxmox/paleco-rate/README.md)) |
| Solar production | `sensor.srne_hesp_12kw_inverter_total_production` (rate: `..._pv_power`) |
| Battery out / in | `sensor.battery_energy_discharged_total` / `sensor.battery_energy_charged_total` |

Individual devices: total load consumption (inverter), refrigerator, chest freezer, washing machine, internet outlet, garage lights/CCTV, living room outlet, water pump (`sensor.sonoff_10021628b4_energy`), and bedroom aircon (`sensor.bedroom_air_conditioner_total_energy_consumption`, added [2026-12-22](../changelog/2026-12-22-aircon-energy.md)).

Dashboards: **Overview** (`lovelace`) with an [Automations tab](../changelog/2026-12-22-automations-tab.md), **Device Energy** (`device-energy`).

## Automations (all enabled)

| Automation | Purpose |
|---|---|
| Energy: Grid outage alert | Notify when grid input is lost |
| Energy: Grid restored | Notify when grid comes back |
| Energy: Battery low warning | Low SOC alert |
| Energy: Battery full — solar being curtailed, run heavy loads now | Use surplus instead of wasting it (zero-export) |
| Energy: Inverter overheating | Temperature alert |
| Energy: Inverter data logger offline | Logger/integration down |
| Energy: Grid used while battery is healthy | Flags unexpected grid draw |
| Energy: Auto-update PALECO rate | Receives the new monthly price, checks it, updates the helper and alerts Kevin and Emilyn (problems go to Kevin only) |
| Energy: Update PALECO rate reminder | Monthly reminder to update the rate helper |
| Energy: Daily summary | Daily energy report |
| Appliance: Washing machine finished | Power-drop detection |
| Appliance: Refrigerator not running | Compressor/power check |
| Appliance: Water pump running too long | Leak / stuck-pump guard |
| Appliance: important plug offline | Water pump, refrigerator or chest freezer plug unavailable for 10 minutes |
| Lights: evening on | Front garage, back garage, GF hallway on at 18:00 |
| Lights: GF hallway off | GF hallway off at 05:00 |
| Lights: garage off | Front and back garage off at 05:30 |
| System: notify when an automation runs | Phone message when a Lights, TV or other non-Energy/Appliance automation runs |

## Notes

- **Known issue:** the Pi freezes and restarts when it runs out of memory — see [2026-12-21 diagnosis](../changelog/2026-12-21-home-assistant-restarts.md).
- Laundry Rear house (Sonoff BASIC R3) showed **Unavailable** until 2026-12-06 — cause was an IP clash with the room-3 AP on .252 (see changelog).
- Planned: ATS/bypass alert for the "Paleco Input" breaker, after the physical wiring check is finished.
- Inverter "Cloud" entity is unavailable by design (logger doesn't reach Solarman cloud).
