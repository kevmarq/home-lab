# 2026-12-30 — AirConnect sound dropouts

> ### 💬 In plain words
> Music sent from an Apple device to the Nest Mini kept cutting out. The program that passes the sound along kept almost none in reserve, so any small Wi-Fi delay made a gap. It now keeps a couple of seconds ready. Sound therefore starts a little later than before.

**Status: changed, waiting for a listening test.**

```mermaid
flowchart LR
    A["📱 Apple device"] --> B["AirConnect<br/>now keeps ~2 seconds of sound ready"] --> C["🔊 Nest Mini"]
```

## What we found

- The buffer was almost empty in 135 of 185 readings.
- At 10:45 the sound arrived too slowly, and playback stopped 23 seconds later.
- No lost sound packets. The Nest Mini answered 40 of 40 pings and the sending device 50 of 50.
- The UPnP half of AirConnect already had a buffer. The Google Cast half, used for the Nest Mini, did not.

## What changed

In container 104, `/etc/default/airconnect`: `AIRCAST_OPTS` from empty to `-l 1000:2000`, then `systemctl restart aircast`.

- `1000` = milliseconds of incoming sound to hold. `2000` = milliseconds of silence sent first, so the speaker starts with a reserve.
- **Side effect:** sound lags video. Fine for music, not for watching video.

## Second problem: the speaker can go missing

- The Nest Mini has its fixed address, `192.168.88.75`, and is reachable. But it did not answer the "who is there?" message sent to everyone (mDNS), while other devices did. It answered when asked directly.
- AirConnect listed no speakers for about 90 seconds after its restart, until the Nest Mini was asked directly.
- On 29 Dec it was missing from AirConnect from 20:16 until 04:59, when the Nest Mini restarted.
- **Cause not known yet.** Possible: the Nest Mini itself, or how its Wi-Fi access point passes such messages.
- **If the speaker disappears from the AirPlay list:** unplug the Nest Mini for 10 seconds and plug it back in.

## If it still drops

Try a lighter sound format: `AIRCAST_OPTS="-l 1000:2000 -c mp3:320"`, then restart `aircast`.

## How to undo

```sh
pct exec 104 -- cp -p /etc/default/airconnect.bak-20261230 /etc/default/airconnect
pct exec 104 -- systemctl restart aircast
```
