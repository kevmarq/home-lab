#!/usr/bin/env python3
"""Copies past energy readings from Home Assistant into Prometheus (container 109). Runs on the laptop server.
  python3 history.py read    read Home Assistant's hourly history and show a check. Changes nothing.
  python3 history.py make    write history.om (ready for Prometheus) and meter_start.json
"""
import base64, json, subprocess, sys, zlib
from datetime import datetime, timedelta, timezone
PH = timezone(timedelta(hours=8))
I = "sensor.srne_hesp_12kw_inverter_"
E, D = "home_energy_kwh_total", "home_device_kwh_total"
P, W = "home_power_watts", "home_device_watts"
TOTAL = {  # running totals (kWh)
 "sensor.house_meter": (E, "source", "PALECO meter"), I+"total_production": (E, "source", "Solar"), I+"total_energy_import": (E, "source", "Grid"),
 I+"total_load_consumption": (E, "source", "House"), "sensor.battery_energy_charged_total": (E, "source", "Battery charged"),
 "sensor.battery_energy_discharged_total": (E, "source", "Battery used"), "sensor.refrigerator_refrigerator_energy": (D, "device", "Refrigerator"),
 "sensor.refrigerator_chest_chest_freezer_energy": (D, "device", "Chest freezer"), "sensor.washing_machine_automatic_washing_machine_energy": (D, "device", "Washing machine"),
 "sensor.internet_outlet_internet_outlet_energy": (D, "device", "Internet outlet"), "sensor.garage_lights_cctv_bodega_hallway_garage_lights_cctv_energy": (D, "device", "Garage lights and CCTV"),
 "sensor.living_room_outlet_energy": (D, "device", "Living room outlet"), "sensor.bedroom_air_conditioner_total_energy_consumption": (D, "device", "Bedroom aircon")}
MEAN = {  # hourly averages
 I+"pv_power": (P, "source", "Solar"), I+"load_l3_power": (P, "source", "House"), I+"battery_power": (P, "source", "Battery"),
 "sensor.house_meter_sonoff_10023a5227_power": (P, "source", "Grid"), I+"battery": ("home_battery_percent", "", ""),
 "sensor.sonoff_100147d854_power": (W, "device", "Refrigerator"), "sensor.sonoff_1002162836_power": (W, "device", "Chest freezer"),
 "sensor.sonoff_1002176264_power": (W, "device", "Washing machine"), "sensor.sonoff_1002166681_power": (W, "device", "Internet outlet"),
 "sensor.sonoff_1002162838_power": (W, "device", "Garage lights and CCTV"), "sensor.sonoff_100175e4d2_power": (W, "device", "Living room outlet"),
 "sensor.sonoff_10021628b4_power": (W, "device", "Water pump"), "sensor.bedroom_air_conditioner_realtime_power": (W, "device", "Bedroom aircon")}
END = datetime(2026, 12, 31, 18, 0, tzinfo=PH).timestamp()   # live readings start after this
FILE = "history.json"


