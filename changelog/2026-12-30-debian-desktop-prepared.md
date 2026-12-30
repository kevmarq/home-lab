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
Opening the desktop from the phone has not been confirmed yet.
