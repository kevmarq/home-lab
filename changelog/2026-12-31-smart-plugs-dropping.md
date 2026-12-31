# 2026-12-31 — Smart plugs dropping off the Wi-Fi

> ### 💬 In plain words
> Three smart plugs (freezer, internet outlet, garage/CCTV) lost their Wi-Fi and did not come back by themselves. When they dropped, the house power use did not change, so what is plugged into them kept its power. Only the remote control and power readings are missing. This started after the plugs were moved to `emilyn-iot` on 30 Dec. **10:51: Kevin restarted the three plugs and one router setting was changed. All are back; now we watch.**

```mermaid
flowchart LR
    P["🔌 Sonoff S31 plug<br/>stops answering"] --> R["📶 Router removes it"]
    R --> X["❌ Plug does not rejoin"]
    P -. "still powers" .-> F["🧊 Freezer"]
```

## What was found (07:56 to about 08:10)

| Device | Pattern | Signal | Finding |
|---|---|---|---|
| Internet outlet (.64) | gone since 30 Dec 20:53:25 | was -31 | S31, stuck |
| Freezer (.68) | same second, 20:53:25; also dropped 20:17 | was -62 | S31, stuck |
| Garage / CCTV plug (.67) | gone since 31 Dec 02:35:56 | was -32 | S31, stuck |
| Refrigerator (.66) | off in Home Assistant 30 Dec 15:29 to 20:17 | -67 | S31, back |
| Water pump (.69) | dropped 00:07:00, back in 4 s | -72 | S31 |
| Washing machine (.71) | 36 drops on 31 Dec, but also 75 on 25 Dec | -75 | Old problem: weak signal |
| Inverter logger (.250) | rejoins about every 3 hours, within a second | -61 | OK |

- House load stayed at about 1,260 W at 20:53 and about 2,030 W at 02:36.
- All five are Sonoff S31, firmware 3.7.1. From 25 to 29 Dec they had almost no drops, apart from the router upgrade and one garage drop (28 Dec, 46 min).
- They were also steady for about 20 hours on the new router firmware. Trouble began after the move to `emilyn-iot` and *individual sending*, both on 30 Dec. **Which of the two is not proven.**
- Laundry and front house light (`emilyn`) had no Wi-Fi disconnects since 17:34 on 30 Dec, only short gaps in Home Assistant.
- Router log for the three: `disconnected due to excessive missing ACKs`, then `deauthenticated due to inactivity`. No failed password attempts afterwards.
- cam6 (.36) answers again, but very slowly (1.3 s).

## Done, 31 Dec

- [x] 10:48: the three stuck plugs were unplugged and plugged back in. All three came back switched on.
- [x] 10:50: `disassoc_low_ack=0` set on `emilyn-iot` only. The router no longer removes a device just for missing replies ([OpenWrt FAQ](https://openwrt.org/faq/disconnected_due_to_excessive_missing_acks)). All 9 devices rejoined within about 30 seconds; `emilyn` was not interrupted.
- [ ] Watch until 2 Jan. If an S31 gets stuck again, go back to OpenWrt 24.10.4.

```sh
# What was changed on the router (done through its web page)
uci set wireless.iot_radio0.disassoc_low_ack='0'
uci commit wireless && wifi reload
```

**Undo:**

```sh
uci delete wireless.iot_radio0.disassoc_low_ack
uci commit wireless && wifi reload
```

## 11:20 — cause found: the broadcast fix of 30 Dec

> ### 💬 In plain words
> On 30 Dec we told the router to hand every "message to everyone" to each device one by one. That fixed the inverter, but it overloads the 2.4 GHz Wi-Fi and the small plugs. **The setting above (`disassoc_low_ack`) did not cure it.**

| Smart devices dropping in Home Assistant (washing machine left out) | Drops |
|---|---|
| 20 hours **before** the fix (29 Dec 17:45 to 30 Dec 13:36) | **0** on all 8 |
| First hour **after** it (13:40 to 14:45) | 9, seven of them the laundry switch, which was never moved to `emilyn-iot` |
| 30 Dec 14:45 to 31 Dec 11:22 | **96** across the 8 devices |

- Each Wi-Fi device receives 17 to 24 copied packets per second, even when idle. In 28 minutes each S31 got about 40,500 packets and sent about 3,600. About 1 in 9 failed.
- The network has about 15 broadcast messages per second. More than half come from the Sonoffs announcing themselves, then the recorder (NVR).
- 11:19: the garage plug (.67) stayed on Wi-Fi and answered pings, but had stopped announcing itself, so Home Assistant showed it as unavailable. The freezer did the same for 62 seconds.
- So `emilyn-iot` itself is probably not the cause.

**Approved by Kevin and done at 12:08:** remove `multicast_to_unicast=1` from all three Wi-Fi sections. Risk: the inverter logger and aircon may drop out again, as on 30 Dec before 13:36. The lasting fix would then be OpenWrt 24.10.4 (no longer supported) or a newer 25.12 release.

### 11:55 — garage plug stuck again

- Garage / CCTV plug (.67): off in Home Assistant 11:19:02 for about 4 minutes, then again from 11:39:58 and still off. It has left the Wi-Fi and does not answer.
- It had been replugged at 10:48, so replugging alone lasts less than an hour. `disassoc_low_ack=0` did not prevent it.
- The other S31 plugs and the Tuya garage light switch (.76) are online.

## 12:08 — broadcast fix removed

```sh
# What was changed on the router (done through its web page)
uci delete wireless.default_radio0.hostapd_bss_options
uci delete wireless.default_radio1.hostapd_bss_options
uci delete wireless.iot_radio0.hostapd_bss_options
uci commit wireless && wifi reload
```

| | With the fix | Without it (12:18) |
|---|---|---|
| Packets sent to each smart plug | about 24 per second | under 3 per second |

- All 9 `emilyn-iot` devices rejoined, **including the stuck garage plug, without a replug**. The front house light (.61) rejoined about 5 minutes later.
- The inverter logger and aircon answered at 12:18.
- `disassoc_low_ack=0` is still set on `emilyn-iot`.

**Undo:** `uci add_list wireless.<section>.hostapd_bss_options='multicast_to_unicast=1'` for the same three sections, then commit and reload.

**Watch:** the inverter logger (.250) and aircon (.246), which had trouble before the fix on 30 Dec. If they drop out again, go back to OpenWrt 24.10.4.
