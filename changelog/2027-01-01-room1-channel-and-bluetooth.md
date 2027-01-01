# 1 Jan 2027: Room 1 Wi-Fi channel, and music cutting out on Bluetooth

> ### 💬 In plain words
> Music from the Mac to a Bluetooth speaker kept cutting out. The Mac was on `emilyn-iot`, the Wi-Fi for smart plugs, which shares its airwaves with Bluetooth. It is now on `emilyn`, on the faster 5 GHz band. While checking, we found two upstairs Wi-Fi boxes using the same lane, and separated them.

```mermaid
flowchart LR
  subgraph B["Before"]
    a["Room 1: lane 1"]
    b["Room 3: lane 1"]
    c["Main router: lane 6"]
  end
  subgraph N["Now"]
    d["Room 3: lane 1"]
    e["Main router: lane 6"]
    f["Room 1: lane 11"]
  end
  B --> N
```

## Bluetooth dropouts (not confirmed fixed yet)

- Path: Downtify → Wi-Fi → Mac → Bluetooth speaker. AirConnect is not used.
- Downtify was idle and sent almost nothing while playing. No lost packets to the Mac, but 17 of 100 replies took over 50 ms.
- Kevin moved the Mac from `emilyn-iot` (2.4 GHz) to `emilyn`. The router shows it on 5 GHz, -40 to -45 dBm.
- [ ] Listening test on 5 GHz.

## Room 1 access point (192.168.88.249, PLDT HG6245D)

Network → Wlan Settings → Basic, changed with Kevin's yes:

| Setting | Before | Now |
|---|---|---|
| Frequency (Channel) | AutoSelect (it had chosen 1, same as Room 3) | channel 11 |
| Frequency Bandwidth | 20/40MHz | 20MHz |

Scan from the main router afterwards: Room 3 on 1, main router on 6, Room 1 on 11.

**Undo:** set both back to the *Before* values and press Apply.
