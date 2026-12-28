# 2026-12-28 — Laptop server (Proxmox) set up

> ### 💬 In plain words
> An Acer laptop is now a small home server. At first the installer could not see its storage. That was one hidden setting. We then set it to **stay on with the lid closed** and fixed its internet names and its clock.

**Status: working. Lid-closed test and BIOS clock check still to do.**

```mermaid
flowchart LR
    A["❌ No hard disk found"] --> B["✅ Storage mode<br/>set to AHCI"]
    B --> C["✅ Proxmox installed"]
    C --> D["✅ Stays on with<br/>lid closed"]
    D --> E["✅ DNS fixed"]
    E --> F["✅ Clock fixed"]
```

## Changes made

| Setting | Before | After |
|---|---|---|
| BIOS SATA Mode | Optane without RAID | AHCI |
| Lid switch (3 settings) | system default | `ignore` |
| Sleep, suspend, hibernate, hybrid-sleep | available | masked |
| DNS | `192.168.100.1` (not on our network) | `192.168.88.1`, `1.1.1.1` |
| System clock | April 14, 2026 | December 28, 2026, from internet time servers |
| BIOS clock | January 1, 2019 | correct |

## Findings

- **"No harddisks found":** the BIOS could see the SSD, but its Intel Optane mode hid it from Linux.
- **Wrong DNS** made name lookups hang, so the clock could not sync. It is also the likely cause of the failed "Update package database" task.
- After the fix, `download.proxmox.com` was found in 0.03 seconds.

## Commands used

```sh
# Stay on with the lid closed
mkdir -p /etc/systemd/logind.conf.d
printf '[Login]\nHandleLidSwitch=ignore\nHandleLidSwitchExternalPower=ignore\nHandleLidSwitchDocked=ignore\n' > /etc/systemd/logind.conf.d/lid.conf
systemctl restart systemd-logind
systemctl mask sleep.target suspend.target hibernate.target hybrid-sleep.target

# DNS
cp /etc/resolv.conf /etc/resolv.conf.bak
printf 'search example.lan\nnameserver 192.168.88.1\nnameserver 1.1.1.1\n' > /etc/resolv.conf

# Clock
systemctl restart chrony && sleep 10 && chronyc makestep
```

## How to undo

```sh
rm /etc/systemd/logind.conf.d/lid.conf
systemctl unmask sleep.target suspend.target hibernate.target hybrid-sleep.target
systemctl restart systemd-logind
cp /etc/resolv.conf.bak /etc/resolv.conf   # returns to the DNS that did not work
```

Do not change SATA Mode back: Proxmox would no longer find its disk.

See [Laptop Server](../proxmox/README.md).
