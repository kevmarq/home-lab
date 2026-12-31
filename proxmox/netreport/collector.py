#!/usr/bin/env python3
"""Reads per-device data counters from the router, for Prometheus and Home Assistant,
and tells the router which devices are paused.
Amounts only: it never sees which websites or apps are used."""
import json, os, re, subprocess, threading, time, urllib.request
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

CONF = os.environ.get("NETREPORT_CONF", "/etc/netreport")
STATE = os.environ.get("NETREPORT_STATE", "/var/lib/netreport/state.json")
PORT = int(os.environ.get("NETREPORT_PORT", "9105"))
EVERY = 15
ALLOWED = {"127.0.0.1", "192.168.88.245"}
SSH = ["ssh", "-i", f"{CONF}/key", "-o", "IdentitiesOnly=yes", "-o", "BatchMode=yes",
       "-o", f"UserKnownHostsFile={CONF}/known_hosts", "-o", "ConnectTimeout=6", "root@192.168.88.1", "read"]
PAUSE = [a.replace(f"{CONF}/key", f"{CONF}/pause_key") for a in SSH]
CAN_PAUSE = re.compile(r"internet_device_\d\d")   # only the switches on the Internet Access page
wake = threading.Event()
lock = threading.Lock()
LINE = re.compile(r"((?:[0-9a-f]{2}:){5}[0-9a-f]{2}) counter packets \d+ bytes (\d+)")


