# Which smart devices talk to the internet?

Checked 31 Dec 2026, about 21:00. Read only, nothing was changed. Household equipment only, no phones or computers. For the TV and speaker only the data amounts were read, not the sites.

> ### 💬 In plain words
> Yes, almost every smart device keeps a line open to its maker, all day. That is how the phone apps work when we are away. The amounts are tiny. **During this check no camera sent anything close to video out of the house.** We can see who a device talks to and how much, but not what it says, because it is scrambled (encrypted).

```mermaid
flowchart LR
  P["🔌 Sonoff plugs, meter"] --> E["eWeLink cloud"]
  C["📷 Cameras, recorder"] --> T["TP-Link cloud"]
  B["🔋 Batteries, garage lights"] --> U["Tuya cloud"]
  A["❄️ Bedroom aircon"] --> M["Midea cloud"]
  I["🔲 Inverter stick"] --> S["Solarman cloud"]
```

## Sent out since counting started this afternoon

| Equipment | Sent | Server seen |
|---|---|---|
| Batteries `.73`, `.74` | 2.9 and 2.8 MB | Amazon servers, port 8883 (device messages) |
| Sonoff plugs `.64` to `.69`, `.71` | 0.8 to 1.0 MB each | Amazon servers. `coolkit.cc` (eWeLink) seen for `.69` |
| House meter `.70`, switch `.72`, light `.61` | 0.02 to 0.03 MB each | Amazon servers |
| Recorder `.6` | 0.64 MB | Amazon servers |
| Cameras `.31` to `.44` | 0 to 0.2 MB each, about 1 MB in all | `tplinkcloud.com`, `tplinknbu.com` seen for four; one also asked for `tplinkcloud.com.cn` |
| Bedroom aircon `.246` | 0.13 MB | Amazon servers |
| Inverter stick `.250` | 0.05 MB | Alibaba server, port 10443 (Solarman) |
| Garage light switch `.76` | 0.05 MB | none open at that moment |
| Nest Mini `.75`, Samsung TV `.77` | 1.6 and 0.13 MB | not looked at |

The maker of a cloud is taken from the brand unless a name is listed. Server owners are judged from their addresses.

## How to check again

1. **Who:** router page → *Status → Realtime Graphs → Connections*. Look for the device address going to an address outside `192.168.88.x`.
2. **Names:** Technitium → *Logs → Query Logs*, *Client IP Address* = the device. It holds only the last few hours, and a device asks once and then stays connected, so an empty list does not mean silence.
3. **How much:** a quiet camera here sends at most about 1 MB a day. **More than about 20 MB in a day, with nobody watching from outside and cloud recording off, is worth a closer look.** (The first version said "hundreds of MB". That is about one hour of full video and would miss short clips or sound.)

### Checked at 20:55

- TP-Link staff give about 300 MB for one hour of 1080p live view, about 5 MB a minute ([forum answer](https://community.tp-link.com/en/home/forum/topic/269488)).
- Each camera sent 0 to 0.4 KB in the minute measured, the recorder 1.9 KB. Total since 16:33: 201 KB at most for one camera, 662 KB for the recorder.
- `.32` and `.33` sent nothing at all since 16:33. The reason was not checked.

## Limits

- A few hours of one day. A camera sends video when someone watches it from outside or if cloud recording is on.
- Encrypted content cannot be read here.
- A device can use its own DNS server and then does not show in Technitium.
