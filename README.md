# Home Lab — Network, CCTV, Solar & Home Assistant

Documentation for the home network, CCTV/NVR system, solar inverter, and Home Assistant setup.

> **No secrets in this repo.** Wi-Fi passwords, device logins, logger hotspot passwords and account emails are intentionally left out. Keep them in a password manager.

## At a glance

| Area | Key facts |
|---|---|
| Router | TP-Link Archer AX23 v1 running **OpenWrt 25.12.7** (`gateway`, 192.168.88.1) |
| LAN | 192.168.88.0/24 · DHCP pool **.100–.200** · DNS handed out: `.254` (`dns.home.lan`, the pi2b) and AdGuard `94.140.14.15` |
| Wi-Fi | SSID `emilyn` on router + 2 access points (2nd floor, rooms 1 and 3) |
| CCTV | TP-Link **VIGI NVR1016H** (192.168.88.6) · 11 active cameras (6 PoE wired, 5 Tapo Wi-Fi) |
| Solar | **SRNE HESP 12 kW** hybrid inverter · **Solarman LSW-5** Wi-Fi logger (192.168.88.250), zero-export |
| Electrical panel | Koten 100 A main + 13 two-pole bolt-on breakers · [checks needed](electrical/README.md#electrician-checklist) |
| Home Assistant | HA OS / Core 2026.12.3 on a virtual machine on the **laptop server** (192.168.88.245:8123) |
| Laptop server | Acer TravelMate P214-52 running **Proxmox VE 9.3.1** (192.168.88.230:8006), lid closed |
| Utility | PALECO (dynamic monthly rate, tracked in `input_number.paleco_residential_rate`) |

## 👪 For everyone at home

Start with **[HOUSEHOLD-GUIDE.md](HOUSEHOLD-GUIDE.md)** — pictures of how power, Wi-Fi and CCTV work, and what to do when something stops working.

## 📖 New to this?

See the [word list (glossary)](GLOSSARY.md) for simple meanings of technical words.

## Contents

- [network/](network/README.md) — topology, IP plan, Wi-Fi channel plan, OpenWrt settings
- [network/ip-plan.md](network/ip-plan.md) — static DHCP reservations
- [network/remote-access.md](network/remote-access.md) — opening Home Assistant away from home (Tailscale), test results, what to check
- [network/openwrt-upgrade-guide.md](network/openwrt-upgrade-guide.md) — router upgrade and recovery steps
- [cctv/](cctv/README.md) — NVR, cameras, recording settings, known issues
- [solar/](solar/inverter-logger.md) — SRNE inverter + Solarman LSW-5 logger settings
- [electrical/](electrical/README.md) — main breaker panel: breaker map, safety, electrician checklist
- [home-assistant/](home-assistant/README.md) — platform, integrations, devices, energy dashboard, automations
- [proxmox/](proxmox/README.md) — laptop server: settings, care, troubleshooting
- [changelog/](changelog/) — dated records of changes made
- [TODO.md](TODO.md) — open items and recommended upgrades
