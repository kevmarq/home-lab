# Electrical — Main House Panel

> ### 💬 In plain words
> This is the metal box with all the **circuit breakers** (safety switches). Each breaker protects one part of the house and turns itself off if there is a problem.
>
> **Keep the inside cover on. Never put your hand or any object inside.** Some parts stay live **even when the big 100 A breaker is OFF**.

This page was written from photos taken on 2026-12-30. Nothing was opened, tested or measured. Items marked ❓ still need checking.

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
| **L6** | ❓ | Black | ON | | **R6** | 40 A ❓ | Black | ON |
| **L7** | ❓ | Black | ON | | — | — | Empty slot | — |

## What feeds what

```mermaid
flowchart TB
    W["⚪ White cables"] --> M["100 A main breaker"]
    M --> B["Copper bars"] --> C["13 branch breakers"] --> H["🏠 House circuits"]
    W2["⚪ Other white cables"] --- J["⬛ Two black-taped joints<br/>❓ needs inspection"]
    J --- Y["🟡 Thick yellow cables"]
    CT["📟 POWCT clamp"] -. "around one cable" .-> Y
```

Not yet known: which cables carry **PALECO** power and which carry the **inverter output**.

## Which side is the POWCT measuring?

This can be checked in Home Assistant, **without opening the panel**. Compare the POWCT power with the inverter's grid and load readings at the same moment.

```mermaid
flowchart TD
    A["Use plenty of power (aircon on)<br/>while solar or battery supplies the house"] --> B{"POWCT reading?"}
    B -- "Near zero" --> C["PALECO side<br/>✅ measures grid use"]
    B -- "About the same as house load" --> D["Inverter output side<br/>⚠️ measures the house, not PALECO"]
    B -- "Something else" --> X["Write down the readings<br/>and trace the cable"]
    C --> E["Check again while the inverter uses PALECO:<br/>POWCT should roughly match grid input"]
```

- Inverter load: `sensor.srne_hesp_12kw_inverter_load_l3_power`
- The Energy dashboard takes grid import from the inverter, not the POWCT, so this test does not change it.

## Electrician checklist

> ⚠️ **Isolate both PALECO and the inverter/battery, then test for voltage, before touching anything.** Switching off the 100 A main alone is **not enough**: its top (LINE) terminals stay live, and the yellow cables may be fed separately.

- [ ] **First:** open and inspect both black-taped joints. Confirm properly rated, tight connectors; replace if not.
- [ ] Check the tightness of the main breaker terminals and the bare copper showing above them.
- [ ] Reseat the leaning black divider between the main terminals.
- [ ] Trace the green wire on **R1**. Green is normally for ground only; re-mark it if it is a live wire.
- [ ] Trace and label the yellow and white cables ("PALECO in", "Inverter out").
- [ ] Confirm L5, R4 and R5 are spares.
- [ ] Record the rating and circuit of every breaker, and check each rating against its wire size.
- [ ] Secure the loose POWCT away from live parts.
- [ ] Clean out dust and cover any open slot in the inside cover.
- [ ] Ask about ground-fault protection for wet areas and outlets.

**Replacing a breaker:** match the brand/panel type, bolt-on mounting, poles, amps and kAIC. Never go up in amps without checking the wire size.
