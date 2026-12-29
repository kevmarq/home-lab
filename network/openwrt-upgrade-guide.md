# Router upgrade guide — OpenWrt 24.10.4 to 25.12.6

> **Done on 2026-12-29:** the router went from 24.10.4 to **25.12.7** in about 2½ minutes, following this method from the laptop server. See the [changelog](../changelog/2026-12-29-router-upgrade-fixed-addresses.md). Keep this page for going back (part 5) and for the next upgrade. For a new version, get the new file and checksum from the official page.

Router: **TP-Link Archer AX23 v1** (`gateway`, 192.168.88.1). Print this or save it offline: there is no internet during the upgrade.

> ### 💬 In plain words
> The main router gets new software. **Wi-Fi, internet and the Wi-Fi cameras stop for several minutes**, longer if something goes wrong. Please **do not unplug or switch off the router** while this is happening, even if it looks stuck.

```mermaid
flowchart TD
    A["1. Get ready<br/>backup + files + cable"] --> B["2. Install new version"]
    B --> C{"Router page opens<br/>after 10 minutes?"}
    C -->|Yes| D["3. Check everything"]
    C -->|No| E["4. Reset or recover"]
    D --> F{"Wi-Fi stable<br/>for a day?"}
    F -->|Yes| G["Done"]
    F -->|No| H["5. Go back to 24.10.4"]
```

## 1. Get ready

- [ ] Inverter battery high; aircon and water pump off. **Waiting for the UPS is safer**: a power cut while writing is the biggest risk.
- [ ] Tell everyone at home.
- [ ] Computer connected to a router **LAN port by cable**.
- [ ] Phone with mobile data.
- [ ] Router backup: **System → Backup / Flash Firmware → Generate archive**. Save it on the computer. It contains the Wi-Fi password: never put it in this repo.
- [ ] Extra packages noted: **System → Software → Installed**. Packages that were added by hand are not included in the standard file.
- [ ] Download these files. All names start with `openwrt-<version>-ramips-mt7621-`.

| File | From | SHA-256 |
|---|---|---|
| 25.12.6 `...tplink_archer-ax23-v1-squashfs-sysupgrade.bin` | <https://downloads.openwrt.org/releases/25.12.6/targets/ramips/mt7621/> | `0be9eff215acd82274c5694a3ff2eab4045668bea3654fd7e439bd5aefd20ee9` |
| 24.10.4 `...tplink_archer-ax23-v1-squashfs-sysupgrade.bin` (to go back) | <https://downloads.openwrt.org/releases/24.10.4/targets/ramips/mt7621/> | `1606098c25c3359a856ac46da14db008e5b40d3c653600218958e32b786e3c81` |
| 24.10.4 `...tplink_archer-ax23-v1-squashfs-factory.bin` (for recovery) | same page | `d025dc19122642d0217c79131e5ba52aeadf87280727dec6de5c70c46a8f3939` |

- [ ] Check each file on Windows. The result must match the table exactly (capital letters do not matter):

```powershell
Get-FileHash .\<file name>.bin -Algorithm SHA256
```

- [ ] Compare the table with the official pages too, on the day.
- [ ] Also download the latest TP-Link firmware for **Archer AX23 V1**, as a last resort.

## 2. Install

1. Open `http://192.168.88.1` → **System → Backup / Flash Firmware → Flash image**.
2. Choose the **25.12.6 sysupgrade** file. **Never use the factory file here.**
3. Compare the checksum on screen with the table. Keep **Keep settings** ticked. Do **not** tick any "Force" option. If the router refuses the file, stop.
4. Press **Continue** and wait **at least 10 minutes**. Do not touch the power.
5. Open `http://192.168.88.1` again. Refresh with Ctrl+F5 if it looks wrong.

## 3. Check

- [ ] Status page shows 25.12.6.
- [ ] Internet works by cable and on Wi-Fi (2.4 and 5 GHz).
- [ ] **Network → DHCP and DNS → Static Leases** still lists every device.
- [ ] Home Assistant opens; lights, aircon and inverter respond.
- [ ] Cameras are back on the NVR.
- [ ] No two devices share an address. The router forgets its automatic addresses when it restarts, so only fixed ones are safe. See the [IP plan](ip-plan.md).
- [ ] Make a new router backup.
- [ ] Watch the Wi-Fi for a day. Other AX23 users saw Wi-Fi drops on 25.12.1.

## 4. If the router page does not open

**A. The router is on, but you can't get in: reset it**

1. With the router on, hold the recessed **Reset** button for more than 10 seconds.
2. Wait 5 minutes. It returns to the OpenWrt defaults: address **`http://192.168.1.1`**, user `root`, no password, **Wi-Fi off**.
3. By cable, open that address, set a password, then restore the backup from **System → Backup / Flash Firmware**.

**B. Only one light stays on: TP-Link recovery page**

1. Set the computer's cable connection to IP `192.168.0.10`, mask `255.255.255.0`.
2. Turn the router off. Hold **Reset** (or **WPS**), turn it on, and keep holding about 5 seconds until only one orange light is on.
3. Open `http://192.168.0.1` and upload the **24.10.4 factory** file. If it is refused, use the TP-Link firmware.
4. Wait until the lights are stable. Do not turn it off.
5. Set the computer back to automatic IP, then continue from A, step 2.

Steps 1–2 come from TP-Link's guide and an AX23 owner's post. Which file the page accepts has **not been tested** on this router.

## 5. Go back to 24.10.4

1. **System → Backup / Flash Firmware → Flash image** → 24.10.4 **sysupgrade** file.
2. **Untick Keep settings**, because the old version may not understand the new settings.
3. After it restarts, open `http://192.168.1.1` by cable and restore the backup made in step 1.

## Sources

- TP-Link recovery guide: <https://www.tp-link.com/us/support/faq/1482>
- AX23 recovery post: <https://forum.openwrt.org/t/tp-link-archer-ax23-v1-bricked/181349>
- AX23 Wi-Fi drops on 25.12.1: <https://forum.openwrt.org/t/openwrt-25-12-1-service-release/247899?page=5>
