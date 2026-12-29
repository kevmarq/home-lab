# 2026-12-29 — More storage for Downtify

> ### 💬 In plain words
> The music downloader was almost full. It now has four times the space, so there is room for more songs. Nothing was deleted.

```mermaid
flowchart LR
    A["🎵 Before<br/>8 GB, 84% full"] --> B["🎵 Now<br/>32 GB, 21% full"]
```

- Container 101 `downtify` on the laptop server: disk grown from 8 GB to 32 GB while running.
- Songs are in `/opt/downtify_data/downloads` (4.0 GB on this date).

```sh
pct resize 101 rootfs 32G
pct exec 101 -- df -h /      # check
```

**How to undo:** a container disk can only grow. Going back to a smaller disk means restoring a backup into a new, smaller container. Unused space is not taken from the laptop until files fill it.
