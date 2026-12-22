# 2026-12-22 — Chest freezer turns back on after a power cut

> ### 💬 In plain words
> The smart plug of the **chest freezer** was set to **stay off** when power came back after a power cut. The food could have spoiled without anyone noticing. Now the plug **turns the freezer back on by itself**.

**Status: done.** The freezer was not switched off during the change.

```mermaid
flowchart LR
    A["Power goes out"] --> B["Power comes back"]
    B --> C["Before: plug stayed OFF"]
    B --> D["Now: plug turns ON<br/>freezer runs again"]
```

| Item | Value |
|---|---|
| Plug | Sonoff S31, "refrigerator chest" |
| Setting | `select.sonoff_1002162836_startup` |
| Before / after | `off` → `on` |
| Check | The plug reported the new setting. It was on and using about 64 W. |

- Not tested with a real power cut.
- The main refrigerator plug was already set to turn back on.
- To undo: set `select.sonoff_1002162836_startup` back to `off`.
