# 2026-12-30 — Inverter readings lost, and a new Wi-Fi name for smart devices

> ### 💬 In plain words
> The solar numbers disappeared for 17 minutes. The small stick on the inverter had jumped to the Wi-Fi box in room 3 and then lost its connection. We added a second Wi-Fi name, **emilyn-iot**, that only the main router has. Smart devices that use it cannot jump to another box. Phones stay on **emilyn**.

```mermaid
flowchart LR
    L["🔋 Inverter stick"] -- "emilyn-iot<br/>(after we move it)" --> R["📶 Main router only"]
    P["📱 Phones, laptops"] -- "emilyn" --> R
    P -- "emilyn" --> A["Room 3 / room 1"]
```

**Status: the Wi-Fi name is ready. No device has been moved to it yet.**

## What happened

| Time | Event |
|---|---|
| 11:20 | Stick asked for its address again without joining the main router, so it was most likely on room 3 |
| 11:44 | Readings stopped |
| 11:52 | Stick gone from the network |
| 12:01 | Readings back. At 13:11 the stick was on the main router, −59 dBm |

Room 3 is the likely cause, not proven: its own log was not checked. Earlier outages in Home Assistant: 20 Dec (65 min), 21 Dec (26 min), 23 Dec (9 min), 29 Dec (8 min, router upgrade).

## What changed

New network on the main router's 2.4 GHz radio: `emilyn-iot`, WPA2, same home network and **same password as `emilyn`**. Section `wireless.iot_radio0`.

- Do **not** add `emilyn-iot` to the room 1 or room 3 access points.
- Each device must be moved in its own app or settings. The router cannot move them.
- Fixed addresses stay the same.

## How to undo

First put any moved device back on `emilyn`. Then LuCI → Network → Wireless → `emilyn-iot` → Remove → Save & Apply, or:

```sh
uci delete wireless.iot_radio0
uci commit wireless
wifi reload
```
