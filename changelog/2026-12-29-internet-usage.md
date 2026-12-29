# 2026-12-29 — Internet use shown in Home Assistant

> ### 💬 In plain words
> Home Assistant has a new **Internet** page. It shows how busy our internet is and how much data we use each day and month.

**Status: running since 18:36.**

- The router sends its internet counters to Home Assistant once a minute.
- Later the same evening this was changed to **every 15 seconds**, so the page feels more live.
- New sensors: download speed, upload speed, total, today, this month.
- New page on Overview: Internet.
- Home Assistant was restarted once. The water pump plug, garage lights and inverter were working afterwards.
- The router was backed up before the change, on the laptop server: `/root/router-upgrade/backup-before-bandwidth-*.tar.gz`. The temporary key used for this work was removed.

Details, limits and how to turn it off: [network/bandwidth](../network/bandwidth/README.md).
