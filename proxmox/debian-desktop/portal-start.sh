(
set -e
[ "$(hostname)" = pve ] || { echo "STOP: this is not pve"; exit 1; }
pct exec 108 -- bash -c 'command -v tmux >/dev/null || { apt-get update -qq && apt-get install -y tmux; }'
pct exec 108 -- runuser -l kevin -c 'mkdir -p ~/homelab && cat > ~/homelab/CLAUDE.md' <<'EOF'
# Home lab portal
You run on Kevin's Linux desktop (container 108, 192.168.88.235).
- Laptop server: ssh pve (root, 192.168.88.230). VM 100 Home Assistant (.245:8123), containers 101, 103, 104, 106, 107 booking site, 108 this desktop.
- Router: OpenWrt 192.168.88.1. Access points .249 and .252. Smart devices belong on Wi-Fi emilyn-iot, phones on emilyn.
- Look first. Show a preview and wait for yes before any change. Never restart pve, the router or VM 100, never format drives, never stop container 108, never change the network without a separate yes.
- The ICT cameras in the Tapo app belong to the office. Do not change them.
- Explain in plain words and say how to undo each change.
EOF
pct exec 108 -- runuser -l kevin -c 'cat > ~/homelab/task.txt' <<'EOF'
Find out why my smart devices go offline. Look only, change nothing.
First get router access: make a new SSH key ~/.ssh/router here and give me ONE command to paste on the router that adds it to /etc/dropbear/authorized_keys. Wait until I say done.
History: on 30 Dec the router's 2.4 GHz Wi-Fi was losing broadcasts (ARP). multicast_to_unicast=1 in hostapd_bss_options was added at 13:36 and needs a retest on 31 Dec.
Check on the router: which devices are connected and to which Wi-Fi name, signal, how often each disconnects and why (logread), mt7915 errors, Wi-Fi restarts, cable drops, uptime. For each connected device, clear only its ARP entry and ping it, to see if broadcasts still reach it.
Devices .80 to .86 have been offline since before 29 Dec, and six Sonoffs are disabled on purpose.
Finish with the cause, the evidence, the devices affected, and a fix for me to approve.
EOF
pct exec 108 -- runuser -l kevin -c 'cd ~/homelab && LANG=C.UTF-8 tmux -u new -A -s portal "claude --remote-control homelab \"\$(cat task.txt)\"; exec bash"'
)
