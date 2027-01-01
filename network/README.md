# Network

> ### 💬 In plain words
> This page explains **how the internet and Wi-Fi are set up** in our house: the main router, the two Wi-Fi boxes upstairs, and which "lane" (channel) each one uses so they don't interfere.
>
> **Who needs this?** Kevin, or anyone fixing the network. Everyone else: see the [Household Guide](../HOUSEHOLD-GUIDE.md).
>
> **New word?** Check the [glossary](../GLOSSARY.md).

## Topology

```mermaid
flowchart TB
    ISP["🌐 ISP modem<br/>WAN 192.168.254.x"] --> GW
    subgraph GW["gateway · TP-Link Archer AX23 · OpenWrt 25.12.7 · 192.168.88.1"]
        direction LR
        R24["2.4 GHz · ch 6 · 20 MHz"]
        R5["5 GHz · ch 36 · 80 MHz"]
    end
    GW -- "lan1 · 100 Mbps ⚠️" --> L1["device TBD<br/>(check cable)"]
    GW -- "lan3 · 1 Gbps" --> NVRSIDE["PoE switch + NVR .6<br/>+ wired cameras"]
    GW -- "lan4 · 1 Gbps" --> WIRED["wired devices"]
    GW -- cable --> AP3["ap-rm3-2f · .252<br/>PLDT HG6245D (AP only)<br/>2.4 ch 1 · 5 GHz ch 60"]
    GW -- cable --> AP1["ap-rm1-2f · .251<br/>offline · plan ch 11 / 149"]
    R24 -. Wi-Fi .-> TAPO["Tapo cameras · IoT · phones"]
    R24 -. Wi-Fi .-> LOG["Inverter logger .250"]
    GW --> HA["Home Assistant .245"]
    GW --> DNS["dns.home.lan .254 (DNS)"]
```

## Router (OpenWrt)

| Setting | Value |
|---|---|
| Model | TP-Link Archer AX23 v1 (MediaTek MT7621, MT7915 Wi-Fi, 128 MB RAM) |
| Firmware | OpenWrt 25.12.7 — upgraded 2026-12-29 |
| Hostname | `gateway` |
| LAN | 192.168.88.1/24 on `br-lan` |
| WAN | DHCP from ISP modem |
| DHCP pool | start `100`, limit `101` → **.100–.200** |
| Internet use | sent to Home Assistant every 15 seconds, see [bandwidth](bandwidth/README.md) |
| Smart device Wi-Fi | `emilyn-iot`, main router 2.4 GHz only, same network and password as `emilyn` |
| Lease time | 6h |
| DHCP option 6 (DNS) | `192.168.88.254, 94.140.14.15` (AdGuard family filter as second) |
| Static reservations | see [ip-plan.md](ip-plan.md) |

### Address ranges (convention)

| Range | Use |
|---|---|
| .1 | Router |
| .2–.99 | Static reservations: NVR (.6), cameras (.31–.44), IoT (.60–.68) |
| .100–.200 | Dynamic DHCP pool |
| .201–.254 | Static reservations: servers, access points, inverter logger |

> Keep fixed-IP devices **outside** .100–.200. On 2026-12-06 the pool ran to .254 and handed .252 to a Sonoff while the room-3 AP also used .252 — see changelog.

## Wi-Fi

All APs broadcast SSID `emilyn`, same password, so devices roam between them.

### 2.4 GHz channel plan (non-overlapping 1 / 6 / 11, 20 MHz)

Think of the 2.4 GHz band as a 3-lane road. Each access point gets its own lane so they don't slow each other down.

```mermaid
flowchart LR
    subgraph L1["Lane 1 — channel 1"]
        A3["ap-rm3-2f (room 3)"]
    end
    subgraph L6["Lane 2 — channel 6"]
        GWR["Main router"]
    end
    subgraph L11["Lane 3 — channel 11"]
        A1["PLDT box .249 (room 1)"]
    end
```

| Before (2026-12-06 morning) | After |
|---|---|
| Router ch 1 + inverter hotspot ch 1 + room-3 AP ch 13 at 40 MHz (overlapping) | Router ch 6 · room-3 AP ch 1 · inverter hotspot off · room-1 AP → ch 11 |

| AP | Channel | Width | Security |
|---|---|---|---|
| Router (gateway) | **6** | 20 MHz (HE20) | WPA2-PSK (CCMP) |
| ap-rm3-2f (.252) | **1** | 20 MHz | WPA/WPA2 mixed TKIP+AES (locked by PLDT firmware) |
| PLDT box, room 1 (.249) | **11** (fixed 2027-01-01, was automatic) | 20 MHz | WPA/WPA2 mixed TKIP+AES, Band Steering on |

### 5 GHz

| AP | Channel |
|---|---|
| Router | 36 / 80 MHz (covers 36–48) |
| ap-rm3-2f | 60 |
| PLDT box, room 1 (.249) | 132 / 80 MHz (seen in scans) |

### Router Wi-Fi config (`/etc/config/wireless`, relevant lines)

```
radio0 (2g): channel 6, htmode HE20, country PH
radio1 (5g): channel 36, htmode HE80, country PH, txpower 23
default_radio0 / default_radio1: ssid emilyn, encryption psk2+ccmp, network lan
```

### Rules of thumb

- Phones and computers use `emilyn`. `emilyn-iot` is for smart devices only: it is 2.4 GHz, which also disturbs Bluetooth.
- Different APs → **different** non-overlapping channels (only valid because APs are wired back to the router).
- 2.4 GHz always **20 MHz**.
- Neighbour networks seen in scans (all weak, −85 to −95 dBm): Converge, PLDTHOMEFIBRd26f0, Amed, BAYANI2025_2.4G.
- The inverter logger's setup hotspot (`AP_1144508569`) used to sit on the router's channel; it is now disabled (AP/STA mode) — see [solar](../solar/inverter-logger.md).

## Useful commands (SSH `root@192.168.88.1`)

```sh
# Wi-Fi status and clients
iwinfo phy0-ap0 info
iwinfo phy0-ap0 assoclist
iwinfo phy0-ap0 scan

# Recent connects/disconnects
logread | grep -E 'AP-STA-(CONNECTED|DISCONNECTED)' | tail -20

# Kernel messages (Wi-Fi firmware crashes, link flaps)
dmesg | grep -iE 'mt7915|timeout|restart|Link is'

# DHCP leases
cat /tmp/dhcp.leases
```

## Remote access

Tailscale runs inside Home Assistant. Test results, decisions (no DMZ, bridge mode or ZeroTier) and what to check: [remote-access.md](remote-access.md).

## Known issues

- **MT7915 Wi-Fi firmware hang** seen once (~2026-11-28): "Message timeout" → "Hardware restart was requested". All Wi-Fi clients drop briefly. Fix: update OpenWrt to the latest 24.10.x.
- **lan1** links at 100 Mbps with RX drops — check that cable/device.
- Router log buffer raised to 1024 KB on [2026-12-22](../changelog/2026-12-22-router-review.md).
