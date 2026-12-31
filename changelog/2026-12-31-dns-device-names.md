# 2026-12-31 — Device names in the DNS server (Technitium)

> ### 💬 In plain words
> The DNS server (the "phone book" of our network, on the small Raspberry Pi) only showed numbers like `192.168.88.68`. It now shows names for the house equipment, like `plug-freezer`. **Phones and tablets are not named there**, because that server also keeps a list of the sites each device looks up.

```mermaid
flowchart LR
    T["📒 DNS server .254<br/>who is .68?"] --> L["Its own list<br/>46 house devices"]
    L --> N["plug-freezer"]
    T -. "not set up: ask the router<br/>for phones too" .-> R["📶 Router"]
```

## What was wrong

Technitium has its own reverse zone `88.168.192.in-addr.arpa` with a single name in it, so it answered "no name" for everything else and never asked the router.

## What was done, 19:50

- 46 names imported into that zone: servers, cameras, plugs, meter, lights, batteries, TV, speaker, mini PC, Wi-Fi boxes. List: [names.zone](../network/dns/names.zone). The old entry for `.254` was kept.
- These are names for numbers only. Typing `plug-freezer.home.lan` in a browser does not work.

## Found

- The app *Query Logs (Sqlite)* is **on**: last 10,000 lookups, up to 7 days, with the device address on each line. Only its settings were read, not the log.

## Open choice for Kevin

Let Technitium ask the router (convert the zone to a *Conditional Forwarder* to 192.168.88.1). Then every device has its name, always up to date. Suggested only together with switching the query log off, so there is no list of sites per person.

**Undo:** in the zone, delete the PTR records in names.zone.
