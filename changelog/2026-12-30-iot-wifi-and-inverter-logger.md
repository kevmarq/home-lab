# 2026-12-30 — Inverter readings lost, and a new Wi-Fi name for smart devices

> **Update 31 Dec, 12:08:** the broadcast fix described here was **removed**. It made the smart plugs drop. See [31 Dec](2026-12-31-smart-plugs-dropping.md).

> ### 💬 In plain words
> The solar numbers disappeared for 17 minutes. At first we blamed the Wi-Fi box in room 3. Later tests point to the main router: its Wi-Fi sometimes loses "announcements to everyone", so devices cannot find each other. We added a second Wi-Fi name, **emilyn-iot**, that only the main router has. Smart devices that use it cannot jump to another box. Phones stay on **emilyn**.

```mermaid
flowchart LR
    L["🔋 Inverter stick"] -- "emilyn-iot<br/>(after we move it)" --> R["📶 Main router only"]
    P["📱 Phones, laptops"] -- "emilyn" --> R
    P -- "emilyn" --> A["Room 3 / room 1"]
```

**Status: broadcast fix applied 13:36, being watched until 31 Dec. Devices are being moved to `emilyn-iot`. Upstairs Wi-Fi was not renamed.**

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

## Fix applied (13:36): send each broadcast to every device individually

Added to `default_radio0`, `default_radio1` and `iot_radio0`:

```sh
for s in default_radio0 default_radio1 iot_radio0; do
  uci add_list wireless.$s.hostapd_bss_options='multicast_to_unicast=1'
done
uci commit wireless && wifi reload
```

On OpenWrt 25.12 use this form, **not** `multicast_to_unicast` or `multicast_to_unicast_all`, which have side effects there: <https://forum.openwrt.org/t/multicast-to-unicast-with-multiple-bugs-and-proposed-fixes/255362>.

| Test at 13:39, 17 devices | Result |
|---|---|
| Found by broadcast | 15 of 17 (the five that failed at 13:22 now answer) |
| Bedroom aircon | was still reconnecting, back at 13:40 |
| Inverter stick | joined 13:37, went silent at 13:37:58, rejoined by itself 13:44:48 |

- The Wi-Fi restart alone may have cleared the fault. Repeat the test on 31 Dec to know if the setting keeps it fixed.
- The stick also went silent after joining the **main** router, so it seems to struggle after any reconnect. Room 3 is not the only cause.

**To undo this setting:** `uci del_list wireless.<section>.hostapd_bss_options='multicast_to_unicast=1'` for each section, then `uci commit wireless && wifi reload`.

## Moving devices to `emilyn-iot` (started 14:00)

| Device | Status at 14:23 |
|---|---|
| Water pump, washing machine, freezer, living room outlet, refrigerator, garage/CCTV plug, house meter, internet outlet | ✅ on `emilyn-iot` |
| Inverter logger (.250) | ✅ on `emilyn-iot` since about 14:49, moved by Kevin. Signal -60 dBm |
| Front house light (.61), laundry (.72) | stay on `emilyn`: still there, and some eWeLink devices have no *WiFi Settings* option |
| Camera 7, "living room 360" (.37, Tapo C210, firmware 1.5.4) | stays on `emilyn`: no *Switch Wi-Fi* option in the Tapo app. Update 1.5.5 is available, not installed |
| Camera 1, "masters-bedroom" (.31, Tapo C100, firmware 1.3.17) | stays on `emilyn`: no *Switch Wi-Fi* option |
| "mama 2nd floor" (Tapo) | stays on `emilyn`: no *Switch Wi-Fi* option |
| Other home cameras | not checked |

*Wi-Fi Backup* in the Tapo app is not a way to change network: it only switches to a Tapo hub's hotspot. Left off.
Moving a camera without *Switch Wi-Fi* means resetting it and setting it up again, one at a time.

**The ICT cameras in the Tapo app belong to the office. Do not change them.**

After the 13:36 Wi-Fi restart, some plugs left the main router, and Home Assistant stopped getting their readings. The washing machine plug recovered once it joined `emilyn-iot`.

**How:** phone on `emilyn-iot` → eWeLink → device → ⋯ → WiFi Settings → enter the password → Save. Never tap *Delete device*.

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
