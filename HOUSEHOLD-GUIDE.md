# 🏠 Household Guide

### A simple guide to the electricity, Wi-Fi, CCTV and smart switches in our house

**Who is this for?** Everyone living in the house. You do **not** need to know anything about computers.

**What will you learn?**

1. What the boxes and gadgets around the house do
2. Where our electricity comes from (and how to save money)
3. How the Wi-Fi works
4. How the CCTV works
5. What to do, step by step, when something stops working
6. What you should never touch

> 💬 **Tip:** If a word is new to you, look it up in the [word list (glossary)](GLOSSARY.md).

> 📍 **Where are the main machines?** The main router, CCTV recorder, camera switch, inverter, battery and Home Assistant box are all on the **ground floor**. The two Wi-Fi boxes (access points) are **upstairs**, in 2nd floor Room 1 and Room 3.

---

## Part 1 — Meet the devices

Our house has a few "behind the scenes" machines. You don't need to operate them, but it helps to know what they are, so you know what is broken when something stops working.

| | Device | Where | What it does, in plain words | If it turns off… |
|---|---|---|---|---|
| 🔲 | **Inverter** | Ground floor | The "heart" of the house's electricity. It takes power from the solar panels, the battery, or PALECO and sends it to every outlet and light. | **The whole house loses power.** |
| 🔋 | **Battery** | Ground floor | Stores extra solar power so we can use it at night. | The house uses PALECO power instead (we pay for it). |
| 🌐 | **Internet modem** | Ground floor | The box from the internet company. It brings the internet into the house. | No internet anywhere — but Wi-Fi may still show as "connected". |
| 📶 | **Main router** | Ground floor | Takes the internet from the modem and shares it to everyone through Wi-Fi and cables. It also connects the CCTV. | No internet **and** the Wi-Fi cameras stop recording. |
| 📶 | **Access points** (2 boxes) | 2nd floor, Rooms 1 & 3 | "Wi-Fi boosters". They give out the same Wi-Fi so it reaches the 2nd floor. | Weak or no Wi-Fi in that part of the house only. |
| 📼 | **CCTV recorder** (also called **NVR**) | Ground floor | A box with a hard drive inside that records all cameras, 24 hours a day. | **Cameras stop recording.** Nothing is saved. |
| 🔌 | **Camera switch** (also called **PoE switch**) | Ground floor | A box with many cable sockets. It gives **power and internet** to the wired cameras, one cable each. | The wired cameras go black. |
| 📷 | **Cameras** | Around the house | 6 with cables (very reliable) and 5 small Tapo cameras on Wi-Fi. | That camera shows "No video". |
| 🏡 | **Home Assistant** (runs inside the laptop server) | Laptop server | The "brain" for smart devices. It lets us control switches from the phone and sends alerts (for example: "Battery full", "Brownout"). | Smart switches still work by hand, but phone control and alerts stop. |
| 💻 | **Laptop server** (Acer laptop, lid closed) | Ask Kevin | A computer that stays on all day and runs Home Assistant. **It is working even with the lid closed.** | **Home Assistant stops:** no phone control and no alerts. Switches still work by hand. Tell Kevin. |
| 💡 | **Smart switches and plugs** (Sonoff) | Around the house | Normal switches and outlets that can also be controlled from the phone, and that measure how much power an appliance uses. | Use them by hand like a normal switch. |

---

## Part 2 — Where our electricity comes from

```mermaid
flowchart LR
    SUN["☀️ Solar panels<br/>on the roof<br/><br/>Make electricity<br/>from sunlight"] --> INV["🔲 Inverter<br/><br/>Decides where the<br/>power comes from<br/>and sends it to<br/>the house"]
    BAT["🔋 Battery<br/><br/>Stores extra<br/>solar power<br/>for the night"] <--> INV
    GRID["⚡ PALECO<br/><br/>Electric company<br/>(we pay for this)"] -. "only when needed" .-> INV
    INV --> HOUSE["🏠 Every light, outlet,<br/>aircon, ref and<br/>water pump in the house"]
```

### What happens during the day and at night

```mermaid
flowchart LR
    subgraph DAY["☀️ Daytime (sunny)"]
        D1["Solar panels power the house"] --> D2["Extra power charges the battery"]
        D2 --> D3["When the battery is full,<br/>extra solar is WASTED"]
    end
    subgraph NIGHT["🌙 Night-time"]
        N1["Battery powers the house"] --> N2["When the battery gets low,<br/>PALECO takes over"]
    end
    DAY --> NIGHT
```

**Why does this matter to you?**

