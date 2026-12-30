# CCTV / NVR

> ### 💬 In plain words
> This page explains **our CCTV**: the recorder, all 14 camera slots, how video is recorded, and **why some videos had missing parts** (gaps) and how we're fixing it.
>
> **Short version:** gaps came from (1) a hard drive that's too slow, (2) brownouts turning off the camera equipment, and (3) a crowded Wi-Fi channel. Number 3 is fixed; 1 and 2 need a new hard drive and a UPS.

## NVR

| Item | Value |
|---|---|
| Model | TP-Link **VIGI NVR1016H(UN) 1.20** — 16 channels |
| Firmware | 1.5.1 Build 260317 |
| IP / MAC | 192.168.88.6 / 60:83:E7:DB:DC:D0 |
| Web UI | `https://192.168.88.6` (self-signed cert; sign-in is per browser tab) |
| Disk | 1 × SATA, 1863 GB — **2.5" laptop HDD (to be replaced)** |
| Overwrite of disk | On (0 GB free is normal) |
| Recording | Continuous 24/7, main stream, audio on |
| Pre/Post-record | 5 s / 5 s |
| Remaining incoming bandwidth | ~56.8 Mbps (total camera load ≈ 19 Mbps) |

## Channels

| Ch | Camera | IP | Link | Codec / Res / Max bitrate |
|---|---|---|---|---|
| 1 | VIGI C340-W | .39 | PoE | H.265+ · 2304×1296 · 2048 kbps |
| 2 | VIGI C320I | .40 | PoE | H.265+ · 1080p · 2048 kbps |
| 3 | VIGI C220I | .41 | PoE | H.265+ · 1080p · 2048 kbps |
| 4 | EasyCam C320 (E8A4) | .42 | PoE | H.265+ · 1080p · 2048 kbps |
| 5 | EasyCam C320 (E562) | .43 | PoE | H.265+ · 1080p · 2048 kbps |
| 6 | EasyCam C320 (E9B4) | .44 | PoE | H.265+ · 1080p · 2048 kbps |
| 7 | Tapo C110 (cam5) | .35 | Wi-Fi | 2304×1296 · 1382 kbps |
| 8 | Tapo C110 (cam6) | .36 | Wi-Fi | 2304×1296 · 1382 kbps |
| 9 | Tapo C210 (cam8) | .38 | Wi-Fi | 2304×1296 · 1382 kbps |
| 10 | Tapo C100 (cam2) | .32 | — | not connected |
| 11 | Tapo C210 (cam7) | .37 | Wi-Fi | |
| 12 | Tapo C100 (cam3) | .33 | — | not connected |
| 13 | Tapo C100 (cam1) | .31 | Wi-Fi | connected on 2026-12-30 |
| 14 | Tapo C100 (cam4) | .34 | Wi-Fi | |

Wi-Fi camera signal (2026-12-06): cam7 −27 dBm, cam4 −30, cam8 −58, cam6 −58, **cam5 −74 (weak)**.

## Diagnosis of playback gaps (2026-12-06)

Three independent causes were found:

```mermaid
flowchart LR
    GAP["🎞️ Gap in playback"] --> Q1{"Many wired cameras<br/>lost at the same second?"}
    Q1 -- yes --> P["⚡ Power blip<br/>→ fix: UPS"]
    Q1 -- no --> Q2{"Record Exception<br/>in NVR events?"}
    Q2 -- yes --> D["💽 Laptop HDD too slow<br/>→ fix: surveillance HDD"]
    Q2 -- no --> Q3{"Wi-Fi (Tapo) camera?"}
    Q3 -- yes --> W["📶 Wi-Fi congestion / weak signal<br/>→ fixed: router ch 6"]
    Q3 -- no --> C["🔌 That camera's cable / PoE port"]
```

1. **Laptop HDD (all channels).** 2.5" 2 TB drives are almost always SMR and not rated for 24/7 multi-stream writes. "Record Exception" events on Ch1, 5, 6, 7, 8 = failed disk writes. → Replace with a 3.5" surveillance CMR drive (WD Purple / Seagate SkyHawk, 2–4 TB).
2. **Power blips (wired cameras).** Video loss on several PoE channels in the same second, matching router events:
   - 2026-11-25 21:40 — Ch1 + Ch2 lost; router rebooted at the same time (power outage).
   - 2026-11-29 05:57 — Ch3, Ch4, Ch6 lost; router ports lan1/3/4 all dropped link at once.
   → Put PoE switch + NVR + router on a UPS.
3. **Wi-Fi congestion (Tapo cameras).** All Tapos were on the router's crowded 2.4 GHz channel 1. → Fixed by moving the router to channel 6 (see changelog). No video loss on any channel since 07:53 on 2026-12-06.

Also: Ch5 (cam13) had a lone video loss on 2026-12-05 00:41 and a Record Exception on 2026-11-12 — check its cable/PoE port.

## Where to check

- **Information → Event Information** — last "Video loss", "Record Exception", disk and IP-conflict events per channel.
- **Information → Hard Drive Information** — disk status.
- **Settings → Camera → Stream** — per-channel codec/bitrate.
- **Settings → Storage → Recording Schedule** — continuous vs event.
