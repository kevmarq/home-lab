# 2026-12-31 — Device names in the DNS server (Technitium)

> ### 💬 In plain words
> The DNS server (the "phone book" of our network, on the small Raspberry Pi) only showed numbers like `192.168.88.68`. It now shows names for the house equipment, like `plug-freezer`. For other devices it asks the router, if the device gave the router a name.

```mermaid
flowchart LR
    T["📒 DNS server .254<br/>who is .68?"] --> L["Its own list<br/>46 house devices"]
    L --> N["plug-freezer"]
    T -- "not in the list" --> R["📶 Router"]
```

## What was wrong

Technitium has its own reverse zone `88.168.192.in-addr.arpa` with a single name in it, so it answered "no name" for everything else and never asked the router.

## What was done, 19:50

- 46 names imported into that zone: servers, cameras, plugs, meter, lights, batteries, TV, speaker, mini PC, Wi-Fi boxes. List: [names.zone](../network/dns/names.zone). The old entry for `.254` was kept.
- These are names for numbers only. Typing `plug-freezer.home.lan` in a browser does not work.

## Found

- The app *Query Logs (Sqlite)* is **on**: last 10,000 lookups, up to 7 days, with the device address on each line. Only its settings were read, not the log.

## Router names, changed by Kevin about 20:00

- Kevin converted the zone to a *Conditional Forwarder* with a `FWD` record to 192.168.88.1, so Technitium asks the router for names that are not in its own list.
- Checked 20:02, read only: sites open, house names kept, and a name known only to the router (`iphone.lan`) shows on the dashboard.
- The query log is still on, so its lines can now be matched to device names.

**Undo this part:** delete the `FWD` record, then *Options → Convert Zone → Primary*. Check that the names are still there; if not, import [names.zone](../network/dns/names.zone).

**Undo the 46 names:** in the zone, delete the PTR records in names.zone.
