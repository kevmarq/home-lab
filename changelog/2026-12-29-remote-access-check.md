# 2026-12-29 — Why Tailscale was dropping

> ### 💬 In plain words
> Opening Home Assistant away from home was slow and sometimes failed. On Globe mobile data it was fast and never failed in our test. On Smart it was slower and failed a few times. Nothing at home needed fixing.

**Status: checked. No router, modem or Home Assistant settings were changed.**

## What we found

- Home Assistant's Tailscale had run for 23 hours since the move to the laptop, with no crashes or lost connections in its log.
- Home internet: 0 of 20 test packets lost. Modem fibre signal: -18.5 dBm.
- iPhone on Smart: through a relay, 4 of 18 tries failed.
- iPhone on Globe: direct, 0 of 15 failed.
- Emilyn's Tecno on home Wi-Fi: direct, 0 of 15 failed.
- Before the move, the old Raspberry Pi often stopped Tailscale when its memory ran out. That probably caused many of the earlier drops. See [2026-12-21](2026-12-21-home-assistant-restarts.md).

## Also learned

- Globe shares our public address with other customers, so DMZ, port forwarding and bridge mode would not help.
- A direct connection still works through that shared address when the phone is on Globe.
- `test-ipv6.com` wrongly said Globe had no IPv6, because many of its checks were blocked. An IPv6-only page loaded fine.

Full results, decisions and what to check: [network/remote-access.md](../network/remote-access.md).
