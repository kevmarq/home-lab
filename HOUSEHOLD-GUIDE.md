# Household Guide — How Our Home Systems Work

This page is for everyone at home. No technical knowledge needed.

---

## 1. Where our electricity comes from

```mermaid
flowchart LR
    SUN["☀️ Solar panels<br/>on the roof"] --> INV["🔲 Inverter<br/>(the big box that<br/>runs the house)"]
    BAT["🔋 Battery"] <--> INV
    GRID["⚡ PALECO<br/>(electric company)"] -. backup only .-> INV
    INV --> HOUSE["🏠 Everything in the house<br/>lights, outlets, aircon,<br/>water pump, ref"]
```

**In simple words:**
- During the day, the **solar panels** power the house and charge the **battery**.
- At night, the **battery** powers the house.
- **PALECO** power is only used when the battery runs low, or briefly when big appliances start (water pump, aircon).
- We **do not sell** electricity back to PALECO. Extra solar is wasted, so **run heavy appliances (washing machine, ironing, aircon) when the battery is full and the sun is out.** Home Assistant sends a notification when that's a good time.

---

## 2. How the internet and Wi-Fi reach each room

```mermaid
flowchart TB
    ISP["🌐 Internet modem"] --> R["📶 Main router<br/>Wi-Fi: emilyn"]
    R --> AP1["📶 Access point<br/>2F Room 1<br/>Wi-Fi: emilyn"]
    R --> AP3["📶 Access point<br/>2F Room 3<br/>Wi-Fi: emilyn"]
    R --> NVR["📼 CCTV recorder"]
    R --> HA["🏡 Home Assistant<br/>(small computer that<br/>controls smart devices)"]
    R -. Wi-Fi .-> PHONES["📱 Phones, TVs, tablets"]
    R -. Wi-Fi .-> SMART["💡 Smart switches & plugs"]
```

**In simple words:**
- There is **one Wi-Fi name: `emilyn`** — the same password works everywhere.
- Your phone automatically connects to whichever box is closest. You don't need to choose.
- The boxes upstairs are connected to the main router by cable.

---

## 3. How the CCTV works

```mermaid
flowchart LR
    subgraph CABLE["Cameras with cables (very reliable)"]
        C1["📷 6 wired cameras"]
    end
    subgraph WIFI["Cameras on Wi-Fi"]
        C2["📷 5 Tapo cameras"]
    end
    CABLE --> SW["🔌 PoE switch<br/>(powers the cameras)"]
    SW --> NVR["📼 CCTV recorder<br/>(stores the video<br/>on a hard drive)"]
    WIFI -. Wi-Fi .-> NVR
    NVR --> VIEW["📱 View on phone / TV"]
```

**In simple words:**
- All cameras send video to the **CCTV recorder**, which records **24 hours a day**.
- When the hard drive is full, the **oldest video is erased automatically** to make room.
- Cameras on **cable** are the most reliable. **Wi-Fi** cameras can drop out if the signal is weak.

---

## 4. What to do when something stops working

### "There's no Wi-Fi / no internet"

```mermaid
flowchart TD
    A["No internet on my phone"] --> B{"Other people<br/>also have no internet?"}
    B -- "No, just me" --> C["Turn your phone's Wi-Fi<br/>off and on again"]
    B -- "Yes, everyone" --> D{"Is there a brownout<br/>or power outage?"}
    D -- Yes --> E["Wait for power to return.<br/>Everything restarts by itself<br/>within 3–5 minutes."]
    D -- No --> F["Unplug the main router,<br/>wait 10 seconds,<br/>plug it back in.<br/>Wait 3 minutes."]
    F --> G{"Working now?"}
    G -- No --> H["Call Kevin 📞"]
    G -- Yes --> I["✅ Done"]
```

### "A camera shows black or 'no video'"

```mermaid
flowchart TD
    A["Camera shows no video"] --> B{"Did the power just<br/>go out and come back?"}
    B -- Yes --> C["Wait 5 minutes.<br/>Cameras restart by themselves."]
    B -- No --> D{"Is it a Wi-Fi<br/>(Tapo) camera?"}
    D -- Yes --> E["Unplug the camera's power,<br/>wait 10 seconds, plug it back in."]
    D -- No --> F["Check that the camera's<br/>cable is firmly plugged in."]
    E --> G{"Working after 5 minutes?"}
    F --> G
    G -- No --> H["Call Kevin 📞"]
    G -- Yes --> I["✅ Done"]
```

### "A smart switch or light shows 'Unavailable' in the app"

```mermaid
flowchart TD
    A["Switch shows Unavailable"] --> B["Turn it off and on using<br/>the physical wall switch<br/>or breaker"]
    B --> C["Wait 1–2 minutes"]
    C --> D{"Working now?"}
    D -- Yes --> E["✅ Done"]
    D -- No --> F["Call Kevin 📞"]
```

---

## 5. Please don't touch 🚫

| Device | Where | Why |
|---|---|---|
| 🔲 Inverter and its small black stick | Inverter area | Runs all house power. The stick sends data to Home Assistant. |
| 📶 Main router | Beside the internet modem | Unplugging it stops internet **and** cameras. |
| 📼 CCTV recorder and the switch beside it | — | Unplugging stops all recording. |
| 🏡 Home Assistant (small Raspberry Pi box) | — | Controls smart switches and energy alerts. |

**Never press reset buttons** (small holes you poke with a pin) on any of these — it erases their settings.

---

## 6. Good habits that save money 💡

- ☀️ **Sunny midday + battery full** → best time for washing machine, ironing, water pump, aircon.
- 🌙 **At night** → avoid running several heavy appliances at the same time; the battery drains faster and PALECO power kicks in.
- 📲 Watch for Home Assistant notifications: *"Battery full — run heavy loads now"* and *"Grid used while battery is healthy"*.
