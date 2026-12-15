# EP029 — Why F1 Drivers Turn In Late · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 on a SCHEMATIC map (not to scale, not a real circuit); x: 0 = left edge of the map, 100 = right edge; y: 0 = top edge of the map, 100 = bottom edge (map occupies the top 55% of the frame)

```json
{
 "units": "normalized 0-100 on a SCHEMATIC map (not to scale, not a real circuit)",
 "x": "0 = left edge of the map, 100 = right edge",
 "y": "0 = top edge of the map, 100 = bottom edge (map occupies the top 55% of the frame)"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| CA | TA | The car | 20 | 80 |

Teams: TA = Car A team (generic) (#2F6BFF); TB = Car B team (generic) (#FF7A1A)
Initial state: {"positions": "players[].initial_position"}

## S1 · Hook: slower in, faster out · 00.00–03.50 s

**Camera:** schematic_topdown, target (50,50), FOV 0°, static.

**Initial state (key actors):** CA (20,80)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | CA | — | — | 3.3 |  |

**Overlays:**
- label_chip_question (CA, 00.60–03.50) → EN: **SLOWER = FASTER?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **HOW?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · F1 LATE APEX**

**VO EN:** He's slower into the corner. And faster down the straight.  

**Transition:** cut.  **Audio/SFX:** 0.0 s minimal electronic pulse; 3.2 s short riser 0.3 s

## S2 · Setup: corner, then straight · 03.50–07.50 s

**Camera:** schematic_topdown, target (50,50), FOV 0°, static.

**Initial state (key actors):** CA (20,80)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | CA | — | — | 3.5 |  |

**Overlays:**
- track_highlight (y 25, x 25-95, 03.90–07.50) → EN: **LONG STRAIGHT**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **SPORT IQ · F1 LATE APEX**

**VO EN:** A right-hand corner, then the longest straight on the lap.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Early apex · 07.50–14.50 s

**Camera:** schematic_topdown, target (50,50), FOV 0°, static.

**Initial state (key actors):** CA (20,80)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | brake | CA | — | (20,80) → (20,52) | 0.8 |  |
| 08.50 | early_apex | CA | — | (20,52) → (24,34) | 0.6 |  |
| 09.10 | run_wide_lift | CA | — | (24,34) → (34,17) | 0.7 |  |
| 09.80 | straight_late_power | CA | — | (34,17) → (66,20) | 1.4 |  |
| 11.20 | freeze_frame | None | — | — | 3.3 | Freeze on the straight. |

**Overlays:**
- racing_line_red (CA path, 08.50–14.50)
- throttle_chip_red (CA, 09.10–10.50) → EN: **LIFT**
- position_marker_red (CA, 11.20–14.50) → EN: **HERE**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · EARLY**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **SPORT IQ · F1 LATE APEX**

**VO EN:** Early turn-in, early apex. He runs wide on the exit and has to wait for full power.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.7 s engine downshift; 9.1 s engine lift; 11.2 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** schematic_topdown, target (50,50), FOV 0°, ease back to the setup framing.

**Initial state (key actors):** CA (66,20)

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **SPORT IQ · F1 LATE APEX**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Late apex · 16.50–24.00 s

**Camera:** schematic_topdown, target (50,50), FOV 0°, static.

**Initial state (key actors):** CA (20,80)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.70 | brake_straight | CA | — | (20,80) → (19,44) | 0.9 |  |
| 17.60 | late_apex | CA | — | (19,44) → (26,30) | 0.6 |  |
| 18.20 | exit_full_power | CA | — | (26,30) → (36,26) | 0.5 |  |
| 18.70 | straight_full_power | CA | — | (36,26) → (80,25) | 1.5 |  |
| 20.20 | freeze_frame | None | — | — | 3.8 | Freeze on the straight, further ahead than in A. |

**Overlays:**
- racing_line_green (CA path, 17.60–24.00)
- throttle_chip_green (CA, 18.20–20.00) → EN: **FULL POWER**
- position_marker_green (CA, 20.20–24.00) → EN: **FURTHER**
- section_chip_top_left_2 (screen, 16.50–24.00) → EN: **B · LATE**
- brand_chip_top_left (screen, 16.50–24.00) → EN: **SPORT IQ · F1 LATE APEX**

**VO EN:** Now he brakes straight, turns in later, and clips a late apex. Straighter exit, full power sooner.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.7 s engine downshift; 18.2 s engine full throttle; 20.2 s freeze click

## S6 · Why: the exit wins the straight · 24.00–30.00 s

**Camera:** schematic_topdown, target (50,50), FOV 0°, slow 6-degree orbit.

**Initial state (key actors):** CA (80,25). Freeze of master time 20.2 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.20 | highlight | CA | — | — | 5.5 | Ghost of A behind the real car. |

**Overlays:**
- gap_bracket_green (ghost CA - CA, 24.20–30.00) → EN: **SAME TIME, FURTHER AHEAD**
- section_chip_top_left_2 (screen, 24.00–30.00) → EN: **WHY**
- brand_chip_top_left (screen, 24.00–30.00) → EN: **SPORT IQ · F1 LATE APEX**

**VO EN:** A better exit gains speed all the way down the straight. That's why the exit matters more.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.0 s freeze click + music ducks -12 dB

## S7 · Rule card + CTA · 30.00–35.00 s

**Camera:** schematic_topdown, target (50,50), FOV 0°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** CA (80,25). Freeze of master time 24.0 s.

**Overlays:**
- title_card (screen, 30.10–35.00) → EN: **THE LATE APEX**
- rule_line_1 (screen, 30.50–35.00) → EN: **Brake straight, turn in later**
- rule_line_2 (screen, 31.30–35.00) → EN: **Straighter exit, full power sooner**
- cta_chip (screen, 32.80–35.00) → EN: **Early apex or late apex: which corner on your track?**
- section_chip_top_left_2 (screen, 30.00–35.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 30.00–35.00) → EN: **SPORT IQ · F1 LATE APEX**

**VO EN:** Before a straight, the exit matters most. Early or late apex?  

**Transition:** end.  **Audio/SFX:** 30.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
