# 2026-12-28 — PALECO price now updates by itself

> ### 💬 In plain words
> Home Assistant needs PALECO's price to show what our electricity costs. Kevin used to type it in every month. A small program now reads it from PALECO's picture and updates it.

**Status: running. The first real new month (December 2026) has not been posted yet.**

## What was added

- Container 106 `paleco-rate` on the laptop server (256 MB memory, 3 GB disk).
- Home Assistant automation "Energy: Auto-update PALECO rate". New rates are sent to Kevin's and Emilyn's phones. "Needs a check" goes to Kevin only.
- Details: [PALECO rate reader](../proxmox/paleco-rate/README.md).

## Test results

| Test | Result |
|---|---|
| Pictures from February to November 2026 | 10 of 10 read (September, October and November compared by eye: correct) |
| Pictures from December 2025 and January 2026 (older design) | Refused, as intended |
| Full run with November | ₱12.9578 accepted by Home Assistant |
| Second run | Nothing new, nothing sent |
| Wrong price of ₱99 sent on purpose | Refused, nothing changed |
| Alerts on Kevin's phone | Both received at 8:32 PM |
| Test alert to Emilyn's phone | Sent; waiting for her to confirm |

## Notes

- The Changedetection watch on the PALECO page is not needed for this.
- The monthly reminder stays on until one new month has worked.
