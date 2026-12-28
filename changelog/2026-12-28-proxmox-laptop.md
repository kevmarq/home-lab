# 2026-12-28 — Laptop server (Proxmox) set up

> ### 💬 In plain words
> An Acer laptop is now a small home server. At first the installer could not see its storage. That was one hidden setting. We then set it to **stay on with the lid closed** and fixed its internet names and its clock.

**Status: working, and it stays on with the lid closed. Two things left: the network cable drops when the lid moves, and one Windows PC cannot open the web page.**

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

## Lid test: passed

| Time | What happened |
|---|---|
| 15:46:50 | Lid closed. Network cable link dropped in the same second |
| 15:47:04 | Link back, but at 100 Mbps instead of 1 Gbps |
| 16:07:37 | Lid opened after about 21 minutes. No sleep recorded |
| 16:08:59 | Restarted by hand. Home Assistant (VM 100) started by itself |
| 16:13:19 | Link dropped again as the lid was opened |
| 16:24:32 | Link back at 1 Gbps |
| 16:44:00 | Second test: link dropped while the lid was being closed, 2 seconds before "Lid closed" |
| 16:44:06 | Link back at 1 Gbps with the lid closed. Router ping: 0% loss |

## Open problems

- **Cable or socket is loose.** The link drops when the lid moves, and it came back slower twice. The laptop is on router port **lan1**, which already had a slow link and dropped packets on 2026-12-06. Try port lan2, then another cable.
- **Windows mini PC (.247) gets "connection refused"** on the web page and SSH, while the Mac opens both. Proxmox was running normally, its firewall is off, and the PC got "refused" even while the laptop's cable link was down. So the refusal comes from the PC or something between, not from Proxmox.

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
