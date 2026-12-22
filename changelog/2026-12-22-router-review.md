# 2026-12-22 — Router check-up

> ### 💬 In plain words
> We checked the main router. It is working well and nothing from the internet can get in. Four small settings were tidied up. The most important job left is a **software update**, because the router's current version no longer gets security fixes. That will be done in the daytime, since the Wi-Fi will go off for several minutes.

**Status: four small settings changed. Software update still to do.**

```mermaid
flowchart LR
    A["Router check-up"] --> B["✅ Done:<br/>clock, DNS, log, old rule"]
    A --> C["⏳ Next: software update<br/>in the daytime"]
    A --> D["⏳ Buy a UPS<br/>for power dips"]
    A --> E["⏳ Room 1 Wi-Fi box<br/>back on"]
```

## Changes made

| Setting | Before | After |
|---|---|---|
| Time servers | `ntp.pagasa.dost.gov.ph` only | Added `0.asia.pool.ntp.org`, `time.cloudflare.com` |
| `network.lan.dns` | `.254` and `.1` (the router itself, ignored with a warning) | `.254` only |
| Log size | 128 KB (about 80 minutes) | 1024 KB |
| Firewall rule "Allow Zero Tier" | LAN → WAN UDP 9993 (already allowed anyway) | Removed |

The LAN and internet links stayed up during the change.

> **Open issue:** after the log was resized, the router log page stayed empty, although the log service (`logd -S 1024`) is running. Likely cause (not confirmed): the Wi-Fi and DHCP services are still attached to the old log. A router reboot should reconnect them. Internet, Wi-Fi and the other settings are not affected.

## Findings

- **OpenWrt 24.10.4 is out of support** (24.10 ended September 2026). Supported series: 25.12. Archer AX23 v1 support for 25.12 still has to be confirmed in the firmware selector.
- **Power problem on 21 December:** router restarted at 07:41. At 07:53 the wired links dropped, the same minute Home Assistant went down. Internet link stable since about 08:04 that day.
- **Weak Wi-Fi:** 27 devices on the router's 2.4 GHz. Three phones/tablets at −87 to −91 dBm, `cam5-c110` at −73 dBm.
- **lan1** had no cable link at the time of the check.
- **DNS given to devices:** `192.168.88.254` and `94.140.14.15` (AdGuard family filter), not `.1` as documented before. Devices may use either one.

## Already good

- No port forwards; firewall blocks incoming connections.
- WPA2 with AES (CCMP); channels 6 and 36 as planned.
- Low load, no errors on the wired ports.

## How to undo

```sh
uci del_list system.ntp.server='0.asia.pool.ntp.org'
uci del_list system.ntp.server='time.cloudflare.com'
uci set system.@system[0].log_size='128'
uci add_list network.lan.dns='192.168.88.1'
uci changes    # preview
uci commit && service sysntpd restart && service log restart && service network reload
```
