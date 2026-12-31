# 31 Dec 2026: every name at home now ends in home.lan

💬 **In plain words:** Equipment in the house can now be opened by name instead of by number. Example: `http://home-assistant.home.lan:8123`. Before, some names ended in `.lan` and some in `.pi2b.lan`. Wi-Fi, internet and existing links did not change.

```mermaid
flowchart LR
  D["📱 Phone or computer<br/>asks for nvr.home.lan"] --> T["🍓 dns.home.lan<br/>(Technitium, .254)"]
  T -- "in its list of 49 names" --> A["answers .6"]
  T -- "not in the list" --> R["📶 Router (.1)"]
```

## Changed

| Where | Before | After |
|---|---|---|
| Router, DHCP and DNS: `domain` / `local` | `lan` / `/lan/` | `home.lan` / `/home.lan/` |
| Technitium: server name | `pi2b` | `dns.home.lan` |
| Technitium: zone `home.lan` | none | Conditional Forwarder to 192.168.88.1, plus 49 names ([home.lan.zone](../network/dns/home.lan.zone)) |
| Technitium: number-to-name for .254 | old pi2b name | `dns.home.lan` |
| Technitium: zone `pi2b.lan` | 4 names, `hass` pointed to the old .253 | deleted, copy in [pi2b.lan.removed.zone](../network/dns/pi2b.lan.removed.zone) |
| Technitium: app *DNS Rebinding Protection*, `privateDomains` | `home.arpa` | `home.arpa`, `home.lan` (added 20:14 with Kevin's yes) |

The Raspberry Pi itself was not touched.

## Checked

- House names, google.com and paleco.net resolve. Home Assistant opens by name (200).
- All 11 names the router knew in .100 to .200 also show in Technitium.
- No use of `pi2b.lan` found in this repo, on the laptop server or in its running containers. Phones, Home Assistant and other computers were not searched.
- After the exception: all 11 names known to the router now give the right address. Protection still works for other domains: `192-168-88-1.sslip.io` gives an address at 1.1.1.1 and nothing at Technitium.

## Open

- Short names (`nvr`) work on a device only after it reconnects to Wi-Fi.
- If a device uses the second DNS server (AdGuard, 94.140.14.15), home names do not work for that lookup.

## Undo

1. Router: LuCI → Network → DHCP and DNS: *Local domain* `lan`, *Local server* `/lan/`, Save & Apply.
2. Technitium → Settings: *DNS Server Domain* `pi2b`.
3. Technitium → Zones: delete `home.lan`. Add primary zone `pi2b.lan` and import `pi2b.lan.removed.zone`.
4. Technitium → Apps → DNS Rebinding Protection → Config: remove `"home.lan"` (and the comma before it), Save.
