# Remote access — opening Home Assistant away from home

> ### 💬 In plain words
> **Tailscale** is a private, locked tunnel between our phones and the house. With it on, the Home Assistant app works from anywhere, as if we were at home. It works best on **Globe** mobile data. On **Smart** it still works, but it was slower and sometimes failed when we tested it.
>
> **New word?** Check the [glossary](../GLOSSARY.md).

## How it connects

```mermaid
flowchart LR
    P["📱 Phone away from home<br/>Tailscale ON"]
    H["🏠 Home Assistant"]
    R["☁️ Relay in Hong Kong<br/>or Singapore"]
    P -- "✅ Direct: fast (Globe)" --> H
    P -. "🐢 Long way (Smart)" .-> R
    R -.-> H
```

## If remote access stops working

1. Is **mobile data** on, with load or data left?
2. Open the **Tailscale** app. Does it say **Connected**? If not, tap **Connect**.
3. Close Home Assistant and open it again.
4. Two SIMs? Switch mobile data to **Globe**.
5. Still not working? Note the **time** and the **SIM** used, then tell Kevin.

On Android, let Tailscale run in the background without battery limits, or the phone may put it to sleep.

## Test results — 29 December 2026

From Home Assistant to each phone, using `tailscale ping`.

| Phone | Network | Path | Failed tries | Response time |
|---|---|---|---|---|
| iPhone | Smart LTE | Relay | 4 of 18 | 0.14–0.42 s in the good runs, up to 4.7 s in the bad one |
| iPhone | **Globe LTE** | **Direct** | **0 of 15** | **0.05–0.14 s** |
| Tecno (Android) | Home Wi-Fi | Direct | 0 of 15 | 0.006–0.25 s |

These are single short tests. Not yet known: whether the Smart failures came from low data balance, a weak signal, or Smart's network.

## Decisions

| Option | Decision | Why |
|---|---|---|
| ZeroTier | Not installed | Same job as Tailscale, and it would use the same phone networks |
| DMZ, port forwarding, bridge mode | **Don't bother** | Globe shares one public address among several customers (CGNAT). The modem's own address starts with `10.`, so new connections from outside never reach it |
| IPv6 for Home Assistant only | Not needed for now | Globe already connects directly, and Smart gave the phone no IPv6 |
| Cloudflare tunnel | Backup idea | Works with a shared address, but puts the login page on the internet. Needs two-step login on every account first |

**About IPv6:** it is off at home. The router has IPv6 disabled on `lan`, no `wan6` connection, and a firewall rule named `Block-LAN-IPv6`. The reason was not written down; it may be to protect the DNS filter. Find out before turning it on. If it is ever needed: test `wan6` first, do not announce IPv6 to the house, set an address by hand on the Home Assistant VM only, and block new incoming connections.

## Check it yourself

In the laptop server's shell. This only reads; it changes nothing. Get the phone's address from the Tailscale app.

```sh
qm guest exec 100 --timeout 60 -- docker exec app_a0d7b954_tailscale /opt/tailscale status
qm guest exec 100 --timeout 60 -- docker exec app_a0d7b954_tailscale /opt/tailscale ping -c 15 --timeout 2s --until-direct=false PHONE_ADDRESS
```

- `via DERP(hkg)` or `via DERP(sin)` = going through the relay.
- `via` followed by an IP address = direct.
- All `timed out` = first check that Tailscale is on.
