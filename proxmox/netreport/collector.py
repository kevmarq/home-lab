#!/usr/bin/env python3
"""Reads per-device data counters from the router, for Prometheus and Home Assistant,
and tells the router which devices are paused.
Amounts only: it never sees which websites or apps are used."""
import html, json, os, re, subprocess, threading, time, urllib.parse, urllib.request
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

CONF = os.environ.get("NETREPORT_CONF", "/etc/netreport")
STATE = os.environ.get("NETREPORT_STATE", "/var/lib/netreport/state.json")
PORT = int(os.environ.get("NETREPORT_PORT", "9105"))
PAGE_PORT = int(os.environ.get("NETREPORT_PAGE_PORT", "80"))
ARP = os.environ.get("NETREPORT_ARP", "/proc/net/arp")
LEASE = 6 * 3600        # how long the router hands out an address
SLOTS = 40              # switches prepared in Home Assistant
ONLINE, HIDE, REUSE = 600, 7 * 86400, 60 * 86400
EVERY = 15
ALLOWED = {"127.0.0.1", "192.168.88.245"}
SSH = ["ssh", "-i", f"{CONF}/key", "-o", "IdentitiesOnly=yes", "-o", "BatchMode=yes",
       "-o", f"UserKnownHostsFile={CONF}/known_hosts", "-o", "ConnectTimeout=6", "root@192.168.88.1", "read"]
PAUSE = [a.replace(f"{CONF}/key", f"{CONF}/pause_key") for a in SSH]
CAN_PAUSE = re.compile(r"internet_device_\d\d")   # only the switches on the Internet Access page
wake = threading.Event()
# Energy readings that Home Assistant hands over with each check. metric -> label name
ENERGY = {"home_power_watts": "source", "home_energy_kwh_total": "source", "home_battery_percent": "",
          "home_rate_php": "", "home_device_watts": "device", "home_device_kwh_total": "device"}
energy = {"at": 0, "rows": []}
lock = threading.Lock()
LINE = re.compile(r"((?:[0-9a-f]{2}:){5}[0-9a-f]{2}) counter packets \d+ bytes (\d+)")


