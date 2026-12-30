# Electrical — Main House Panel

> ### 💬 In plain words
> This is the metal box with all the **circuit breakers** (safety switches). Each breaker protects one part of the house and turns itself off if there is a problem.
>
> **Keep the inside cover on. Never put your hand or any object inside.** Some parts stay live **even when the big 100 A breaker is OFF**.

This page was written from photos taken on 2026-12-30. Wiring was not opened or tested; the only test was the Paleco Input switch-off below. Items marked ❓ still need checking.

## Safety first

| ✅ OK for anyone | ❌ Electrician only |
|---|---|
| Switch a labelled breaker OFF or ON with the cover closed | Remove the inside cover |
| Look, listen and smell from outside | Touch, tighten, move or tape any wire |

- **Burning smell, buzzing, smoke, or brown or melted tape?** Stay away and call Kevin right away.
- **A breaker keeps turning off?** Leave it OFF and call Kevin. Don't keep switching it back on.

## What is in the panel

| Part | Details |
|---|---|
| Main breaker | **Koten PW-100SP**, molded case (MCCB), 2-pole, **100 A**, 50 kA at 220 V |
| Branch breakers | **13 Koten 2-pole, bolt-on** (screwed to the copper bars): 7 left, 6 right, 1 empty slot at lower right |
| Shock protection | No TEST buttons seen, so probably **no** ground-fault (RCBO/GFCI) breakers ❓ |
| Power meter | Sonoff **POWCT**, 100 A clamp around **one** yellow cable |

## Breaker map

Positions count from the top. Ask Kevin before relying on this: what each breaker supplies is not yet recorded.

| Left | Rating | Wires | State in photo | | Right | Rating | Wires | State in photo |
|---|---|---|---|---|---|---|---|---|
| **L1** | 15 A | Yellow | ON | | **R1** | ❓ | **Green** + red | ON |
| **L2** | ❓ | Red | ON | | **R2** | ❓ | Red | ON |
| **L3** | ❓ | Red | ON | | **R3** | ❓ | Red | ON |
| **L4** | ❓ | Blue | ON | | **R4** | ❓ | None seen | Looks OFF |
| **L5** | ❓ | None seen | ON | | **R5** | ❓ | None seen | OFF |
| **L6** | 40 A | Black, **2F room** | ON | | **R6** | 40 A | Black, **2F room** | ON |
| **L7** | 40 A | Black, **2F room** | ON | | — | — | Empty slot | — |

**2nd floor rooms:** the three rooms are on **L6, L7 and R6**, 40 A each, and **each room has its own small breaker box** (confirmed by Kevin, 2026-12-30). Which breaker feeds which room is not recorded yet.

### Planned: smart metering and control for the three rooms

Not bought or installed yet. **Measure the whole room at the house panel; switch single appliances in the room's own box.**

```mermaid
flowchart LR
    K["40 A breaker<br/>L6, L7 or R6"] --> C["📟 Clamp meter<br/>measures only"] --> B["Room breaker box"]
    B --> W["Breaker with<br/>shock protection"] --> S["Smart switch"] --> H["🚿 Water heater"]
    B --> A["❄️ 1 hp aircon"]
    B --> O["💡 Lights, outlets,<br/>rice cooker"]
```

Load of one room, with the appliances planned on 2026-12-30. **Estimates, check every label:**

| Appliance | Watts | Amps at 230 V |
|---|---|---|
| Shower heater | 3,500 | 15 |
| Induction cooker | 2,000 | 9 |
| Second heater ❓ (assumed electric kettle) | 1,500 | 7 |
| Aircon, 1 hp | 900 | 4 |
| Rice cooker | 700 | 3 |
| Lights and small devices | 300 | 1 |
| Mini refrigerator | 100 | under 1 |
| **Everything on** | **9,000** | **39** |

- **One room can reach the limit of its 40 A breaker.** Three rooms would be 27,000 W (117 A): over the 12,000 W inverter **and** the 100 A main.
- Not everything runs at once, but the three shower heaters alone are 10,500 W.

#### Proposed circuits (not approved, for the electrician to check)

