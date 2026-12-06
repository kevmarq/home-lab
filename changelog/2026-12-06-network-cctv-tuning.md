# 2026-12-06 — Network & CCTV dropout investigation and fixes

## 💬 What happened, in plain words

**The problem:** CCTV videos had missing parts, on both the Wi-Fi cameras and the cameras with cables.

**What we found (4 main causes):**

| | Cause | Simple explanation | Fixed? |
|---|---|---|---|
| 1 | 📶 Crowded Wi-Fi | The main router and the inverter's setup hotspot were sharing the same busy Wi-Fi "lane" with about 25 gadgets. Wi-Fi cameras kept losing their turn. | ✅ Moved the router to an empty lane (channel 6) and turned off the inverter hotspot |
| 2 | 🏠 Two gadgets, one house number | The router gave the laundry-area smart switch the **same address** as the Room 3 Wi-Fi box. Both fought over it; the switch kept disconnecting every 20 seconds. | ✅ Router now hands out addresses only from a range that doesn't overlap fixed devices |
| 3 | ⚡ Brownouts | Short power dips turned off the camera equipment for a few seconds, so several cameras lost video at the same time. | ⏳ Needs a **UPS** (backup battery box) |
| 4 | 💽 Slow hard drive | The CCTV recorder uses a **laptop** hard drive, which can't keep up with 11 cameras recording all day. | ⏳ Needs a **CCTV hard drive** (WD Purple or Seagate SkyHawk) |

**The Wi-Fi "lanes" before and after:**

```mermaid
flowchart LR
    subgraph BEFORE["❌ Before"]
        direction TB
        B1["Lane 1: Main router<br/>+ inverter hotspot<br/>+ ~25 gadgets"]
        B13["Lane 13 (wide, overlapping):<br/>Room 3 Wi-Fi box"]
    end
    subgraph AFTER["✅ After"]
        direction TB
        A1["Lane 1: Room 3 Wi-Fi box"]
        A6["Lane 6: Main router"]
        A11["Lane 11: Room 1 Wi-Fi box<br/>(when turned back on)"]
    end
    BEFORE --> AFTER
```

**Result so far:** no camera has lost video since 7:53 AM on Dec 6, and the laundry smart switch works again in the app.

---

# Technical details

## Problem

Frequent gaps in NVR playback on both Wi-Fi and wired cameras.

## Findings

| # | Finding | Evidence |
|---|---|---|
| 1 | Router 2.4 GHz on crowded **ch 1**, ~25 clients, plus the inverter logger hotspot on the same channel | `iwinfo scan`, assoclist |
| 2 | 2.4 GHz radio had **no country** set; security was **psk-mixed** (TKIP) | `/etc/config/wireless` |
| 3 | MT7915 Wi-Fi firmware hang once (~11-28) → all Wi-Fi clients dropped | `dmesg`: "Message timeout", "Hardware restart was requested" |
| 4 | Power blips reset wired gear: router reboot 11-25 21:40; lan1/3/4 link loss 11-29 05:57 — both match NVR "Video loss" on wired channels to the second | `dmesg`, NVR Event Information |
| 5 | NVR records to a **2.5" laptop HDD** (SMR); "Record Exception" on Ch1/5/6/7/8 | NVR events, user confirmed |
| 6 | DHCP pool was .100–**.254**; it handed **.252** to Sonoff `ESP_81698B` while the room-3 AP also used .252 → Sonoff reconnected every ~21 s, showed Unavailable in HA | dnsmasq/hostapd logs |
| 7 | Room-3 AP (PLDT HG6245D) on **ch 13, 20/40 MHz** overlapping 9–13 | channel analysis |
| 8 | Inverter logger in **AP+STA**: setup hotspot always on, on the router's channel, password printed on the stick | logger config_hide.html |

## Changes made

### Router (OpenWrt)

```sh
uci set wireless.radio0.country='PH'
uci set wireless.radio0.channel='6'
uci set wireless.default_radio0.encryption='psk2+ccmp'
uci set wireless.default_radio1.encryption='psk2+ccmp'
uci commit wireless && wifi reload

uci set dhcp.lan.limit='101'                 # pool .100–.200
uci commit dhcp && service dnsmasq restart

uci add dhcp host
uci set dhcp.@host[-1].name='ap-rm3-2f'
uci set dhcp.@host[-1].mac='6C:A4:D1:DE:EE:80'
uci set dhcp.@host[-1].ip='192.168.88.252'
uci commit dhcp && service dnsmasq restart

# renamed existing reservation ap-2f -> ap-rm1-2f (.251)
uci set dhcp.<section>.name='ap-rm1-2f'
uci commit dhcp && service dnsmasq restart
```

### Room-3 AP (PLDT HG6245D, web UI https://192.168.88.252)

- Network → Wlan Settings → Basic: bandwidth **20 MHz**, channel **1** (was 20/40 MHz, ch 13).
- 5 GHz left on ch 60. Security page is locked by PLDT firmware (stays WPA/WPA2 mixed).

### Inverter logger (LSW-5)

- `config_hide.html` → Mode Select **AP/STA** (was AP+STA), then restart. Hotspot `AP_1144508569` no longer broadcast; HA "Access Point" = off.

### NVR

- No change needed: all wired channels already H.265+ at 2048 kbps max; continuous recording confirmed.

## Results

- Sonoff `ESP_81698B` moved to .129, stopped cycling; HA "Laundry Rear house" available again.
- .252 answers only as the AP; router has a reservation for it.
- 2.4 GHz plan: router ch 6, room-3 AP ch 1, inverter hotspot gone.
- NVR: no new video loss on any channel after 07:53 (check again after a week).
- HA: inverter updating every ~5 s, 63/64 entities OK (Cloud unavailable by design).

## Still open

See [TODO.md](../TODO.md).
