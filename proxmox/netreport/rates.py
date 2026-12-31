#!/usr/bin/env python3
"""Writes rates.om: the PALECO rate for each past day, from bills.json (total divided by kWh). Home Assistant's rate after the last bill."""
import json, sys
from datetime import datetime, timedelta, timezone
PH = timezone(timedelta(hours=8))
b = json.load(open("bills.json")); now_rate = float(sys.argv[1])
T = lambda s: int(datetime.fromisoformat(s).replace(tzinfo=PH, hour=12).timestamp())
start, end = int(datetime(2025, 4, 9, tzinfo=PH).timestamp()), int(datetime(2026, 12, 31, 18, tzinfo=PH).timestamp())
with open("rates.om", "w") as f:
    f.write("# TYPE home_rate_php gauge\n")
    for t in range(start, end, 240):
        r = next((x["php"] / x["kwh"] for x in b if t < T(x["to"])), now_rate)
        f.write(f"home_rate_php {r:.4f} {t}\n")
    f.write("# EOF\n")
