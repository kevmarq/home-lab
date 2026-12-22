# 2026-12-22 — Garage and hallway lights now work without the internet

> ### 💬 In plain words
> The **garage lights (Front, Mid, Back)** and the **2nd floor hallway light** used to need the internet to work from Home Assistant. Now Home Assistant talks **straight to the switch inside the house**, so the buttons should keep working when the internet is down. The buttons look the same and are in the same place. The wall switch still works as before.

**Status: done.** All four lights were tested on 22 December.

## Before and after

```mermaid
flowchart LR
    subgraph BEFORE["Before: needs internet"]
        A1["Home Assistant"] --> C1["Tuya servers<br/>on the internet"] --> S1["Light switch"]
    end
    subgraph AFTER["Now: stays inside the house"]
        A2["Home Assistant"] -->|home Wi-Fi| S2["Light switch"]
    end
```

## Which switch is which light

| Light | Old (cloud, turned off) | New (local) |
|---|---|---|
| Back - Garage Light | `switch.smart_switch_switch_1` | `switch.lights_local_switch_1` |
| Mid - Garage Light | `switch.smart_switch_switch_2` | `switch.lights_local_switch_2` |
| Front - Garage Light | `switch.smart_switch_switch_3` | `switch.lights_local_switch_3` |
| 2F Hallway - Light | `switch.smart_switch_switch_4` | `switch.lights_local_switch_4` |

## What changed

- Installed **Tuya Local** 2026.12.0 (<https://github.com/make-all/tuya-local>), device type `simple_quad_switch`.
- Pointed the 4 light cards on the Overview dashboard to the local switches.
- **Disabled** (not deleted) the cloud Tuya integration, including the TV on/off scenes, which are no longer needed.
- Router: reserved `192.168.88.101` for the switch (`tuya-garage-lights`), see [ip-plan](../network/ip-plan.md).
- Full Home Assistant backup made first, at 21:03.

### Cleanup

- Deleted 3 old add-on backups: AdGuard Home 5.2.8, AdGuard Home 6.0.2, eWeLink Smart Home 1.4.3.
- Deleted 4 leftover Archer AX23 router statistics (Mar–Nov 2025).
- Removed **LocalTuya**, which was downloaded but never set up. It is a different project from Tuya Local.

## Good to know

- **If the switch is paired again in the phone app, its key changes** and Tuya Local must be set up again.
- The Tuya phone app and Home Assistant can clash, because many Tuya devices accept only one local connection.
- The switch still reports to Tuya over the internet. Only the Home Assistant control is local.
- The switch's key is a secret. It is **not** stored in this repo.
- An actual internet outage has not been tested yet.
- Pi memory use was 80 % after the change (about 72 % before). Keep an eye on it.

## How to undo

1. Settings → Devices & services → Tuya → Enable.
2. Overview dashboard → edit the 4 light cards → choose the old switch from the table above.
