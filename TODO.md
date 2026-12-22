# TODO

> ### 💬 In plain words
> Things still to buy or do, most important first. The two purchases that fix the CCTV gaps are a **proper CCTV hard drive** and a **UPS** (backup battery box for the camera equipment).

## Recommended purchases (in order)

- [ ] **Surveillance HDD** for the NVR — 3.5" CMR, WD Purple or Seagate SkyHawk, 2–4 TB (NVR1016H supports up to 10 TB). Fixes recording gaps on all channels.
- [ ] **UPS** for PoE switch + NVR + router (~600 VA). Fixes simultaneous wired-camera drops during brownouts.
- [ ] Later: wire the Tapo cameras or add an AP near them (cam5 is at −74 dBm).

## Network

- [ ] When `ap-rm1-2f` (.251) is back online: 2.4 GHz → **ch 11, 20 MHz**; 5 GHz → **149**; SSID/password same as others.
- [ ] **Upgrade OpenWrt to 25.12** (24.10 no longer gets security fixes). Daytime job: confirm Archer AX23 v1 support, save a settings backup, then upgrade.
- [ ] Check what is on **lan1** (100 Mbps link with RX drops) and its cable.
- [x] Increase router log size (`log_size=1024`) — done 2026-12-22.
- [ ] Reboot the router and check that the system log fills again (empty since the 2026-12-22 resize).
- [ ] Optional: firewall rule blocking the inverter logger from the internet.

## CCTV

- [ ] Re-check NVR Event Information after one week for new Video loss / Record Exception.
- [ ] Check cam13 (Ch5) cable / PoE port.

## Solar / HA

- [ ] After one full night of Home Assistant light schedules, turn off the matching Tuya and eWeLink app schedules.
- [ ] Keep a second copy of Home Assistant backups off the Pi (NAS or Google Drive).
- [ ] Turn on two-step login for the Home Assistant owner account.
- [ ] Stop false alerts when the inverter logger reconnects ("Grid restored", "Grid used while battery is healthy", "Battery low").
- [ ] Test the garage and hallway lights with the internet unplugged.
- [ ] **Fix Home Assistant restarts (out of memory)** — see [diagnosis](changelog/2026-12-21-home-assistant-restarts.md). Move to a machine with 4 GB+ memory; until then, store less history in the recorder.
- [ ] Read inverter firmware (CPU1/CPU2/LCD) and exact model (U200-H vs S200-H) from the LCD/label; ask SRNE only if there is a specific fault.
- [ ] Change the logger web UI password from the default.
- [ ] ATS/bypass alert for "Paleco Input" after the wiring check.
