# 2026-12-31 — Internet use per device

> ### 💬 In plain words
> Home Assistant now shows how much internet each device uses, live. There is also a report page with graphs. It does not show websites or apps.

- New container 109 `netreport` (192.168.88.236): collector, Prometheus and Grafana. See [netreport](../proxmox/netreport/README.md) for the diagram, use and undo.
- Counting started 16:33. Rules on the router only count; Wi-Fi was not restarted.
- The 29 Dec bandwidth sender was **removed from the router**. The container sends the same readings now.
- Home Assistant restarted once (about 16:41). Backup: `configuration.yaml.bak-20261231`.
- A temporary full-access router key was used for the setup and removed. The remaining key can only read the counters.
- Websites and apps per person are left out on purpose, for privacy.
