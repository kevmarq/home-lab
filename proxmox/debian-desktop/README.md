# Linux desktop you can open remotely

> ### 💬 In plain words
> This is a **second computer that lives inside the laptop server**. You see and use its screen from your Mac or phone. It has a simple desktop and a web browser.

```mermaid
flowchart LR
    M["💻 Mac or phone<br/>Windows App"] -- "home network" --> D["🖥️ desktop<br/>192.168.88.235<br/>container 108"]
    D --- L["Laptop server (pve)"]
```

| Item | Value |
|---|---|
| System | Debian 13, Xfce desktop, Firefox |
| Size | 2 cores, up to 4 GB memory, 24 GB disk (container 108) |
| Remote access | xrdp, port 3389, home network only |
| Login | `kevin`, password chosen during setup (never in this repo) |

## Quick install (container, lighter)

Paste [quick-install.sh](quick-install.sh) into the `pve` shell. It makes **container 108** (4 GB memory, 24 GB disk) instead of a VM. Use this **or** the VM installer below, not both.
Remove: `pct stop 108; pct destroy 108 --purge`

It also installs the **Claude desktop app** (beta) and **Claude Code**. The app's Cowork part needs virtualization, so it is not expected to work in the container.

**After the first login,** if Claude warns about "no system keyring", run `pct reboot 108` on `pve`, then log in again.

To save memory: log out from the desktop menu, or run `pct stop 108` (and `pct start 108` to bring it back).

## Access from the desktop to the laptop server

Since 2026-12-30, `ssh pve` on the desktop opens the laptop server as `root` without a password, so Claude on the desktop can do server work. The key works only from 192.168.88.235.

> ⚠️ Anyone who can use this desktop can control the laptop server, including Home Assistant and the booking site. Keep its password private.

Remove the access (run on `pve`): `pct exec 108 -- rm /home/kevin/.ssh/pve`, then delete the `desktop-claude` line in `/root/.ssh/authorized_keys`.

## Portal: talk to this machine from the phone

```mermaid
flowchart LR
    P["📱 Claude app<br/>Code → homelab"] --> D["🖥️ desktop .235<br/>Claude Code"]
    D --> L["💻 laptop server .230"]
```

Set up with [portal-setup.sh](portal-setup.sh) on `pve`, then sign in and start it (prepared 2026-12-31, not confirmed running yet):

```sh
pct exec 108 -- runuser -l kevin -c 'claude auth login'
pct exec 108 -- runuser -l kevin -c 'cd ~/homelab && LANG=C.UTF-8 tmux -u new -A -s portal "while :; do claude remote-control --name homelab; sleep 10; done"'
```

Shortcut that also starts the smart device check: [portal-start.sh](portal-start.sh).

It does not start by itself after a restart: run the last line again.

## Install as a VM (not used)

The container above is what is installed. Do not run this as well.

```sh
scp proxmox/debian-desktop/install.sh root@192.168.88.230:/root/desktop-install.sh
ssh -t root@192.168.88.230 'bash /root/desktop-install.sh'          # preview
ssh -t root@192.168.88.230 'bash /root/desktop-install.sh --apply'  # build
```

## Connect

1. Install **Windows App** (Microsoft) on the Mac or phone.
2. Add a PC: `192.168.88.235`, user `kevin`. Accept the certificate warning.
3. When finished, log out from the Xfce menu.

**Never open port 3389 on the router.** Use Tailscale away from home.

## Remove the VM

```sh
qm stop 108; qm destroy 108 --purge
```
