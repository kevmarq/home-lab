# 2026-12-30 — AirConnect sound dropouts

> ### 💬 In plain words
> Music sent from an Apple device to the Nest Mini kept cutting out. Most likely, the sound sometimes reaches the laptop server late from the Apple device. We gave the speaker about two seconds of reserve at the start. We are still checking whether that is enough.

**Status: first change made, not confirmed yet. A better setting is suggested below.**

```mermaid
flowchart LR
    A["📱 Apple device"] --> B["AirConnect<br/>now keeps ~2 seconds of sound ready"] --> C["🔊 Nest Mini"]
```

## What we found

- **Main clue:** 42 log messages saying "Sending packets too slow", for example at 10:45:08 and 10:45:14. The sound from the Apple device was arriving late.
- The log also shows a buffer level near 0 most of the time. This is **not** a sign of trouble: it stayed near 0 after the change too, because AirConnect passes sound on at once.
- No lost sound packets. The Nest Mini answered 40 of 40 pings and the sending device 50 of 50.
- The UPnP half of AirConnect already had a buffer. The Google Cast half, used for the Nest Mini, did not.

## What changed

In container 104, `/etc/default/airconnect`: `AIRCAST_OPTS` from empty to `-l 1000:2000`, then `systemctl restart aircast`.

- `1000` = milliseconds of incoming sound to hold. `2000` = milliseconds of silence sent first, so the speaker starts with a reserve.
- **Side effect:** sound lags video. Fine for music, not for watching video.

## Live check after the change (10:53 to 10:56)

- Played for more than 2 minutes with no lost packets, no "too slow" messages and no stops. Too short to call it fixed.
- The log's `gap` value, the time allowed for late sound, went from about 1700 ms to about 970 ms. So the `1000` made AirConnect **less** patient than its default. The `2000` for the speaker is the helpful part.
- **Suggested:** `AIRCAST_OPTS="-l 2000:2000"`, which allows more time than before in both places.

## Second problem: the speaker can go missing

- The Nest Mini has its fixed address, `192.168.88.75`, and is reachable. But it did not answer the "who is there?" message sent to everyone (mDNS), while other devices did. It answered when asked directly.
- AirConnect listed no speakers for about 90 seconds after its restart, until the Nest Mini was asked directly.
- On 29 Dec it was missing from AirConnect from 20:16 until 04:59, when the Nest Mini restarted.
- **Cause not known yet.** Possible: the Nest Mini itself, or how its Wi-Fi access point passes such messages.
- **If the speaker disappears from the AirPlay list:** unplug the Nest Mini for 10 seconds and plug it back in.

## If it still drops

Try a lighter sound format: `AIRCAST_OPTS="-l 2000:2000 -c mp3:320"`, then restart `aircast`.

## How to undo

```sh
pct exec 104 -- cp -p /etc/default/airconnect.bak-20261230 /etc/default/airconnect
pct exec 104 -- systemctl restart aircast
```