```mermaid
flowchart LR
    K["L6, L7, R6<br/>40 A each"] --> C["Contactor + POWCT<br/>one per room"] --> R["🛏️ Aircon, induction,<br/>rice cooker, lights, outlets"]
    H["Three spare positions<br/>L5, R4, R5 ❓"] --> E["20 A breaker with 30 mA<br/>shock protection, one per heater"] --> S["🚿 Shower heaters"]
    F["Empty slot"] --> A["15 A, always on"] --> X["🧊 Mini refs<br/>+ control power"]
```

- With the shower heater on its own circuit, each room's 40 A breaker carries about 5,500 W (24 A).
- The mini refs stay on when a room is switched off.
- **Not solved by this:** total load on the inverter and main. Options: solar water heaters, or shower heaters fed directly from PALECO (after the taped joints are fixed; no hot shower in a brownout).
- [ ] Do not add the shower heaters or induction cookers before a licensed electrical engineer or master electrician does a load calculation.

#### Switching a whole room remotely

Kevin wants to turn each room's whole supply on and off remotely. **One 63 A, 2-pole device per room**, in a DIN-rail box after the Koten breaker:

```mermaid
flowchart LR
    K["Koten 40 A<br/>stays in place"] --> T["Smart breaker<br/>63 A, 2-pole"] --> B["Room breaker box"]
```

| Option | Parts | Notes |
|---|---|---|
| **C (recommended)** | 3 × Sonoff **POWCT** + 3 × 2-pole **63 A contactors** (2NO, 230 V coil) | Control **and** metering. Same Sonoff app and local control as the house meter |
| **A** | 3 × Tongou **TOQCB2-JWT 2P 63 A** | One device per room: on/off, metering, own trip. Tuya Wi-Fi; test local control with one first |
| **B (Sonoff)** | 3 × 2-pole 63 A contactors (2NO, 230 V coil) + 1 × Sonoff **4CH R3** | Sonoff only drives the contactor coils. No metering |

**Option C, one room** (solid = room power, dashed = signals):

```mermaid
flowchart LR
    K["Koten 40 A"] --> C["Contactor<br/>63 A, 2-pole"] --> T["📟 Clamp around<br/>one wire"] --> B["🛏️ Room box"]
    P["📱 Phone /<br/>Home Assistant"] -.-> S["Sonoff POWCT"]
    S -. "on / off" .-> C
    T -. "power reading" .-> S
```

- The POWCT output (NO, COM) is rated **2 A**: it drives the contactor coil only, **never the room**.
- Power the POWCT and coil from the Koten side, through a small fuse or breaker, so the POWCT stays online when the room is off.
- The existing house POWCT stays where it is: it measures PALECO. The rooms need **three more**.

**Option C, layout beside the house panel, all three rooms:**

```mermaid
flowchart LR
    subgraph HP["House panel (existing)"]
        R6["R6 · 40 A"]
        L6["L6 · 40 A"]
        L7["L7 · 40 A"]
    end
    subgraph DB["New DIN-rail box, beside it"]
        C1["Contactor + clamp"]
        C2["Contactor + clamp"]
        C3["Contactor + clamp"]
        P1["POWCT"] <-.-> C1
        P2["POWCT"] <-.-> C2
        P3["POWCT"] <-.-> C3
    end
    R6 --> C1 --> A["🛏️ Room box"]
    L6 --> C2 --> B["🛏️ Room box"]
    L7 --> C3 --> D["🛏️ Room box"]
```

Solid = room power through a short conduit. Dashed = on/off signal and power reading. The wires that now go from L6, L7 and R6 to the rooms are rerouted through the new box.

**Option A, all three rooms:**

```mermaid
flowchart TB
    M["100 A main<br/>(house panel)"] --> L6["L6 · Koten 40 A"] & L7["L7 · Koten 40 A"] & R6["R6 · Koten 40 A"]
    subgraph NEW["New DIN-rail box"]
        S1["Smart breaker 63 A<br/>limit 32–40 A"]
        S2["Smart breaker 63 A<br/>limit 32–40 A"]
        S3["Smart breaker 63 A<br/>limit 32–40 A"]
    end
    L6 --> S1 --> B1["🛏️ Room box"]
    L7 --> S2 --> B2["🛏️ Room box"]
    R6 --> S3 --> B3["🛏️ Room box"]
```