- Our inverter is set to **never send extra solar power back to PALECO**. So when the battery is full on a sunny day, the extra solar power is simply **thrown away**.
- That means the **cheapest time** to use heavy appliances is **sunny late morning to early afternoon, when the battery is full**.
- Using heavy appliances **at night** drains the battery faster, and then we start paying PALECO.

### 💰 Money-saving habits

| ✅ Do this | ❌ Avoid this |
|---|---|
| Run the **washing machine, flat iron, water pump** around midday on sunny days | Running several heavy appliances at the same time at night |
| Turn on the aircon in the afternoon while there's still sun | Leaving the aircon on high all night when the battery is already low |
| Watch for the phone alert **"Battery full — run heavy loads now"** | Ignoring the alert **"Grid used while battery is healthy"** — tell Kevin |

> 🔔 **Phone alerts you may see** (from Home Assistant): *Grid outage* (brownout started), *Grid restored* (brownout ended), *Battery low*, *Battery full — run heavy loads now*, *Inverter overheating*, *Washing machine finished*, *Water pump running too long*.

---

## Part 3 — How the Wi-Fi works

```mermaid
flowchart TB
    NET["🌐 Internet modem<br/>(from the internet company)"] --> R["📶 Main router"]
    R -- cable --> A1["📶 Access point<br/>2nd floor, Room 1"]
    R -- cable --> A3["📶 Access point<br/>2nd floor, Room 3"]
    R -. "Wi-Fi" .-> P1["📱 Phones and tablets<br/>near the main router"]
    A1 -. "Wi-Fi" .-> P2["📱 Phones and laptops<br/>near Room 1"]
    A3 -. "Wi-Fi" .-> P3["📺 TVs and devices<br/>near Room 3"]
```

**The important things to know:**

- There is only **one Wi-Fi name: `emilyn`**. The password is the same everywhere.
- The three boxes (main router + 2 access points) all give out the **same Wi-Fi**. Your phone automatically uses the **closest** one as you walk around the house. You don't have to pick.
- If you see other Wi-Fi names (like *PLDTHOMEFIBR…*, *Converge…*, *Amed*, *BAYANI2025*), those are **neighbours**. Don't connect to them.
- If you ever see a Wi-Fi named **`AP_1144508569`**, that's the **solar inverter's setup network**. It only appears if the inverter lost its connection. Don't connect to it — tell Kevin.

---

## Part 4 — How the CCTV works

```mermaid
flowchart LR
    subgraph WIRED["📷 Cameras with a cable (6)"]
        W["Very reliable.<br/>Power and video<br/>come through<br/>one cable."]
    end
    subgraph WIFI["📷 Tapo cameras on Wi-Fi (5)"]
        T["Plugged into a<br/>power outlet.<br/>Video goes through<br/>Wi-Fi."]
    end
    WIRED --> SW["🔌 Camera switch"]
    SW --> NVR["📼 CCTV recorder<br/><br/>Records all cameras<br/>24 hours a day"]
    WIFI -. "Wi-Fi" .-> R["📶 Main router"] --> NVR
    NVR --> VIEW["📱 Watch live or<br/>replay on phone / TV"]
```

**Things to know:**

- The recorder records **all the time**, not only when there's movement.
- When its storage is full, it **automatically erases the oldest videos** to make room. So if something happened and you need the video, **tell Kevin right away** — after some days it will be gone.
- **During a brownout**, if the recorder or the camera switch loses power, **nothing is recorded** until power comes back.
- Tapo (Wi-Fi) cameras can drop out if the Wi-Fi signal is weak. The cameras with cables almost never do.

---

## Part 5 — What to do when something stops working

**General rule:** Most problems fix themselves after a brownout. **Wait 5 minutes first.** Then try the steps below. If the steps don't help, **stop and call Kevin** — don't keep unplugging things.

### 🔴 Problem A: "There's no internet"

```mermaid
flowchart TD
    A["📱 No internet on my phone"] --> B{"Ask someone else:<br/>do they have internet?"}
    B -- "They have internet,<br/>only I don't" --> C["Problem is only your phone.<br/>Turn your phone's Wi-Fi OFF,<br/>wait 5 seconds, turn it ON."]
    B -- "Nobody has internet" --> D{"Was there a brownout<br/>in the last 5 minutes?"}
    D -- Yes --> E["⏳ Wait 5 minutes.<br/>Everything restarts by itself."]
    D -- No --> F["Restart the main router<br/>(steps below)"]
    E --> G{"Working now?"}
    F --> G
    C --> G
    G -- Yes --> H["✅ Done"]
    G -- No --> I["📞 Call Kevin"]
```

