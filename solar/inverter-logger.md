# Solar — SRNE Inverter & Solarman LSW-5 Logger

> ### 💬 In plain words
> The **inverter** runs all the house's electricity. A **small black stick** plugged into it (the "logger") sends its readings to Home Assistant so we can see solar, battery and PALECO use on the phone.
>
> **Most important rule:** don't change settings on the inverter or the stick, and never press the stick's reset button, unless Kevin says so.

## How the data flows

```mermaid
flowchart LR
    INV["SRNE HESP 12 kW<br/>inverter"] -- "serial cable<br/>9600 8N1" --> STICK["LSW-5 logger stick<br/>192.168.88.250"]
    STICK -- "Wi-Fi" --> RT["Router"]
    RT -- "port 8899<br/>every ~5 s" --> HA["Home Assistant<br/>Solarman integration"]
    STICK -. "cloud upload (failing, harmless)" .-> CLOUD["Solarman cloud"]
    STICK -. "hotspot only if Wi-Fi lost<br/>(AP/STA mode)" .-> AP["AP_1144508569"]
```

## Inverter

| Item | Value |
|---|---|
| Inverter | **SRNE HESP 12 kW** hybrid (48 V) |
| Export | **Zero-export** (export to grid disabled) |
| Wiring | All house loads on inverter output; "Paleco Input" breaker feeds the inverter's grid input; grid assists during water pump / aircon starts and when the battery runs out |
| Home Assistant | Solarman integration (davidrapan), profile **ASF**, local polling every ~5 s |
| Firmware | Not exposed in HA; check on inverter LCD (CPU1/CPU2/LCD). Reference versions reported by other HESP 12 kW owners: main 8.31.202, LCD 5.34.070 |

Battery settings currently set via HA (2026-12-06): Discharge Limit 15 %, Discharge Start 40 %, Discharge Stop 21 %.

## Logger stick

| Item | Value |
|---|---|
| Model | IGEN / Solarman **LSW-5** stick logger |
| Serial | 1144508569 |
| Firmware | `LSW5_01_2423_SS_00_00.00.00.08`, web UI 1.0.24 |
| IP / MAC | 192.168.88.250 (reserved) / 74:E9:D8:E0:AE:80 |
| Web UI | `http://192.168.88.250` · hidden advanced page: `http://192.168.88.250/config_hide.html` |
| Hotspot SSID | `AP_1144508569` (password printed on the stick) |
| LEDs | NET / COM / READY all green = connected to router, talking to inverter, running |

### Settings (config_hide.html)

| Setting | Value | Notes |
|---|---|---|
| **Mode Select** | **AP/STA** (changed from AP+STA on 2026-12-06) | Hotspot only turns on if the stick can't join Wi-Fi |
| Working mode | Data collection | **Do not change** to Transparency — breaks HA/cloud |
| Server A / Optional | access3.solarmanpv.com (47.91.95.200) :10443 TCP | Solarman cloud — currently unreachable, harmless |
| Serial | 9600 8N1, flow control off | Must match inverter |
| Internal server | TCP-Server, port **8899**, timeout 300 s | **Used by Home Assistant — never change** |
| Invertor Brand Select | blank | Leave blank |
| DNS (Quick Set) | 80.240.0.66 | Built into firmware; ignores router DNS. Only affects its cloud lookups |

### Do / don't

- **Don't** run firmware upgrades (logger or inverter) unless SRNE/Solarman asks for a specific fault. Solarman updates have changed local port 8899 behaviour on some loggers. Inverter files are model- and grid-standard-specific and are flashed with SRNE iPower over USB.
- **Don't** change the router SSID/password without remembering the logger: with AP/STA it will re-open its hotspot if it can't connect, so you can reconfigure it. Last resort: hold the stick's reset button.
- Duplicate ping replies ("DUP!") from .250 are a quirk of the stick's Wi-Fi module and are harmless.
- Optional: block the logger's internet access on the router (keeps it fully local, stops cloud firmware pushes):

```sh
uci add firewall rule
uci set firewall.@rule[-1].name='Block-inverter-logger-WAN'
uci set firewall.@rule[-1].src='lan'
uci set firewall.@rule[-1].src_ip='192.168.88.250'
uci set firewall.@rule[-1].dest='wan'
uci set firewall.@rule[-1].target='REJECT'
uci changes firewall
uci commit firewall && service firewall restart
```
