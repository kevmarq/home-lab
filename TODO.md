# TODO

> ### 💬 In plain words
> Things still to buy or do, most important first. The two purchases that fix the CCTV gaps are a **proper CCTV hard drive** and a **UPS** (backup battery box for the camera equipment).

## Recommended purchases (in order)

- [ ] **Surveillance HDD** for the NVR — 3.5" CMR, WD Purple or Seagate SkyHawk, 2–4 TB (NVR1016H supports up to 10 TB). Fixes recording gaps on all channels.
- [ ] **UPS** for PoE switch + NVR + router (~600 VA). Fixes simultaneous wired-camera drops during brownouts.
- [ ] Later: wire the Tapo cameras or add an AP near them (cam5 is at −74 dBm).

## Electrical panel

- [ ] **Electrician: inspect the two black-taped joints** (PALECO supply wires to the grid post; power must be cut on the PALECO side first), then the rest of the [checklist](electrical/README.md#electrician-checklist).
- [x] POWCT measures the **PALECO side** — [tested 2026-12-30](changelog/2026-12-30-paleco-input-test.md).
- [ ] Record what each breaker supplies (2nd floor rooms are L6, L7, R6; still to match each to its room).
- [ ] **2nd floor water heaters: check grounding and 30 mA shock protection.**
- [ ] **Load calculation before adding shower heaters, induction cookers and mini refs.** See [proposed circuits](electrical/README.md#proposed-circuits-not-approved-for-the-electrician-to-check).
- [ ] 2nd floor rooms: photo of each room box and heater label before buying smart devices. See [plan](electrical/README.md#planned-smart-metering-and-control-for-the-three-rooms).

## Network

- [ ] When `ap-rm1-2f` (.251) is back online: 2.4 GHz → **ch 11, 20 MHz**; 5 GHz → **149**; SSID/password same as others.
- [x] Upgrade OpenWrt — done 2026-12-29, now 25.12.7. See [changelog](changelog/2026-12-29-router-upgrade-fixed-addresses.md).
- [ ] Take a new router backup that includes the internet use program (LuCI → System → Backup).
- [ ] Optional: per-device internet use. Needs flow offloading turned off and more router memory.
- [ ] Listening test for AirConnect after the buffer change. If the Nest Mini keeps disappearing from AirPlay, check which access point it uses. See [changelog](changelog/2026-12-30-airconnect-dropouts.md).
- [ ] **Watch the inverter logger and aircon until 2 Jan.** The 30 Dec broadcast fix was removed on 31 Dec 12:08 because it made the smart plugs drop. If they drop out, go back to OpenWrt 24.10.4. See [changelog](changelog/2026-12-31-smart-plugs-dropping.md).
- [ ] **Watch the Sonoff S31 plugs until 2 Jan** (freezer, internet outlet, garage, refrigerator, pump). If one gets stuck again, go back to OpenWrt 24.10.4. See [changelog](changelog/2026-12-31-smart-plugs-dropping.md).
- [ ] **Internet pause:** test on a family phone, add schedules and "allow 30 minutes". Check that a really new device appears and sends a notification. See [plan](network/internet-pause/README.md).
- [ ] **Load past energy data and PALECO bills into Grafana** when Kevin sends the bills. See [notes](changelog/2026-12-31-energy-in-grafana.md).
- [ ] **Chest freezer never stops running:** check dial, lid, frost and temperature. See [changelog](changelog/2026-12-31-freezer-never-stops.md).
- [ ] Watch the Wi-Fi for a day after the upgrade (until 2026-12-30 evening).
- [ ] Copy the router backups from the laptop to a second safe place (they contain the Wi-Fi password: never this repo).
- [ ] Check that the smart devices moved to their new fixed addresses (`.70`–`.77`).
- [x] Home Assistant controls the garage lights at `.76` — 2026-12-29.
- [ ] Next time the Samsung TV is on: check it in Home Assistant, and that iSponsorBlockTV still skips.
- [x] The two unnamed Tuya devices (`.73`, `.74`) are the solar batteries, "SmartLi 2" and "SmartLi" — 2026-12-29.
- [ ] Optional: try adding the solar batteries to Home Assistant with Tuya Local, for readings only.
- [ ] **cam6 (.36, channel 8) is not connected** (since 14:42 on 2026-12-30, also silent on 12-29): check its power and Wi-Fi.
- [ ] Check what is on **lan1** (100 Mbps link with RX drops) and its cable.
- [x] Increase router log size (`log_size=1024`) — done 2026-12-22.
- [ ] Optional: firewall rule blocking the inverter logger from the internet.

## Laptop server

- [x] Lid-closed test — passed 2026-12-28 (21 minutes).
- [ ] After the next full power-off, check the BIOS date. If it says 2019, replace the CMOS battery.
- [ ] Set the update source to **No-Subscription** (unless a subscription is bought), then install updates.
- [ ] **Fix the laptop's network link** (drops when the lid moves): move it from router port lan1 to lan2, then try another cable. Retest by closing the lid.
- [x] **Address clash on .249:** solved 2026-12-30 by moving the laptop server to **.230**. The access point keeps .249. See [changelog](changelog/2026-12-30-duplicate-address-249.md).
- [x] Update the two router reservations to match — done 2026-12-30, 22:43.
- [ ] After the next restart of the laptop server, check that it comes back on .230.
- [ ] **Set up Proxmox backups:** none are scheduled.
- [x] Reserve .249 for `pve` on the router — done 2026-12-28.

## Home Assistant move

- [x] Old Raspberry Pi off, new Home Assistant on 192.168.88.245 — done 2026-12-28.
- [ ] Check the Home Assistant app on each phone.
- [x] Tailscale from outside, iPhone on Globe — direct, 15 of 15, 2026-12-29. See [remote access](network/remote-access.md).
- [ ] Retest the iPhone on **Smart** after checking its data balance.
- [ ] Test Emilyn's Tecno on **mobile data**.
- [ ] Find out why IPv6 is blocked on the router (`Block-LAN-IPv6`) and write it down.
- [ ] Turn on automatic backups to a place outside the laptop. **Needed before the booking site takes real guests.**
- [ ] After a week without problems, remove the old Pi from the .245 reservation and reuse it.

## PALECO price

- [ ] When December 2026 is posted, compare the alert with the picture. If correct, turn off "Energy: Update PALECO rate reminder".

## CCTV

- [x] Re-check NVR Event Information — [done 2026-12-30](changelog/2026-12-30-cctv-event-check.md): no new Record Exception, but wired cameras dropped together at 16:37.
- [ ] Check cam13 (Ch5) cable / PoE port.

## Solar / HA

- [x] Water pump plug is on the main router's Wi-Fi with its own fixed address, `.69` — 2026-12-29.
- [x] Alert when the water pump, refrigerator or chest freezer plug becomes unavailable — added 2026-12-24.
- [ ] After one full night of Home Assistant light schedules, turn off the matching Tuya and eWeLink app schedules.
- [ ] Keep a second copy of Home Assistant backups off the Pi (NAS or Google Drive).
- [ ] Turn on two-step login for the Home Assistant owner account.
- [ ] Stop false alerts when the inverter logger reconnects ("Grid restored", "Grid used while battery is healthy", "Battery low").
- [ ] Test the garage and hallway lights with the internet unplugged.
- [ ] **Fix Home Assistant restarts (out of memory)** — see [diagnosis](changelog/2026-12-21-home-assistant-restarts.md). Move to a machine with 4 GB+ memory; until then, store less history in the recorder.
- [ ] Read inverter firmware (CPU1/CPU2/LCD) and exact model (U200-H vs S200-H) from the LCD/label; ask SRNE only if there is a specific fault.
- [ ] Change the logger web UI password from the default.
- [ ] ATS/bypass alert for "Paleco Input" after the wiring check.
