# 2026-12-29 — Router upgraded, and fixed addresses for smart devices

> ### 💬 In plain words
> The main Wi-Fi router now has newer, safer software. Wi-Fi name and password are the same.
> Afterwards the water pump plug kept disconnecting, because the router gave it the same "house number" as somebody's phone. We gave the pump and all other smart devices their **own permanent numbers** so this cannot happen again.

```mermaid
flowchart LR
    A["Router restarts<br/>and forgets who has which number"] --> B["Pump plug gets .100"]
    P["A phone still uses .100"] --> C
    B --> C["Clash: the plug drops off<br/>every 20 seconds"]
    C --> D["Fix: permanent number .69,<br/>outside the phones' range"]
```

## Router upgrade

| | |
|---|---|
| Before / after | OpenWrt 24.10.4 → **25.12.7**, settings kept |
| Time offline | about 2½ minutes (17:11 to 17:13) |
| Checked | both Wi-Fi bands, internet, DNS filter, 35 fixed addresses, IPv6 block, NVR, Home Assistant, inverter |
| Not answering afterwards | cam6 (.36). The room 1 access point (.251) was already listed as offline |
| Backups | on the laptop server in `/root/router-upgrade/`, before and after. They contain the Wi-Fi password: never put them in this repo |

## Fixed addresses

- 18 new reservations (the pump plug and 17 others). The garage lights and Samsung TV moved out of the phone range (`.100`–`.200`).
- Smart devices use `.69`–`.86`, containers `.231`–`.234`. Full list: [IP plan](../network/ip-plan.md).
- Containers 101, 103, 104 and 106 were restarted and have their new addresses. **Downtify is now at `.231`.**
- The two unnamed Tuya devices are the **solar batteries**: `.73` is "SmartLi 2" and `.74` is "SmartLi". Matched by the last characters of their Tuya device IDs in Home Assistant.
- The garage light switch has `.76`, and Home Assistant (Tuya Local) uses that address. All four lights respond.
- Other smart devices change number when they next renew it, within about 6 hours.

At 17:57 the Samsung TV had also moved (`.77`). The house meter, second S40 plug, laundry switch, two Tuya devices and Nest Mini had not moved yet.

**Still to check:** the Samsung TV and iSponsorBlockTV, the next time the TV is on. See [TODO](../TODO.md).

Latest backup: `backup-25.12.7-final-20261229-175726.tar.gz`. The temporary key used for this work was removed from the router and the laptop.

## How to undo

- **Fixed addresses:** restore `backup-25.12.7-before-reservations.tar.gz` (**System → Backup / Flash Firmware → Restore**), then set the garage lights back to `192.168.88.101` in Home Assistant → Tuya Local.
- **Router software:** part 5 of the [upgrade guide](../network/openwrt-upgrade-guide.md).
