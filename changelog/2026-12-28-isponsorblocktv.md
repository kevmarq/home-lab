# 2026-12-28 — Fewer interruptions in YouTube on the TV

> ### 💬 In plain words
> The laptop server now watches what the **YouTube app on the Samsung TV** is playing. It skips the parts where the video maker talks about a sponsor, **mutes YouTube ads**, and presses **Skip Ad** when the button appears. You don't need to do anything.
>
> Ads without a Skip button still play, but without sound. **If the TV suddenly has no sound during an ad, that is normal.**

**Status: connected to the TV. Skipping a sponsor part has not been seen yet.**

```mermaid
flowchart LR
    TV["📺 Samsung TV<br/>YouTube app"] <-- "through YouTube" --> S["💻 Laptop server<br/>container 103"]
    S --> DB["📋 SponsorBlock<br/>public list of sponsor parts"]
```

## Settings

| Setting | Value |
|---|---|
| TV | Samsung AU7000 55" (192.168.88.115) |
| Skipped parts | Sponsors, self-promotion, "like and subscribe" reminders |
| YouTube ads | Muted, and skipped when possible |
| Autoplay | On |
| Report skipped parts to SponsorBlock | Off |
| Proxy | Off (not used at home) |

Settings file, inside container 103: `/var/lib/isponsorblocktv/config.json`

## Useful commands (laptop server shell)

```sh
pct exec 103 -- systemctl status isponsorblocktv --no-pager
pct exec 103 -- journalctl -u isponsorblocktv -n 20 --no-pager -o cat
pct enter 103        # then: iSponsorBlockTV setup-cli   (add a TV, change settings)
```

## How to undo

```sh
pct exec 103 -- systemctl disable --now isponsorblocktv
```
