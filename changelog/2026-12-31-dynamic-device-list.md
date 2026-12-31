# 2026-12-31 — Device list updates itself, and a name page

> ### 💬 In plain words
> New phones now appear on the *Internet Access* page by themselves. Devices that have been away for a week are hidden. To tell us whose phone it is, open **http://192.168.88.236** on that phone (home Wi-Fi) and type a name.

- 17:30: router read-only key may now also read the address list (`/tmp/dhcp.leases`). Changed on the router page; no setup key was used.
- 17:35: Home Assistant restarted. Its settings are now in one file, `/config/netreport.yaml` ([copy](../proxmox/netreport/homeassistant.yaml)). Backup: `configuration.yaml.bak-20261231c`.
- 21 spare switches and the automation *Internet report: new device joined* added.
- Tested: 19 shown, 21 hidden; pause and resume; rename and undo; name page opens on the Mac. **Not seen yet:** a really new device joining, and its phone notification.
- 18:10: QR code added to the bottom of the *Internet Access* page, under "Whose device is this?".
- Details, diagram and rules: [internet-pause](../network/internet-pause/README.md).

**Undo:** in Home Assistant put back `configuration.yaml.bak-20261231c` and restart. In container 109, copy `/root/netreport/netreport-before-dynamic` to `/usr/local/bin/netreport` and `/root/netreport/state-before-dynamic.json` to `/var/lib/netreport/state.json`, then `systemctl restart netreport`.
