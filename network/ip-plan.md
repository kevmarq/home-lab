# IP Plan — Static DHCP Reservations

> ### 💬 In plain words
> Every gadget on our network has a fixed **"house number" (IP address)** so the router always knows where it is. This page is the address book.
>
> **Why it matters:** if two gadgets get the same number, both stop working properly — that happened on 2026-12-06 with a smart switch and an upstairs Wi-Fi box.

Source: OpenWrt `/etc/config/dhcp` host entries, 2026-12-29.

**Rule:** phones and guests get `.100`–`.200` automatically. Every smart device, camera, server and container gets a fixed address **outside** that range, so a router restart cannot give its number to someone else.

| IP | MAC | Name | Notes |
|---|---|---|---|
| 192.168.88.1 | — | gateway | OpenWrt router |
| 192.168.88.6 | 60:83:E7:DB:DC:D0 | nvr | VIGI NVR1016H |
| 192.168.88.31 | 60:A4:B7:F0:ED:C2 | cam1-c100 | Tapo C100 (NVR ch13, not connected) |
| 192.168.88.32 | 60:A4:B7:F0:E5:75 | cam2-c100 | Tapo C100 (NVR ch10, not connected) |
| 192.168.88.33 | 60:A4:B7:F0:EE:E2 | cam3-c100 | Tapo C100 (NVR ch12, not connected) |
| 192.168.88.34 | 60:A4:B7:F0:EF:34 | cam4-c100 | Tapo C100, Wi-Fi (NVR ch14) |
| 192.168.88.35 | F0:09:0D:7C:5C:BF | cam5-c110 | Tapo C110, Wi-Fi (NVR ch7) — weak signal −74 dBm |
| 192.168.88.36 | F0:09:0D:7C:5C:0C | cam6-c110 | Tapo C110, Wi-Fi (NVR ch8) |
| 192.168.88.37 | F0:A7:31:6B:E6:50 | cam7-c210 | Tapo C210, Wi-Fi (NVR ch11) |
| 192.168.88.38 | F0:A7:31:6B:F8:6B | cam8-c210 | Tapo C210, Wi-Fi (NVR ch9) |
| 192.168.88.39 | 5C:62:8B:E3:32:44 | cam9-VIGIC340-W1.0 | VIGI C340-W (NVR ch1) |
| 192.168.88.40 | 3C:64:CF:74:D5:C9 | cam10-VIGIC320I1.20 | VIGI C320I PoE (NVR ch2) |
| 192.168.88.41 | 3C:64:CF:9B:CB:C8 | cam11-VIGIC220I1.20 | VIGI C220I PoE (NVR ch3) |
| 192.168.88.42 | 78:20:51:AD:E8:A4 | cam12-EasyCamC320 | EasyCam C320 PoE (NVR ch4) |
| 192.168.88.43 | 78:20:51:AD:E5:62 | cam13-EasyCamC320 | EasyCam C320 PoE (NVR ch5) — check cable |
| 192.168.88.44 | 78:20:51:AD:E9:B4 | cam14-EasyCamC320 | EasyCam C320 PoE (NVR ch6) |
| 192.168.88.60 | B0:E4:D5:B3:0D:41 | Chromecast | |
| 192.168.88.61 | 9C:9C:1F:89:45:C1 | ESP8945C1 | IoT |
| 192.168.88.62 | 24:D7:EB:0C:19:B8 | espressif | IoT |
| 192.168.88.63 | 08:F9:E0:74:2B:E9 | ESP742BE9 | IoT |
| 192.168.88.64 | 08:F9:E0:74:19:42 | ESP741942 | IoT |
| 192.168.88.65 | 7C:B9:4C:B7:9F:41 | BouffalolabBL602-b79f41 | Sonoff S40, living room outlet |
| 192.168.88.66 | E8:DB:84:9F:39:3A | ESP9F393A | IoT |
| 192.168.88.67 | 08:F9:E0:76:B3:22 | ESP76B322 | IoT |
| 192.168.88.68 | 08:F9:E0:73:80:B7 | ESP7380B7 | IoT |
| 192.168.88.69 | 08:F9:E0:76:AE:18 | water-pump-plug | Sonoff S31 |
| 192.168.88.70 | AC:15:18:E9:06:B4 | house-meter | Sonoff POW CT |
| 192.168.88.71 | 24:94:94:92:84:59 | sonoff-s40-b | Sonoff S40, washing machine |
| 192.168.88.72 | 3C:61:05:81:69:8B | laundry-rear | Sonoff BASIC R3, Laundry Rear house |
| 192.168.88.73 | 20:F1:B2:50:6F:DC | lwip0 | Solar battery "SmartLi 2" (320 Ah, Tuya Wi-Fi) |
| 192.168.88.74 | 30:48:7D:7E:86:96 | tuya-unnamed | Solar battery "SmartLi" (320 Ah, Tuya Wi-Fi) |
| 192.168.88.75 | CC:F4:11:C1:07:81 | nest-mini | Google Nest Mini |
| 192.168.88.76 | D8:1F:12:DE:BE:0A | tuya-garage-lights | Tuya 4-channel light switch. **Tuya Local in Home Assistant stores this address**: change it there too if it ever moves |
| 192.168.88.77 | 54:3A:D6:ED:9B:60 | Samsung | Samsung TV |
| 192.168.88.80 | E8:DB:84:9D:FA:3F | zbbridge | Sonoff Zigbee bridge (offline 2026-12-29) |
| 192.168.88.81 | 3C:61:05:81:69:1A | exhaust-fan | Offline 2026-12-29 |
| 192.168.88.82 | 70:03:9F:76:2D:C9 | switch-aircon | Offline 2026-12-29 |
| 192.168.88.83 | 8C:AA:B5:66:7C:6E | electric-fan-2 | Offline 2026-12-29 |
| 192.168.88.84 | 3C:61:05:81:6E:F3 | parking-light | Offline 2026-12-29 |
| 192.168.88.85 | 9C:9C:1F:89:43:50 | outside-light | Offline 2026-12-29 |
| 192.168.88.86 | 9C:9C:1F:89:45:30 | living-room-light | Offline 2026-12-29 |
| 192.168.88.230 | C0:18:50:5E:F4:E6 | pve (second address) | Spare way in to the laptop server while .249 is shared. Temporary until [second-address.sh](../proxmox/second-address.sh) is run. **Don't give .230 to anything else** |
| 192.168.88.231 | BC:24:11:C4:28:9E | downtify | Container 101 |
| 192.168.88.232 | BC:24:11:1F:FC:70 | isponsorblocktv | Container 103 |
| 192.168.88.233 | BC:24:11:A6:41:5C | airconnect | Container 104 |
| 192.168.88.234 | BC:24:11:C9:27:76 | paleco-rate | Container 106 |
| 192.168.88.235 | — | desktop | Linux desktop, container 108 on the laptop server. Installed 30 Dec 2026 |
| 192.168.88.240 | BC:24:11:12:A8:8E | transient-web | Booking site, container 107 on the laptop server. Address set in the container, not on the router. **Don't give .240 to anything else** |
| 192.168.88.245 | 02:3F:72:7B:91:8B (VM)<br/>B8:27:EB:EF:3E:6E (old Pi) | hass-old | Home Assistant (port 8123), virtual machine on the laptop server. The old Pi shares this entry as a spare: **never run both at once** |
| 192.168.88.246 | F8:2A:53:83:34:12 | airconmasterbedroom | Midea AC |
| 192.168.88.247 | F4:28:9D:7D:21:6B | home-miniPC | |
| 192.168.88.248 | 84:06:FA:DD:3B:A0 | fiberhome-box | Access point, almost certainly 2F room 1. Reserved 2026-12-30, **but the box itself still uses .249** until its own setting is changed |
| 192.168.88.249 | C0:18:50:5E:F4:E6 | pve | Acer laptop running Proxmox VE (port 8006). Address set on the laptop and reserved on the router (2026-12-28). ⚠️ **Also used by the access point reserved as .248** ([2026-12-30](../changelog/2026-12-30-duplicate-address-249.md)) |
| 192.168.88.250 | 74:E9:D8:E0:AE:80 | solar-inverter | Solarman LSW-5 logger (local port 8899) |
| 192.168.88.251 | FC:3F:FC:78:0D:37 | ap-rm1-2f | Access point, 2F room 1 |
| 192.168.88.252 | 6C:A4:D1:DE:EE:80 | ap-rm3-2f | PLDT Fiberhome HG6245D as AP, 2F room 3 |
| 192.168.88.253 | 00:15:5D:38:01:01 | homeassistant | MAC prefix 00:15:5D = Hyper-V virtual machine |
| 192.168.88.254 | B8:27:EB:53:D2:F7 | pi2b | Raspberry Pi — primary DNS handed out by DHCP |

## Adding a reservation (SSH)

```sh
uci add dhcp host
uci set dhcp.@host[-1].name='<name>'
uci set dhcp.@host[-1].mac='<AA:BB:CC:DD:EE:FF>'
uci set dhcp.@host[-1].ip='192.168.88.<n>'
uci changes dhcp          # preview
uci commit dhcp && service dnsmasq restart
```