**Option B, one room** (dashed = control signal only):

```mermaid
flowchart LR
    P["📱 Phone /<br/>Home Assistant"] -.-> S["Sonoff 4CH R3<br/>one unit, three rooms"]
    S -.-> C
    K["Koten 40 A"] --> C["Contactor<br/>63 A, 2-pole"] --> B["🛏️ Room box"]
```

- **Why the Koten stays:** smart breakers clip to a DIN rail and do not fit this bolt-on panel. The Koten also protects the wires if the electronics fail, and gives a manual OFF for repairs.
- Set the current limit to 40 A or lower, overvoltage above the normal 237 V (about 260 V), and automatic reclosing off.
- Turn rooms back on one at a time. Never switch one on remotely while someone may be working on it: turn the Koten breaker OFF for repairs.

- **All three water heaters at once would be about 10,500 W**, close to the inverter's 12,000 W before anything else is on. Avoid using them together.
- The Sonoff switches considered are 20 A or 32 A: never directly behind a 40 A breaker.
- [ ] Water heaters: electrician confirms proper **grounding** and **30 mA shock protection**. Do this first.
- [ ] Record each heater's watts, the breakers in each room box, and free space.
- [ ] Check whether 230 V is line-to-neutral or line-to-line.

## What feeds what

```mermaid
flowchart TB
    W["⚪ White cables"] --> M["100 A main breaker"]
    M --> B["Copper bars"] --> C["13 branch breakers"] --> H["🏠 House circuits"]
    W2["⚪ Other white cables"] --- J["⬛ Two black-taped joints<br/>PALECO supply<br/>❓ needs inspection"]
    J --- Y["🟡 Thick yellow cables"]
    J -. "to the grid post" .- P["⚡ PALECO grid post"]
    CT["📟 POWCT clamp"] -. "around one cable" .-> Y
```

The clamped yellow cable carries **PALECO** power. The two black-taped joints are on the **PALECO wires going to the grid post** (confirmed by Kevin, 2026-12-30). The other cables still need tracing.

## Which side is the POWCT measuring?

**The PALECO side**, confirmed by a [switch-off test on 2026-12-30](../changelog/2026-12-30-paleco-input-test.md). It shows power bought from PALECO, not what the house uses.

- Its **voltage** reading follows the house supply, so it does not show a brownout.
- The clamp is on the PALECO wire before the solar box, so it should also see PALECO power when the transfer switch bypasses the inverter. **Not tested yet.** Idea for the bypass alert: POWCT power is high while the inverter's grid input is near zero.

## Solar panel box

Seen in photos on 2026-12-30:

| Device | Label | Details |
|---|---|---|
| FEEO FE-125 breaker, D100 | **Paleco / Grid** | PALECO to the transfer switch backup side (R). Keep ON |
| FEEO FE-125 breaker, D100 | **Paleco Input** | PALECO to the inverter. ON |
| FEEO FE-125 breaker, D100 | **Solar Output** | ON |
| FEEO green DC breakers (2) | **Solar Panel** | Roof panels |
| FEEO surge protectors | FSP-A40 (AC), FSP-D40 (solar) | Those readable show green windows |
| FANHEY FHM1-125/2P transfer switch (ATS), 125 A | Left side (N) = **Solar** | Right side (R) = PALECO backup, through Paleco / Grid |

**ATS lights:** *Un* = solar side has power, *Non* = house is on solar, *Ur* = other side has power, *Ron* = house is on the other side. In the photos: Un, Non and Ur lit; Ron off, so the house was on **solar**.

## How the transfer switch is wired (unofficial)

> ### 💬 In plain words
> The transfer switch chooses **one** power source for the house: the inverter, or PALECO as backup. When it changes over, expect the lights to go out for a few seconds.

**Not the maker's diagram.** Drawn from photos, the breaker tests and similar switches. Do not wire from it.

```mermaid
flowchart TB
    SO["Solar Output breaker<br/>(from inverter)"] --> N["N side, top terminals<br/>in use: Un, Non lit"]
    PG["Paleco / Grid breaker"] -.-> R["R side, top terminals<br/>standby: Ur lit"]
    N --> L["Bottom terminals, joined<br/>one shared load output"]
    R -.-> L
    L --> M["100 A main, house panel"]
```

