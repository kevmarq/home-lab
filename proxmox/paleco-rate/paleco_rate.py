#!/usr/bin/env python3
"""Read PALECO's monthly residential rate from its picture and send it to Home Assistant.

  paleco_rate.py            normal run: act only when a new month is posted
  paleco_rate.py --test [N] read the newest N pictures and print results; sends nothing
"""
import io, json, os, re, subprocess, sys, tempfile, time, urllib.request
from datetime import datetime
from html.parser import HTMLParser
from PIL import Image, ImageOps

PAGE = "https://paleco.net/paleco/rates-generation-charges/"
STATE = "/var/lib/paleco-rate/state.json"
LOW, HIGH, MAX_CHANGE = 5.0, 25.0, 0.25
STALE_DAYS = 7
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) paleco-rate-home/1.0"}


class CheckFailed(Exception):
    pass


class Posts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        m = re.fullmatch(r"\s*Power Rates for (\w+ \d{4})\s*", a.get("alt") or "", re.I)
        if tag != "img" or not m:
            return
        src = next((a[k] for k in ("data-src", "data-lazy-src", "src")
                    if (a.get(k) or "").startswith("https://paleco.net/")), None)
        try:
            when = datetime.strptime(m[1].title(), "%B %Y")
        except ValueError:
            return
        if src:
            # drop WordPress' size suffix to get the full picture
            self.found.setdefault(when, re.sub(r"-\d+x\d+(\.\w+)$", r"\1", src))


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        return r.read(15_000_000)


def posts():
    p = Posts()
    p.feed(get(PAGE).decode("utf-8", "replace"))
    if not p.found:
        raise RuntimeError("no rate posts found on the page")
    return sorted(p.found.items(), reverse=True)


def ocr(img, *args):
    with tempfile.NamedTemporaryFile(suffix=".png") as f:
        img.save(f.name)
        return subprocess.run(["tesseract", f.name, "-", "-l", "eng", *args], check=True,
                              capture_output=True, text=True, timeout=90).stdout.strip()


def yellow_box(img, x0, y0, x1, y1):
    """Cut out the yellow label inside a region given as fractions of the picture."""
    w, h = img.size
    part = img.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    r, g, b = part.split()
    mask = Image.new("L", part.size)
    mask.putdata([255 if R > 200 and G > 190 and B < 110 else 0
                  for R, G, B in zip(r.getdata(), g.getdata(), b.getdata())])
    box = mask.getbbox()
    if not box or box[2] - box[0] < 0.15 * w or box[3] - box[1] < 0.02 * h:
        raise CheckFailed("the yellow label was not found; the picture layout may have changed")
    return part.crop(box)


def prepare(box, scale, threshold=None):
    red = box.getchannel("R")  # yellow turns white; green and black letters turn dark
    red = red.resize((red.width * scale, red.height * scale), Image.LANCZOS)
    red = red.point(lambda v: 255 if v > threshold else 0) if threshold else ImageOps.autocontrast(red)
    return ImageOps.expand(red, 30, 255)


def number(text):
    m = re.search(r"(?<!\d)(\d{1,2}\.\d{4})(?!\d)", text.replace(" ", ""))
    return float(m[1]) if m else None


def read(url, when, previous=None):
    img = Image.open(io.BytesIO(get(url))).convert("RGB")
    month = ocr(prepare(yellow_box(img, .15, .14, .88, .24), 3), "--psm", "7")
    if f"{when:%B %Y}".upper().replace(" ", "") not in month.upper().replace(" ", ""):
        raise CheckFailed(f"month in the picture reads '{month}', expected {when:%B %Y}")
    box = yellow_box(img, .44, .34, .90, .46)
    texts = [ocr(prepare(box, 3, 128), "--psm", "7"), ocr(prepare(box, 4), "--psm", "6")]
    first, second = map(number, texts)
    if first is None or first != second:
        raise CheckFailed(f"the two readings differ: {texts}")
    if not LOW <= first <= HIGH:
        raise CheckFailed(f"{first} is outside {LOW}-{HIGH}")
    if previous and abs(first / previous - 1) > MAX_CHANGE:
        raise CheckFailed(f"{first} is more than {MAX_CHANGE:.0%} away from {previous}")
    return first


def send(**data):
    req = urllib.request.Request(os.environ["WEBHOOK_URL"], json.dumps(data).encode(),
                                 {"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=20) as r:
        if r.status != 200:
            raise RuntimeError(f"Home Assistant answered {r.status}")


def save(state):
    with open(STATE + ".tmp", "w") as f:
        json.dump(state, f, indent=2)
    os.replace(STATE + ".tmp", STATE)


def main():
    if "--test" in sys.argv:
        n = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 3
        for when, url in posts()[:n]:
            try:
                print(f"{when:%B %Y}: {read(url, when):.4f}  OK")
            except CheckFailed as e:
                print(f"{when:%B %Y}: REFUSED - {e}")
        return

    with open(STATE) as f:
        state = json.load(f)
    try:
        when, url = posts()[0]
    except Exception as e:
        print("page problem:", e)
        if time.time() - state["last_ok"] > STALE_DAYS * 86400 and not state.get("stale_sent"):
            send(status="failed", month="", reason=f"PALECO page not readable for {STALE_DAYS} days", url=PAGE)
            save({**state, "stale_sent": True})
        return
    state.update(last_ok=int(time.time()), stale_sent=False)
    key = f"{when:%Y-%m}"
    if key <= state["month"] or key == state.get("failed"):
        print("no new month; newest is", key)
    else:
        try:
            rate = read(url, when, state["rate"])
        except CheckFailed as e:
            print("refused:", e)
            send(status="failed", month=f"{when:%B %Y}", reason=str(e)[:200], url=url)
            state["failed"] = key
        else:
            send(status="ok", month=f"{when:%B %Y}", rate=rate, url=url)
            state.update(month=key, rate=rate)
            print("sent", key, rate)
    save(state)


if __name__ == "__main__":
    main()