def load(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


names = load(f"{CONF}/devices.json", {})          # mac -> {"id":..., "name":...}
state = load(STATE, {"dev": {}, "wan": {}})
state.setdefault("paused", [])
if "slots" not in state:    # first start with the dynamic list: take over the 19 fixed switches
    state["slots"], old = {}, state.pop("names", {})
    for _m, _v in names.items():
        if CAN_PAUSE.fullmatch(_v["id"]):
            given = old.get(_v["id"], _v["name"])
            state["slots"][_m] = {"id": _v["id"], "gen": 1, "seen": 0, "label": _v["name"], "host": "", "ha": "",
                                  "claimed": given if given != _v["name"] else ""}
state.setdefault("newest", None)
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
    head, mark, tail = text.partition("\nLEASES\n")
    leases = {}
    for r in tail.splitlines():
        p = r.split()
        if len(p) >= 4 and re.fullmatch(r"([0-9a-f]{2}:){5}[0-9a-f]{2}", p[1]):
            leases[p[1]] = (int(p[0]) - LEASE, p[2], "" if p[3] == "*" else p[3])
    if "set down {" not in text or "set up {" not in text:
        raise ValueError("counters missing on the router")
    return wan, out, leases


def clean(t, n=40):
    """Names come from phones and people: keep letters, numbers and harmless signs only."""
    return " ".join("".join(c if c.isalnum() or c in " .'’&()-+" else " " for c in str(t)).split())[:n].strip()


def in_pool(ip):
    m = re.fullmatch(r"192\.168\.88\.(\d+)", ip)
    return bool(m) and 100 <= int(m.group(1)) <= 200


def add_slot(mac, now):
    """Gives a new device a free switch. Devices with a reserved address never get one."""
    if mac in state["slots"]:
        return state["slots"][mac]
    if mac in names:
        return None
    used = {v["id"]: m for m, v in state["slots"].items()}
    free = next((i for i in (f"internet_device_{n:02d}" for n in range(1, SLOTS + 1)) if i not in used), None)
    gen = 1
    if not free:    # all in use: take over the one away longest, if over 60 days and not paused
        old = sorted((v["seen"], m) for m, v in state["slots"].items()
                     if now - v["seen"] > REUSE and v["id"] not in state["paused"])
        if not old:
            print("no free switch for a new device", flush=True)
            return None
        gone = state["slots"].pop(old[0][1])
        state["dev"].pop(old[0][1], None)
        free, gen = gone["id"], gone["gen"] + 1
    state["slots"][mac] = {"id": free, "gen": gen, "seen": now, "label": "", "host": "", "ha": "", "claimed": ""}
    return state["slots"][mac]


def see(leases, now):
    for mac, (t, ip, host) in leases.items():
        if not in_pool(ip) and mac not in state["slots"]:
            continue
        fresh = mac not in state["slots"]
        v = add_slot(mac, now)
        if v is None:
            continue
        v["seen"] = max(v["seen"], min(t, now))
        if host:
            v["host"] = clean(host.replace("-", " "))
        if fresh:
            state["newest"] = {"id": v["id"], "name": auto_name(mac, v), "at": int(now)}
            print("new device:", v["id"], flush=True)


def auto_name(mac, v):
    if v["claimed"]:
        return v["claimed"]
    if v["label"] and not v["label"].startswith("Unknown"):
        return v["label"]
    if v["host"]:
        same = sum(1 for x in state["slots"].values() if v["host"].lower() in (x["host"].lower(), x["label"].lower()))
        return v["host"] + (" " + mac[-5:].replace(":", "") if same > 1 else "")
    return v["label"] or "New device " + mac[-5:].replace(":", "")


def slots(now):
    o = {}
    for mac, v in state["slots"].items():
        t = datetime.fromtimestamp(v["seen"])
        away = now - v["seen"]
        if away < ONLINE:
            st = "Online"
        elif not v["seen"]:
            st = "Not seen yet"
        elif t.date() == datetime.fromtimestamp(now).date():
            st = "Seen " + t.strftime("%I:%M %p").lstrip("0")
        else:
            st = f"Seen {t.day} {t.strftime('%b')}"
        o[v["id"]] = {"name": auto_name(mac, v), "status": st,
                      "visible": away < HIDE or v["id"] in state["paused"]}
    return o


def update(wan, seen, leases, now, gap):
    see(leases, now.timestamp())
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
            if add and gap and k == "up" and mac in state["slots"]:
                state["slots"][mac]["seen"] = now.timestamp()
            s[k] = add * 8 / gap / 1e6 if gap else 0.0
        speed[mac] = s
    w = state["wan"]
    ws = (0.0, 0.0)
    if gap and w and wan[0] >= w["rx"] and wan[1] >= w["tx"]:
        ws = ((wan[0] - w["rx"]) * 8 / gap / 1e6, (wan[1] - w["tx"]) * 8 / gap / 1e6)
    state["wan"] = {"rx": wan[0], "tx": wan[1]}
    live.update(ok=True, updated=now.timestamp(), speed=speed, wan=ws)


def ident(mac):
    v = state["slots"].get(mac)
    if v:
        return v["id"] + (f"_{v['gen']}" if v["gen"] > 1 else ""), v["ha"] or auto_name(mac, v)
    n = names.get(mac, {"id": "mac_" + mac.replace(":", ""), "name": "New device " + mac[-5:]})
    return n["id"], n["name"]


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


def fixed():
    return {m for m, v in names.items() if not CAN_PAUSE.fullmatch(v["id"])}


def push_pause():
    """Sends the complete list every time, so a restarted router is put right again."""
    with lock:
        macs = sorted(m for m, v in state["slots"].items() if v["id"] in state["paused"] and m not in fixed())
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
            wan, seen, leases = parse(r.stdout)
            with lock:
                update(wan, seen, leases, datetime.now(), t - last if last else 0)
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
    return "\n".join(o + energy_metrics() + bill_metrics()) + "\n"


def bill_metrics():
    """PALECO bills, from /etc/netreport/bills.json. Add a line there for each new bill."""
    o = []
    for b in load(f"{CONF}/bills.json", []):
        m = f'{{month="{q(str(b["month"]))}"}}'
        o += [f'paleco_bill_php{m} {b["php"]}', f'paleco_bill_kwh{m} {b["kwh"]}', f'paleco_bill_rate{m} {b["php"] / b["kwh"]:.4f}']
        if b.get("own_kwh") is not None:
            o += [f'paleco_bill_own_kwh{m} {b["own_kwh"]}', f'paleco_bill_own_hours_percent{m} {b["own_hours_percent"]}']
    return o


def take_energy(raw):
    rows = []
    for row in json.loads(raw)[:100]:
        name, label, value = row
        if name not in ENERGY or isinstance(value, bool):
            continue
        try:
            value = float(value)
        except (TypeError, ValueError):   # "unknown" or "unavailable": leave a gap
            continue
        if value - value == 0:
            rows.append((name, clean(label), value))
    now = time.time()
    with lock:
        grid = next((v for n, l, v in rows if (n, l) == ("home_power_watts", "Grid")), None)
        if grid is not None:    # mains total: power x time (the meter's own total has false jumps)
            m = state.get("meter")
            if m is None:
                m = load(f"{CONF}/meter_start.json", {"kwh": 0.0, "at": now})
                m["watts"] = grid
                m["first"] = True
            gap = now - m["at"]
            if 0 < gap <= (7200 if m.pop("first", False) else 600):   # longer: unknown, so not counted
                m["kwh"] += max(0.0, m["watts"] + grid) / 2 * gap / 3.6e6
            state["meter"] = {"kwh": m["kwh"], "at": now, "watts": grid}
            rows.append(("home_energy_kwh_total", "PALECO meter", round(m["kwh"], 4)))
        energy.update(at=now, rows=rows)


def energy_metrics():
    if time.time() - energy["at"] > 120:   # Home Assistant is silent: show a gap, not old numbers
        return []
    return [name + (f'{{{ENERGY[name]}="{q(label)}"}}' if ENERGY[name] else "") + f" {value}"
            for name, label, value in energy["rows"]]


def summary():
    dev = []
    for mac, d in state["dev"].items():
        i, n = ident(mac)
        s = live["speed"].get(mac, {"up": 0, "down": 0}) if live["ok"] else {"up": 0, "down": 0}
        dev.append({"id": i, "name": n, "down": round(s["down"], 2), "up": round(s["up"], 2),
                    "today": round((d["today"]["down"] + d["today"]["up"]) / 1e9, 3),
                    "month": round((d["monthly"]["down"] + d["monthly"]["up"]) / 1e9, 3)})
    dev.sort(key=lambda x: (-(x["down"] + x["up"]), -x["today"]))
    return {"ok": live["ok"], "pause_ok": live["pause_ok"], "paused": sorted(state["paused"]),
            "newest": state["newest"], "slots": slots(time.time()), "active": sum(1 for x in dev if x["down"] + x["up"] >= 0.1), "devices": dev}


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
        if self.client_address[0] in ALLOWED and self.path == "/json":   # check from Home Assistant, with energy readings
            n = int(self.headers.get("Content-Length") or 0)
            try:
                take_energy(self.rfile.read(max(0, min(n, 20000))))
            except (ValueError, TypeError) as e:
                print("energy readings not understood:", type(e).__name__, flush=True)
            with lock:
                return self.reply(200, json.dumps(summary()).encode(), "application/json")
        if self.client_address[0] not in ALLOWED or self.path not in ("/names", "/switches"):
            return self.reply(403)
        try:
            n = int(self.headers.get("Content-Length", 0))
            new = json.loads(self.rfile.read(min(n, 20000)))
            if self.path == "/switches":   # "on" = internet, "off" = paused, anything else = no change
                sw = {k: v for k, v in new.items() if CAN_PAUSE.fullmatch(k) and v in ("on", "off")}
                with lock:
                    was = set(state["paused"])
                    now = (was - {k for k, v in sw.items() if v == "on"}) | {k for k, v in sw.items() if v == "off"}
                    state["paused"] = sorted(now)
                    if now != was:
                        save()
                        print("paused now:", ", ".join(sorted(now)) or "nobody", flush=True)
                        wake.set()
                return self.reply(204)
            given = {k: clean(v) for k, v in new.items() if CAN_PAUSE.fullmatch(k)}
        except (ValueError, AttributeError):
            return self.reply(400)
        with lock:
            for v in state["slots"].values():   # empty = no name chosen in Home Assistant
                if v["id"] in given:
                    v["ha"] = given[v["id"]]
        self.reply(204)

    def log_message(self, *a):
        pass


PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Whose device is this?</title><style>
body{{font:18px/1.5 system-ui,sans-serif;margin:0;background:#f3f5f7;color:#1b1f23}}main{{max-width:26rem;margin:8vh auto;padding:1.5rem;background:#fff;border-radius:16px}}
h1{{font-size:1.5rem;margin:0 0 .5rem}}label{{display:block;font-weight:600;margin:1.2rem 0 .3rem}}input,button{{font:inherit;width:100%;box-sizing:border-box;padding:.8rem;border-radius:10px;border:1px solid #8a949e}}
button{{margin-top:1rem;background:#0b6bcb;color:#fff;border:0;font-weight:600}}small{{color:#57606a}}
@media(prefers-color-scheme:dark){{body{{background:#111417;color:#e8eaed}}main{{background:#1c2126}}input{{background:#111417;color:inherit}}small{{color:#a5afb9}}}}</style>
<main><h1>{title}</h1>{body}</main></html>"""


def mac_of(ip):
    try:
        with open(ARP) as f:
            for r in f.readlines()[1:]:
                p = r.split()
                if p[0] == ip and p[3] != "00:00:00:00:00:00":
                    return p[3].lower()
    except (OSError, IndexError):
        pass
    return None


class Page(BaseHTTPRequestHandler):
    """Home page for naming the device that opens it. It can only name itself."""
    timeout = 10

    def out(self, code, title, body):
        b = PAGE.format(title=title, body=body).encode()
        self.send_response(code)
        for k, v in (("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(b))), ("Cache-Control", "no-store"),
                     ("X-Frame-Options", "DENY"), ("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'")):
            self.send_header(k, v)
        self.end_headers(); self.wfile.write(b)

    def device(self):
        ip = self.client_address[0]
        mac = mac_of(ip)
        with lock:
            v = add_slot(mac, time.time()) if mac and (in_pool(ip) or mac in state["slots"]) else None
            return mac, v, (v["ha"] or auto_name(mac, v)) if v else None

    def do_GET(self):
        if self.path.split("?")[0] != "/":
            return self.out(404, "Not found", "<p>Open the main page instead.</p>")
        mac, v, name = self.device()
        if not v:
            return self.out(200, "This device is already set up", "<p>It has a fixed name, so there is nothing to do here.</p>")
        guess = "" if name.startswith(("New device", "Unknown")) else html.escape(name, quote=True)
        self.out(200, "Whose device is this?", f"""<p>Now shown as <b>{html.escape(name)}</b>.</p>
<form method="post" action="/"><label for="n">Name for this device</label><input id="n" name="n" maxlength="40" required autocomplete="off" placeholder="Ana's phone" value="{guess}">
<button>Save</button></form><p><small>This name is shown on our home internet page, with how much data the device uses. It does not show websites or apps.</small></p>""")

    def do_POST(self):
        host = self.headers.get("Host", "")
        if self.headers.get("Origin", "http://" + host) != "http://" + host:
            return self.out(403, "Not allowed", "<p>Please open the page directly.</p>")
        try:
            n = int(self.headers.get("Content-Length", 0))
        except ValueError:
            n = 0
        form = urllib.parse.parse_qs(self.rfile.read(max(0, min(n, 2000))).decode("utf-8", "replace"))
        want = clean(form.get("n", [""])[0])
        mac, v, _ = self.device()
        if not v or not want:
            return self.out(400, "Not saved", '<p>Please type a name.</p><p><a href="/">Try again</a></p>')
        with lock:
            v["claimed"] = want
            shown = v["ha"] or want
            save()
        extra = "" if shown == want else f"<p>Kevin already named it <b>{html.escape(shown)}</b>, so that name stays.</p>"
        self.out(200, "Thank you!", f"<p>Saved as <b>{html.escape(want)}</b>.</p>{extra}<p>You can close this page.</p>")

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    threading.Thread(target=loop, daemon=True).start()
    threading.Thread(target=pause_loop, daemon=True).start()
    threading.Thread(target=ThreadingHTTPServer(("0.0.0.0", PAGE_PORT), Page).serve_forever, daemon=True).start()
    ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
