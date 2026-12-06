# 2026-12-06 — Network & CCTV dropout investigation and fixes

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