def load(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


names = load(f"{CONF}/devices.json", {})          # mac -> {"id":..., "name":...}
state = load(STATE, {"dev": {}, "names": {}, "wan": {}})
state.setdefault("paused", [])
live = {"pause_ok": False, "ok": False, "updated": 0, "speed": {}, "wan": (0.0, 0.0)}


def parse(text):
    """First two lines: internet port totals. Then the two counter sets, 'set down' and 'set up'."""
    rows = text.splitlines()
    wan = (int(rows[0]), int(rows[1]))
    out, kind = {}, None
    for r in rows[2:]:
        m = re.search(r"set (up|down) \{", r)
        if m:
            kind = m.group(1)
        if kind:
            for mac, b in LINE.findall(r):
                out.setdefault(mac, {"up": 0, "down": 0})[kind] = int(b)
    if "set down {" not in text or "set up {" not in text:
        raise ValueError("counters missing on the router")
    return wan, out


def update(wan, seen, now, gap):
    day, month = now.strftime("%Y-%m-%d"), now.strftime("%Y-%m")
    speed = {}
    for mac in set(seen) | set(state["dev"]):
        d = state["dev"].setdefault(mac, {"raw": {"up": 0, "down": 0}, "total": {"up": 0, "down": 0},
                                          "day": day, "today": {"up": 0, "down": 0},
                                          "month": month, "monthly": {"up": 0, "down": 0}})
        if d["day"] != day:
            d["day"], d["today"] = day, {"up": 0, "down": 0}
        if d["month"] != month:
            d["month"], d["monthly"] = month, {"up": 0, "down": 0}
        s = {}
        for k in ("up", "down"):
            raw = seen.get(mac, {"up": 0, "down": 0})[k]
            add = raw - d["raw"][k] if raw >= d["raw"][k] else raw   # counter restarted with the router
            d["raw"][k] = raw
            for t in ("total", "today", "monthly"):
                d[t][k] += add
            s[k] = add * 8 / gap / 1e6 if gap else 0.0
        speed[mac] = s
    w = state["wan"]
    ws = (0.0, 0.0)
    if gap and w and wan[0] >= w["rx"] and wan[1] >= w["tx"]:
        ws = ((wan[0] - w["rx"]) * 8 / gap / 1e6, (wan[1] - w["tx"]) * 8 / gap / 1e6)
    state["wan"] = {"rx": wan[0], "tx": wan[1]}
    live.update(ok=True, updated=now.timestamp(), speed=speed, wan=ws)


def ident(mac):
    n = names.get(mac, {"id": "mac_" + mac.replace(":", ""), "name": "New device " + mac[-5:]})
    return n["id"], state["names"].get(n["id"], n["name"])


def to_ha():
    """Whole-house speed for the Internet page. Private address kept in /etc/netreport/webhook."""
    try:
        with open(f"{CONF}/webhook") as f:
            url = f.read().strip()
    except OSError:
        return
    if not url:
        return
    body = json.dumps({"rx": state["wan"]["rx"], "tx": state["wan"]["tx"],
                       "down": round(live["wan"][0], 2), "up": round(live["wan"][1], 2)}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=5).close()
    except OSError as e:
        print("Home Assistant did not answer:", type(e).__name__, flush=True)


def save():
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    with open(STATE + ".tmp", "w") as f:
        json.dump(state, f)
    os.replace(STATE + ".tmp", STATE)


def push_pause():
    """Sends the complete list every time, so a restarted router is put right again."""
    with lock:
        macs = sorted(m for m, v in names.items() if v["id"] in state["paused"] and CAN_PAUSE.fullmatch(v["id"]))
    ok = False
    try:
        r = subprocess.run(PAUSE, input="\n".join(["v1", *macs, "end"]) + "\n", capture_output=True, text=True, timeout=12)
        ok = r.returncode == 0 and r.stdout.strip() == f"paused {len(macs)}"
        if not ok:
            print("pause list not accepted:", (r.stdout + r.stderr).strip()[-200:], flush=True)
    except (OSError, subprocess.SubprocessError) as e:
        print("pause list not sent:", type(e).__name__, flush=True)
    with lock:
        live["pause_ok"] = ok
    return ok


def pause_loop():
    if not os.path.exists(f"{CONF}/pause_key"):
        return
    while True:
        wake.clear()
        ok = push_pause()
        wake.wait(60 if ok else 10)


def loop():
    last = None
    while True:
        t = time.monotonic()
        try:
            r = subprocess.run(SSH, capture_output=True, text=True, timeout=12)
            if r.returncode:
                raise RuntimeError(r.stderr.strip()[-200:] or "router did not answer")
            wan, seen = parse(r.stdout)
            with lock:
                update(wan, seen, datetime.now(), t - last if last else 0)
                save()
            last = t
            to_ha()
        except Exception as e:  # keep running: the router may be restarting
            print("reading failed:", e, flush=True)
            with lock:
                live["ok"] = False
        time.sleep(max(1, EVERY - (time.monotonic() - t)))


def q(s):
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")


def metrics():
    o = [f"netreport_up {int(live['ok'])}"]
    for mac, d in sorted(state["dev"].items()):
        i, n = ident(mac)
        o.append(f'netreport_info{{id="{i}",name="{q(n)}"}} 1')
        for k in ("down", "up"):
            o.append(f'netreport_{k}_bytes_total{{id="{i}"}} {d["total"][k]}')
        for k, t in (("today", "today"), ("month", "monthly")):
            o.append(f'netreport_{k}_bytes{{id="{i}"}} {d[t]["down"] + d[t]["up"]}')
    if state["wan"]:
        o += [f'netreport_wan_down_bytes_total {state["wan"]["rx"]}', f'netreport_wan_up_bytes_total {state["wan"]["tx"]}']
    return "\n".join(o) + "\n"


def summary():
    dev = []
    for mac, d in state["dev"].items():
        i, n = ident(mac)
        s = live["speed"].get(mac, {"up": 0, "down": 0}) if live["ok"] else {"up": 0, "down": 0}
        dev.append({"id": i, "name": n, "down": round(s["down"], 2), "up": round(s["up"], 2),
                    "today": round((d["today"]["down"] + d["today"]["up"]) / 1e9, 3),
                    "month": round((d["monthly"]["down"] + d["monthly"]["up"]) / 1e9, 3)})
    dev.sort(key=lambda x: (-(x["down"] + x["up"]), -x["today"]))
    return {"ok": live["ok"], "pause_ok": live["pause_ok"], "paused": sorted(state["paused"]), "active": sum(1 for x in dev if x["down"] + x["up"] >= 0.1), "devices": dev}


class H(BaseHTTPRequestHandler):
    def reply(self, code, body=b"", kind="text/plain"):
        self.send_response(code); self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        if self.client_address[0] not in ALLOWED:
            return self.reply(403)
        with lock:
            if self.path == "/metrics":
                return self.reply(200, metrics().encode(), "text/plain; version=0.0.4")
            if self.path == "/json":
                return self.reply(200, json.dumps(summary()).encode(), "application/json")
        self.reply(404)

    def do_POST(self):  # names and switches from Home Assistant
        if self.client_address[0] not in ALLOWED or self.path not in ("/names", "/switches"):
            return self.reply(403)
        try:
            n = int(self.headers.get("Content-Length", 0))
            new = json.loads(self.rfile.read(min(n, 20000)))
            ids = {v["id"] for v in names.values()}
            if self.path == "/switches":   # "on" = internet, "off" = paused, anything else = no change
                sw = {k: v for k, v in new.items() if k in ids and CAN_PAUSE.fullmatch(k) and v in ("on", "off")}
                with lock:
                    was = set(state["paused"])
                    now = (was - {k for k, v in sw.items() if v == "on"}) | {k for k, v in sw.items() if v == "off"}
                    state["paused"] = sorted(now)
                    if now != was:
                        save()
                        print("paused now:", ", ".join(sorted(now)) or "nobody", flush=True)
                        wake.set()
                return self.reply(204)
            clean = {k: str(v)[:60] for k, v in new.items() if k in ids and v}
        except (ValueError, AttributeError):
            return self.reply(400)
        with lock:
            state["names"].update(clean)
        self.reply(204)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    threading.Thread(target=loop, daemon=True).start()
    threading.Thread(target=pause_loop, daemon=True).start()
    ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
