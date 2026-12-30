# Laptop Server (Proxmox)

> ### 💬 In plain words
> We turned an Acer laptop into a **small server**: a computer that stays on all day and can run several "computers inside a computer" for the house.
>
> **The lid is closed on purpose.** It is still working. Please don't unplug it, hold its power button, or put anything on top of it.
>
> **New word?** Check the [glossary](../GLOSSARY.md).

```mermaid
flowchart LR
    R["📶 Main router<br/>192.168.88.1"] -- "cable" --> L["💻 Acer laptop<br/>lid closed, always on<br/>192.168.88.249"]
    L --> V["🏡 Home Assistant<br/>virtual machine 100<br/>192.168.88.245"]
    L --> T["🛏️ Transient booking site<br/>container 107<br/>192.168.88.240"]
    K["🧑‍💻 Kevin's computer"] -. "web page, port 8006" .-> L
```

## Key facts

| Item | Value |
|---|---|
| Laptop | Acer TravelMate P214-52 |
| Processor / memory | Intel Core i5-10210U (4 cores, 8 threads) / 16 GB |
| Storage | Kingston SNVS1000G, 1 TB NVMe SSD |
| BIOS | InsydeH2O V1.33 |
| Software | Proxmox VE 9.3.1, kernel 7.0.14-30-pve |
| Host name | `pve` (not the office server `pve-oda`) |
| Address | 192.168.88.249 on `vmbr0`, wired to router port lan1; set on the laptop itself |
| Web page | <https://192.168.88.249:8006> (login `root@pam`; password in the password manager) |
| DNS | `192.168.88.1`, then `1.1.1.1` |
| Time zone | Asia/Manila |
| Virtual machines | 100 `homeassistant`, 4 GB memory, 32 GB disk, 192.168.88.245 |

## Settings that matter

| Setting | Value | Why |
|---|---|---|
| BIOS → SATA Mode | **AHCI** | In "Optane without RAID" mode the installer said *no harddisks found* |
| `/etc/systemd/logind.conf.d/lid.conf` | lid switch = `ignore` | Closing the lid does not put it to sleep |
| sleep, suspend, hibernate, hybrid-sleep targets | masked | Nothing else can put it to sleep |

> ⚠️ Loading BIOS defaults may switch SATA Mode back and hide the SSD. The option is hidden: on the BIOS **Main** tab press **Ctrl + S** to show it.

## If something goes wrong

```mermaid
flowchart TD
    A["Web page does not open"] --> B{"Is the laptop<br/>plugged in, light on?"}
    B -- No --> C["Plug it in and<br/>turn it on"]
    B -- Yes --> D{"Network cable<br/>connected?"}
    D -- No --> E["Reconnect it"]
    D -- Yes --> F["Open the lid and read<br/>the screen, then tell Kevin"]
```

| Problem | Check |
|---|---|
| Installer or BIOS cannot use the SSD | SATA Mode is AHCI |
| Updates fail, names do not resolve | `cat /etc/resolv.conf` should list `192.168.88.1` |
| Updates fail with error 401 | Disable the enterprise repositories and add **No-Subscription** (pve → Updates → Repositories) |
| Page drops when the lid or laptop is moved | Network cable or socket. `journalctl -k \| grep "Link is"` shows each drop |
| Clock is wrong | `timedatectl`, then `chronyc -n sources` |
| Date returns to 2019 after a full power-off | Replace the CMOS battery |

## Care

- Keep air flowing around it. Some laptops vent near the keyboard or hinge.
- Look at the battery now and then. **If the case bulges, stop using it and tell Kevin.**
- Use the network cable. The default VM bridge does not work properly over Wi-Fi.

## Containers

Small separate systems for single jobs. All start by themselves with the laptop. Their addresses are fixed: 107 in its own settings, the others reserved on the router.

| No. | Name | What it does | Address (2026-12-29) | Memory limit |
|---|---|---|---|---|
| 101 | downtify | Music downloader (32 GB disk since 2026-12-29) | 192.168.88.231 | 1 GB |
| 103 | isponsorblocktv | Skips sponsor parts and mutes ads in YouTube on the Samsung TV | 192.168.88.232 | 1 GB |
| 104 | airconnect | Lets Apple devices play sound to Chromecast / UPnP speakers ([buffer settings](../changelog/2026-12-30-airconnect-dropouts.md)) | 192.168.88.233 | 512 MB |
| 106 | paleco-rate | [Reads the monthly PALECO price](paleco-rate/README.md) and updates Home Assistant | 192.168.88.234 | 256 MB |
| 107 | transient-web | [Booking website for K&E Transient Loft](https://github.com/kevmarq/transient-booking) (being set up, home network only) | 192.168.88.240 (fixed) | 2 GB |

**Installed 30 Dec 2026:** container 108 `desktop`, a light Linux computer you open from another screen. See [debian-desktop](debian-desktop/README.md).

Numbers 102 (homebridge) and 105 (changedetection) are no longer on the laptop (checked 2026-12-28).

History: [2026-12-28 setup](../changelog/2026-12-28-proxmox-laptop.md), [2026-12-28 booking site](../changelog/2026-12-28-transient-booking-site.md)