- Model: FANHEY **FHM1-125/2P C2**, PC class, 125 A.
- One [seller](https://nhuttran.vn/ats-1-phase-2p-220v-125a-chuyen-cham-fanhey-fhm1-1252p-4508.html) lists a changeover time of about 3 to 5 seconds. The CCTV recorder and router may restart without a UPS.
- PC-class switches have no overload or short-circuit trip. The breakers ahead of it do that job.
- The green 6-screw terminal on top has no wires. It may carry signals such as *Un*, *Ur* and *Non*. **Treat it as live 230 V** until the maker's diagram is found.
- [ ] Find the maker's wiring diagram (leaflet, side label, installer or seller).
- [ ] Look at the Auto / Manual slider and record its position. Do not move it.

## Likely wire route between the two boxes

Worked out from photos on 2026-12-30. **Confirmed: the pipe route, and PALECO → taped joints → solar box. ❓ The rest is not: an electrician must trace it.**

```mermaid
flowchart LR
    P["⚡ PALECO<br/>meter / post"] -- "yellow" --> J["⬛ Taped joints<br/>(house panel)"]
    J -- "2 white wires<br/>orange pipe" --> G["Paleco / Grid breaker<br/>(solar box)"]
    J -- "same white wires" --> PI["Paleco Input<br/>breaker"] --> INV["🔲 Inverter"]
    INV --> SO["Solar Output<br/>breaker"] --> ATS["Transfer switch"]
    G -- "backup path" --> ATS
    ATS -- "2 white wires<br/>orange pipe" --> M["100 A main<br/>(house panel)"] --> H["🏠 House"]
```

- ✅ The **orange pipe** runs from the **house panel to the solar box** (confirmed by Kevin, 2026-12-30). It drops through the **white duct** behind the inverter.
- Thick **white wires** appear in both boxes, which fits this route.
- ✅ The **black-taped joints** connect the PALECO wires to the wires in the orange pipe going to the solar box (confirmed by Kevin, 2026-12-30). They come **before** the Paleco / Grid breaker, so **turning that breaker OFF does not make them safe**.
- ✅ **Paleco / Grid** and **Paleco Input** are **separate paths** ([tested 2026-12-30](../changelog/2026-12-30-paleco-grid-test.md)). Paleco / Grid feeds only the transfer switch backup side; Paleco Input feeds the inverter. Turning off one leaves the other live.
- **Black cables** leave the top of the duct toward the outside. What they are is not known ❓
- No breaker or switch near the PALECO meter has been found yet.

## Electrician checklist

> ⚠️ **Isolate both PALECO and the inverter/battery, then test for voltage, before touching anything.** Switching off the 100 A main alone is **not enough**: its top (LINE) terminals stay live, and the yellow cables may be fed separately.

> ⚡ **The taped joints are on the PALECO supply.** Treat them as live even with every breaker in the house and solar panels OFF. Power must be cut **before** the joints: at a disconnect on the PALECO side if there is one, or by PALECO.

- [ ] **Before the visit:** find out where the PALECO supply can be switched off (breaker at the meter or post?).
- [ ] **First:** open and inspect both black-taped joints. Confirm properly rated, tight connectors; replace if not.
- [ ] Check the tightness of the main breaker terminals and the bare copper showing above them.
- [ ] Reseat the leaning black divider between the main terminals.
- [ ] Trace the green wire on **R1**. Green is normally for ground only; re-mark it if it is a live wire.
- [ ] Trace and label the yellow and white cables ("PALECO in", "Inverter out").
- [ ] Confirm L5, R4 and R5 are spares.
- [ ] Record the rating and circuit of every breaker, and check each rating against its wire size.
- [ ] Solar panel box: check bare copper and doubled-up wires at the Paleco / Grid and Paleco Input terminals, and the taped wire at Solar Output.
- [ ] Secure the loose POWCT away from live parts.
- [ ] Clean out dust and cover any open slot in the inside cover.
- [ ] Ask about ground-fault protection for wet areas and outlets.

**Replacing a breaker:** match the brand/panel type, bolt-on mounting, poles, amps and kAIC. Never go up in amps without checking the wire size.
