# 2026-12-30 — Remote Linux desktop installed

> ### 💬 In plain words
> We added a light Linux computer inside the laptop server. You open its screen from a phone or Mac.

- Installer and instructions: [proxmox/debian-desktop](../proxmox/debian-desktop/README.md). It previews first and changes nothing without `--apply`.

## First run, 22:18: stopped, script fixed

The first real run made container 108 but could not start it. The script had
picked the template for ARM chips (`arm64`); the laptop needs `amd64`. The
script now accepts only `amd64`, and removes the failed ARM container before
trying again. Nothing had been installed in that container.

To get in, the laptop was given a temporary second address, `192.168.88.230`,
because the access point was still answering at `.249`. It is lost on restart.

## Second run, 22:24: finished

The script ran to the end (`DONE`) and the password for `kevin` was set.

## 22:33: working from the phone

The desktop opens in Windows App on an iPhone over Tailscale, and the Claude
app is signed in.

At the first login Claude warned "no system keyring", so sign-ins would not be
saved. The `login` keyring was created during that first login but was not
loaded. After `pct reboot 108` and a new login it loaded unlocked and the
warning was gone. No setting was changed.

## Permanent second address: prepared, not yet applied

`proxmox/second-address.sh` makes `192.168.88.230` come back after a restart.
It shows a preview, then asks before changing anything. It adds one small
startup service and does not edit `/etc/network/interfaces`.

Undo: `systemctl disable second-address; rm /etc/systemd/system/second-address.service; systemctl daemon-reload; ip addr del 192.168.88.230/24 dev vmbr0`