def read():
    code = ("import sqlite3,json,zlib,base64;c=sqlite3.connect('file:/config/home-assistant_v2.db?mode=ro',uri=True);w=%r;o={};"
            "[o.__setitem__(s,[[int(a),b,d,e] for a,b,d,e in c.execute('select start_ts,state,sum,mean from statistics where metadata_id=? order by start_ts',(i,))]) "
            "for i,s in c.execute('select id,statistic_id from statistics_meta') if s in w];"
            "print(base64.b64encode(zlib.compress(json.dumps(o).encode(),9)).decode())") % sorted(list(TOTAL) + list(MEAN))
    r = json.loads(subprocess.run(["qm", "guest", "exec", "100", "--timeout", "120", "--", "docker", "exec", "homeassistant", "python3", "-c", code],
                                  capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout)
    if r.get("exitcode") != 0 or r.get("out-truncated"):
        sys.exit("reading failed: " + str(r.get("err-data", r))[-400:])
    raw = zlib.decompress(base64.b64decode(r["out-data"]))
    open(FILE, "wb").write(raw)
    return json.loads(raw)


def steps(rows):
    """Hourly use from Home Assistant's own corrected sum."""
    out, last = [], None
    for t, state, total, _ in rows:
        if total is None or t + 3600 > END:
            continue
        if last is not None:
            out.append((t + 3600, total - last[1], (t - last[0]) / 3600))
        last = (t, total)
    return out


def check(d):
    for s, (m, l, n) in TOTAL.items():
        a = steps(d.get(s, []))
        if not a:
            print(f"{n:24} no data"); continue
        neg = [x for x in a if x[1] < -0.001]; big = sorted((x for x in a if x[1] > 15 * max(1, x[2])), key=lambda x: -x[1])
        gap = [x for x in a if x[2] > 2]
        day = lambda t: datetime.fromtimestamp(t, PH).strftime("%d %b %y %Hh")
        print(f"{n:24} {day(a[0][0])} to {day(a[-1][0])} | {sum(x[1] for x in a):8.1f} kWh | down {len(neg)} {[(day(x[0]), round(x[1],1)) for x in neg[:3]]} | "
              f"jumps {len(big)} {[(day(x[0]), round(x[1],1)) for x in big[:3]]} | gaps {len(gap)} longest {max([x[2] for x in gap], default=0):.0f}h")
    for s, (m, l, n) in MEAN.items():
        v = [r[3] for r in d.get(s, []) if r[3] is not None]
        t = [r[0] for r in d.get(s, []) if r[3] is not None]
        print(f"{(n or 'Battery %'):24} avg " + (f"{datetime.fromtimestamp(t[0], PH):%d %b %y} {len(v)} h, {min(v):.0f} to {max(v):.0f}" if v else "no data"))


def fmt(m, l, n, v, t):
    return f"{m}{{{l}=\"{n}\"}} {v:.4f} {int(t)}" if l else f"{m} {v:.4f} {int(t)}"


def make(d, now=None):
    """Totals are built backwards from the reading at 18:00 on 31 Dec, so they join the live ones without a step."""
    now = now or datetime.now().timestamp()
    out = {}
    watts = {n: {r[0]: r[3] for r in d.get(s, []) if r[3] is not None} for s, (m, l, n) in MEAN.items()}
    note = []
    for s, (m, l, n) in TOTAL.items():
        if n == "PALECO meter":
            continue
        rows = [r for r in d.get(s, []) if r[0] + 3600 <= END and r[1] is not None]
        if not rows:
            continue
        use = {t: max(0.0, k) for t, k, _ in steps(d[s])}
        end = rows[-1][0] + 3600
        if m == D and n in watts:       # before the plug's own total began: average power x 1 hour
            first = min(use)
            for t, w in watts[n].items():
                if t + 3600 < first and n != "Bedroom aircon":
                    use[t + 3600] = max(0.0, w) / 1000
        v, pts = rows[-1][1], []
        for t in sorted(use, reverse=True):
            pts.append((t, v)); v -= use[t]
        pts.append((min(use) - 3600, v))
        out[(m, l, n)] = pts[::-1]
        note.append((n, sum(use.values())))
    # Mains meter: average power x 1 hour. The container goes on adding from here.
    v, pts, g = 10000.0, [], watts["Grid"]
    last = max(t for t in g if t + 3600 <= now)
    v0 = v - sum(max(0.0, w) for w in g.values() if w) / 1000
    v = v0; pts.append((min(g), v))
    for t in sorted(g):
        if t <= last:
            v += max(0.0, g[t]) / 1000; pts.append((t + 3600, v))
    out[(E, "source", "PALECO meter")] = pts
    note.append(("PALECO meter", v - v0))
    json.dump({"kwh": round(v, 4), "at": last + 3600}, open("meter_start.json", "w"))
    for s, (m, l, n) in MEAN.items():   # one hour = the same average every 4 minutes, so lines are drawn
        a = [(t + k, w) for t, w in sorted(watts[n].items()) for k in range(120, 3600, 240) if t + 3600 <= END]
        if a:
            out[(m, l, n)] = a
    with open("history.om", "w") as f:
        for m in dict.fromkeys(k[0] for k in out):
            f.write(f"# TYPE {m[:-6] if m.endswith('_total') else m} {'counter' if m.endswith('_total') else 'gauge'}\n")
            for (a, l, n), pts in out.items():
                if a == m:
                    f.writelines(fmt(a, l, n, v, t) + "\n" for t, v in pts)
        f.write("# EOF\n")
    for (m, l, n), pts in out.items():
        assert all(a[0] < b[0] for a, b in zip(pts, pts[1:])), n
        if m.endswith("_total"):
            assert all(a[1] <= b[1] + 1e-9 for a, b in zip(pts, pts[1:])), n
    print(len(out), "series,", sum(map(len, out.values())), "points"); print({n: round(k, 1) for n, k in note})
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["read"]:
        check(read())
    elif sys.argv[1:] == ["make"]:
        make(read())
