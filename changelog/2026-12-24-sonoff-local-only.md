# 2026-12-24 — Sonoff devices switched to local-only

> ### 💬 In plain words
> Home Assistant now controls the Sonoff plugs and switches **only through our home network**, not through the internet. If one shows **"unavailable"** in Home Assistant, use the button on the device or the **eWeLink app** instead. Tell Kevin if it is the **water pump** or a **freezer**.

**Status: switched at 08:37. All 10 online devices were available afterwards.**

```mermaid
flowchart LR
    A["Home Assistant"] -->|home Wi-Fi only| B["Sonoff plugs and switches"]
    C["eWeLink app<br/>backup"] -->|internet| B
```

| Item | Value |
|---|---|
| Setting | Settings → Devices & services → Sonoff → Configure → Mode |
| Before / after | `auto` → `local` |

Devices: chest freezer, refrigerator, garage lights/CCTV plug, internet outlet, washing machine, water pump, laundry, house meter, living room outlet, front house switch (GF hallway).

## Water pump plug: Wi-Fi problem

- Plug `ESP_76AE18`, `08:F9:E0:76:AE:18`, `192.168.88.132`.
- On the **main router** it connects locally. On the **room 3 access point** it was reachable only through the cloud.
- Test on 24 Dec: 2.4 GHz on room 3 was turned off at 06:44. The washing machine moved to the main router; the pump plug and `cam6` did not. 2.4 GHz was turned back on at about 08:04.
- The plug was then taken from the pump and moved closer to the router: signal −34 dBm. At the pump it was about −70 dBm on 22 Dec.
- **Risk:** if it joins room 3 again after going back to the pump, Home Assistant loses control of the pump **and the "running too long" alert stops working**.

## Pi freezes

Home Assistant froze twice this morning (restarts at 06:22 and 08:13), most likely the known memory problem. Repeated Sonoff diagnostics downloads during troubleshooting may have contributed. Avoid them on this Pi.

## How to undo

Set Mode back to `auto`. The author of the add-on recommends `auto`, because local connections can drop.

## Offline alert added

**In plain words:** Kevin's phone gets a message if the **water pump, refrigerator or chest freezer plug** disappears from Home Assistant for 10 minutes.

| Item | Value |
|---|---|
| Automation | "Appliance: important plug offline" (created 24 Dec, 08:57) |
| Watches | `switch.sonoff_10021628b4`, `switch.sonoff_100147d854`, `switch.sonoff_1002162836` |
| Triggers when | `unavailable` for 10 minutes |

- It does not warn when a plug is switched **off**, only when it cannot be seen.
- It cannot warn while the Pi itself is down.
- Not tested with a real unplugged device yet.
