# 2026-12-30 — CCTV check after the 6 December fixes

> ### 💬 In plain words
> The recorder and its hard drive are working, and there are **no new recording errors**. But the cameras lost their connection for a moment today, **one camera (channel 8) is not connected**, and the equipment still has no backup battery. Nothing was changed.

## Status at 17:38

| Channels | Status |
|---|---|
| 1–6 (wired) | ✅ Connected |
| 7, 9, 11, 13, 14 (Wi-Fi) | ✅ Connected |
| **8** (cam6, .36) | ❌ **Not connected**, last video loss today 14:42 |
| 10, 12 | Not connected, as before |

- Channel 13 (cam1, .31) is connected now. It was not on 2026-12-06.
- Hard drive: **Normal**, no drive errors.
- **Record Exception:** none since 14 Nov. Latest per channel: ch1 1 Nov, ch5 12 Nov, ch6 14 Nov, ch7 and ch8 26 Aug.

## Video loss today

The recorder shows only the **latest** loss per channel, not how often it happened or how long it lasted.

| Time | What dropped | Likely reason |
|---|---|---|
| 14:42 | ch 8 | Still not connected |
| 15:47 | ch 14 | Not known |
| 16:33:25 | Recorder offline from the network | Router restart or power loss: the laptop's cable link dropped in the same minute, and most router address leases date from just after it |
| 16:37:14–19 | ch 2, 3, 4, 5, 6 (wired) | Camera switch or its power ❓ Same few seconds, so not the cameras themselves |
| 17:26:51 | ch 13 | Not known |
| 17:34:02–04 | ch 7, 9, 11 (Wi-Fi) | Probably our own Wi-Fi scan from the router at that time |

- Channel 1 last lost video on 21 Dec.
- The **IP conflict** event at 17:36:29 is most likely a **false alarm** from our address scan, which started at that same second. The scan found only one device on .6.
- The recorder's system log did not load, so the causes above are not confirmed.

## Camera 6 restart attempt (17:42)

- The "garage lights / CCTV / bodega / hallway" plug was switched off for **7 seconds** (17:42:09 to 17:42:16).
- cam6 (.36) **did not come back** in more than 3 minutes. The other five Wi-Fi cameras answered.
- The plug used about 18 W before cam6 dropped at 14:42, just after, and again after the restart. So either cam6 is **not on this plug**, or it has power but cannot join the Wi-Fi.
- That plug was also unreachable from 16:31 to 16:36, matching the network drop at 16:33.

## Next

- Look at the light on cam6 (channel 8) itself, and find which outlet powers it.
- Find out what happened at 16:33 and 16:37 (was anything unplugged?).
- A **UPS** for the router, camera switch and recorder is still the main fix for these drops.
