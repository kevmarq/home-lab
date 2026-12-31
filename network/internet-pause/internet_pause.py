"""Writes the list of paused devices for the router. Called by Home Assistant."""
import os, re, sys
path = sys.argv[1]
macs = sorted({m.lower() for m in sys.argv[2:] if re.fullmatch(r"([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}", m)})
os.makedirs(os.path.dirname(path), exist_ok=True)
with open(path + ".tmp", "w") as f:
    f.write("\n".join(["ha-pause v1", *macs, "end"]) + "\n")
os.replace(path + ".tmp", path)
