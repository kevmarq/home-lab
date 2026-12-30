# 2026-12-30 — Inverter readings lost, and a new Wi-Fi name for smart devices

> ### 💬 In plain words
> The solar numbers disappeared for 17 minutes. At first we blamed the Wi-Fi box in room 3. Later tests point to the main router: its Wi-Fi sometimes loses "announcements to everyone", so devices cannot find each other. We added a second Wi-Fi name, **emilyn-iot**, that only the main router has. Smart devices that use it cannot jump to another box. Phones stay on **emilyn**.

```mermaid
flowchart LR
    L["🔋 Inverter stick"] -- "emilyn-iot<br/>(after we move it)" --> R["📶 Main router only"]
    P["📱 Phones, laptops"] -- "emilyn" --> R
    P -- "emilyn" --> A["Room 3 / room 1"]
```

**Status: cause under review. `emilyn-iot` exists, but no device uses it. Upstairs Wi-Fi was not renamed.**

## What happened

| Time | Event |
|---|---|
| 11:20 | Stick asked for its address again without joining the main router, so it was most likely on room 3 |
| 11:44 | Readings stopped |
| 11:52 | Stick gone from the network |
| 12:01 | Readings back. At 13:11 the stick was on the main router, −59 dBm |

## Later finding (13:22): the main router's 2.4 GHz Wi-Fi loses broadcasts

Test from the laptop server, 4 pings each:

| Device | Address given directly | Address asked by broadcast (ARP) |
|---|---|---|
| cam4 .34 | 4 | 0 |
| cam7 .37 | 4 | 0 |
| cam1 .31 | 3 | 0 |
| water pump plug .69 | 3 | 0 |
| garage/CCTV plug .67 | 3 | 0 |
| Nest Mini .75 (5 GHz) | 4 | 4 |

- All of these were joined to the main router. The connection works, but "who has this address?" never reaches the 2.4 GHz devices.
- This can also explain the inverter outage ("no route to host") and the Nest Mini not answering speaker searches.
- Similar problems are reported for this Wi-Fi driver family (mt76): <https://github.com/openwrt/mt76/issues/598>, <https://github.com/openwrt/openwrt/issues/9555>.
- On 29 Dec, just after the upgrade to 25.12.7, the same devices answered. It is not known whether 24.10.4 had this problem too.
- The freezer plug already failed at 11:51, before `emilyn-iot` was added at 13:12. Whether adding it made things worse is not known.

Room 3 may still play a part. Its own log was not checked. Earlier outages in Home Assistant: 20 Dec (65 min), 21 Dec (26 min), 23 Dec (9 min), 29 Dec (8 min, router upgrade).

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
