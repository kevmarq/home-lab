# 2026-12-22 — Automations tab and "automation ran" messages

> ### 💬 In plain words
> The Home Assistant **Overview** page has a new **robot icon** tab. It lists everything the house does by itself, whether it is on, and when it last ran. Kevin's phone also gets a short message when a light or TV automation runs.

```mermaid
flowchart LR
    A["An automation runs"] --> B{"Energy or<br/>Appliance?"}
    B -->|Yes| C["No extra message<br/>(it sends its own alert)"]
    B -->|No| D["Phone message:<br/>name and time"]
```

## Automations tab

- Overview → robot icon (`/lovelace/automations`).
- One text card that lists every automation, grouped by the word before the colon in its name. New automations appear by themselves.
- View only. To change an automation, use Settings → Automations & scenes.
- No new sensors or add-ons. The list refreshes only when an automation changes.

## Phone message

- Automation: **System: notify when an automation runs**.
- Skips names starting with `Energy:`, `Appliance:` (they send their own alerts) and `System:` (so it cannot trigger itself).
- The message means the automation started, not that every device responded.

**Naming rule:** start each automation name with its group, for example `Lights: evening on`.

## How to undo

- Overview → pencil icon → Automations tab → delete the tab.
- Turn off or delete "System: notify when an automation runs".