**How to restart the main router (only if nobody has internet and there was no brownout):**

1. Go to the **main router** on the **ground floor**.
2. Pull out its **power plug** — not the other cables.
3. **Count to 10.**
4. Plug it back in.
5. **Wait 3 minutes.** The lights on the front will blink while it starts — that's normal.
6. Check your phone. If there's still no internet, **call Kevin**.

> ⚠️ Restarting the router also briefly stops the Wi-Fi cameras. They come back on their own after a few minutes.

---

### 🔴 Problem B: "A camera shows black / No video"

```mermaid
flowchart TD
    A["📷 One camera shows<br/>'No video' or black"] --> B{"Was there a brownout<br/>in the last 5 minutes?"}
    B -- Yes --> C["⏳ Wait 5 minutes"]
    B -- No --> D{"Is it a small Tapo camera<br/>plugged into an outlet?"}
    D -- "Yes (Tapo)" --> E["Unplug the camera,<br/>count to 10,<br/>plug it back in.<br/>Wait 3 minutes."]
    D -- "No (camera with a cable)" --> F["Do NOT open anything.<br/>📞 Call Kevin"]
    C --> G{"Working now?"}
    E --> G
    G -- Yes --> H["✅ Done"]
    G -- No --> F
```

**If ALL cameras show "No video" at the same time:** the recorder or the camera switch has no power. Wait 5 minutes after any brownout. If they're still all black, **call Kevin**.

---

### 🔴 Problem C: "A smart switch or light says *Unavailable* in the app"

This means the switch lost its Wi-Fi connection. **The light can still be used by hand.**

1. Press the switch **by hand** to check that it still works normally.
2. If it's a plug, **unplug it, count to 10, and plug it back in.**
3. If it's a wall switch, ask Kevin before turning off any breaker.
4. **Wait 2 minutes** and check the app again.
5. Still *Unavailable*? Tell Kevin — it's not urgent.

---

### 🔴 Problem D: "Brownout!" ⚡

```mermaid
flowchart LR
    B["⚡ PALECO power goes out"] --> INV["🔲 Inverter switches<br/>to battery by itself"]
    INV --> OK["🏠 Lights and outlets<br/>keep working"]
    B --> PH["📱 You get the alert<br/>'Grid outage'"]
```

**What to do during a brownout:**

1. **Nothing urgent** — the house runs on the battery automatically.
2. **Save battery:** turn off the aircon and avoid the water pump, flat iron and washing machine until power returns.
3. When PALECO power returns, you get the alert **"Grid restored"**. You can use appliances normally again.
4. If the battery gets very low, you'll get **"Battery low"** — turn off anything you don't need.

---

### 🔴 Problem E: "Home Assistant won't open when I'm away from home"

1. Check that **mobile data** is on and still has load.
2. Open the **Tailscale** app. If it doesn't say **Connected**, tap **Connect**.
3. Close Home Assistant and open it again.
4. If your phone has two SIMs, switch mobile data to **Globe**.
5. Still not working? Note the **time** and which **SIM** you used, then tell Kevin.

---

## Part 6 — Please don't touch 🚫

These keep the whole house running. **Never unplug, move, or press buttons on them** unless Kevin asks you to.

| Device | Why it's important |
|---|---|
| 🔲 **Inverter** and the **small black stick** plugged into it | Runs all the electricity in the house. The stick sends power readings to the phone app. |
| 🔋 **Battery** | Stores power for the night. |
| ⚡ **Inside of the breaker box** | Parts stay live even when the main breaker is off. Keep the cover on. See [the panel page](electrical/README.md). |
| 📼 **CCTV recorder** and the **camera switch** | Unplugging stops all recording. |
| 💻 **Laptop server** (lid closed) | It runs Home Assistant, which controls the smart switches and sends the alerts. It is on even though it looks off. Don't move it, unplug it, or pull its network cable. |
| 📶 **Access points** in Room 1 and Room 3 | They give Wi-Fi to the 2nd floor. |

> 🚫 **Never press a RESET button or a tiny pinhole button** on any of these. Reset erases all settings, and it can take hours to set up again.

---

## 📞 Who to call

| Problem | What to do |
|---|---|
| Anything in this guide that the steps didn't fix | **Call Kevin** |
| Burning smell, smoke, sparks, or a very hot inverter or battery | **Get everyone away from it, then call Kevin right away.** Only switch off the main breaker if you can reach it safely. |
| Internet company outage (modem lights red or off for over 30 minutes) | Call the internet company hotline (ask Kevin for the number) |
