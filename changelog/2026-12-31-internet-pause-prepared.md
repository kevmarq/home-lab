# 2026-12-31 — Internet pause dashboard prepared

> ### 💬 In plain words
> We are preparing a page to switch the internet off for chosen phones, tablets, the TV and computers. **Working since 16:58: the switches now really pause a device.**

- Router script and list writer written and tested on a pretend network. See [internet-pause](../network/internet-pause/README.md) for the diagram, rules and what is left.
- Considered RADIUS: it decides who may join, not when to pause, and most smart devices cannot use it.
- 16:18: "Internet Access" page and 19 switches added to Home Assistant, all on.
- 16:58: blocking installed on the router and connected to the switches. Rule file `/etc/netpause.nft`, run by the netreport container with a key that can only change the pause list. Tested with a running download; see [internet-pause](../network/internet-pause/README.md). A temporary setup key was used and removed. Wi-Fi and Home Assistant were not restarted.
- The first draft (a script on the router and a file from Home Assistant) was replaced by this and deleted.
