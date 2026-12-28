# 2026-12-28 — Laptop server (Proxmox) set up

> ### 💬 In plain words
> An Acer laptop is now a small home server. At first the installer could not see its storage. That was one hidden setting. We then set it to **stay on with the lid closed** and fixed its internet names and its clock.

**Status: set up, but the web page stopped opening the same afternoon. Cause not known yet.** The laptop still answers on the network.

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
| Router address reservation | none | `pve` → 192.168.88.249 (C0:18:50:5E:F4:E6) |

## Findings

- **"No harddisks found":** the BIOS could see the SSD, but its Intel Optane mode hid it from Linux.
- **Wrong DNS** made name lookups hang, so the clock could not sync. It is also the likely cause of the failed "Update package database" task.
- After the fix, `download.proxmox.com` was found in 0.03 seconds.

## Open problem: web page refused

- From about 15:47, `https://192.168.88.249:8006` gives "connection refused". It opened normally before that.
- The laptop answers ping, and the router shows the right hardware address for .249, so it is not an address clash.
- Next: read the `pveproxy` and `pve-cluster` logs on the laptop.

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

On the router (done in its web page, same as these commands):

```sh
uci add dhcp host
uci set dhcp.@host[-1].name='pve'
uci add_list dhcp.@host[-1].mac='C0:18:50:5E:F4:E6'
uci set dhcp.@host[-1].ip='192.168.88.249'
uci changes dhcp          # preview
uci commit dhcp && service dnsmasq restart
```

## How to undo

```sh
rm /etc/systemd/logind.conf.d/lid.conf
systemctl unmask sleep.target suspend.target hibernate.target hybrid-sleep.target
systemctl restart systemd-logind
cp /etc/resolv.conf.bak /etc/resolv.conf   # returns to the DNS that did not work
```

To remove the address reservation: router page → Network → DHCP and DNS → Static Leases → `pve` → Delete → Save & Apply.

Do not change SATA Mode back: Proxmox would no longer find its disk.

See [Laptop Server](../proxmox/README.md).
