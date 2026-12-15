# EP047 — F1: Why Defenders Cover the Inside · storyboard.md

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
| CA | TA | Car A: defending (blue) | 40 | 36 |
| CB | TB | Car B: attacking (orange) | 30 | 36 |

Teams: TA = Car A team (generic) (#2F6BFF); TB = Car B team (generic) (#FF7A1A)
Initial state: {"positions": "players[].initial_position"}

## S1 · Hook: off the line · 00.00–03.50 s

**Camera:** schematic_topdown, target (60,50), FOV 0°, static.

**Initial state (key actors):** CA (40,36); CB (30,36)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | CA | — | — | 3.3 |  |

**Overlays:**
- label_chip_question (CA, 00.60–03.50) → EN: **ON PURPOSE?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · F1 DEFENDING**

**VO EN:** He leaves the racing line on purpose. Why?  

**Transition:** cut.  **Audio/SFX:** 0.0 s minimal electronic pulse; 3.2 s short riser 0.3 s

## S2 · Setup: right-hand corner · 03.50–07.00 s

**Camera:** schematic_topdown, target (60,50), FOV 0°, static.

**Initial state (key actors):** CA (40,36); CB (30,36)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | CB | — | — | 3.0 |  |

**Overlays:**
- corner_inside_marker ((84,48), 03.90–07.00) → EN: **INSIDE**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · F1 DEFENDING**

**VO EN:** A right-hand corner. The car behind is close.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Racing line · 07.00–14.00 s

**Camera:** schematic_topdown, target (60,50), FOV 0°, static.

**Initial state (key actors):** CA (40,36); CB (30,36)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | racing_line | CA | — | (40,36) → (72,36) | 1.6 |  |
| 07.20 | slipstream | CB | — | (30,36) → (66,36) | 1.0 |  |
| 08.20 | dive_inside | CB | — | (66,36) → (76,46) | 0.8 |  |
| 08.80 | turn_in | CA | — | (72,36) → (84,46) | 0.6 |  |
| 09.00 | apex_inside | CB | — | (76,46) → (86,56) | 0.6 |  |
| 09.70 | freeze_frame | None | — | — | 4.3 | CB ahead at the apex. |

**Overlays:**
- racing_line_red (CB path, 08.20–14.00)
- red_x_icon_and_ring (CA, 09.70–14.00) → EN: **PASSED**
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · RACING LINE**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · F1 DEFENDING**

**VO EN:** He stays on the racing line. The car behind dives up the inside under braking.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.2 s engine downshift; 9.7 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** schematic_topdown, target (60,50), FOV 0°, ease back to the setup framing.

**Initial state (key actors):** CA (84,46); CB (86,56)

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · F1 DEFENDING**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · One move inside · 16.00–23.50 s

**Camera:** schematic_topdown, target (60,50), FOV 0°, static.

**Initial state (key actors):** CA (40,36); CB (30,36)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | one_move_to_inside | CA | — | (40,36) → (60,45) | 1.0 |  |
| 16.20 | slipstream | CB | — | (30,36) → (66,36) | 1.0 |  |
| 17.20 | brake_on_inside | CA | — | (60,45) → (80,46) | 0.8 |  |
| 17.20 | go_outside | CB | — | (66,36) → (80,34) | 0.8 |  |
| 18.00 | apex | CA | — | (80,46) → (86,54) | 0.6 |  |
| 18.00 | long_way_round | CB | — | (80,34) → (92,50) | 0.6 |  |
| 18.70 | freeze_frame | None | — | — | 4.8 | CA still ahead. |

**Overlays:**
- move_chip_white (CA, 16.20–17.20) → EN: **ONE MOVE**
- racing_line_orange (CB path, 17.20–23.50) → EN: **LONG WAY**
- label_chip_green_check (CA, 18.70–23.50) → EN: **STILL AHEAD**
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · COVER**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · F1 DEFENDING**

**VO EN:** Now he makes one move to the inside before braking. The attacker has to go round the outside, and stays behind.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.2 s engine downshift; 18.7 s freeze click

## S6 · Why: the long way round · 23.50–29.50 s

**Camera:** schematic_topdown, target (60,50), FOV 0°, slow 6-degree orbit.

**Initial state (key actors):** CA (86,54); CB (92,50). Freeze of master time 18.6 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | CA | — | — | 5.5 |  |

**Overlays:**
- racing_line_orange (CB path, 23.70–29.50) → EN: **LONGER**
- source_chip_small (screen, 25.10–29.50) → EN: **F1 Driving Standards**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · F1 DEFENDING**

**VO EN:** The outside is longer. He gives up some exit speed, but keeps the place. And only one move.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + music ducks -12 dB

## S7 · Rule card + CTA · 29.50–34.50 s

**Camera:** schematic_topdown, target (60,50), FOV 0°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** CA (86,54); CB (92,50). Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–34.50) → EN: **DEFENDING**
- rule_line_1 (screen, 30.00–34.50) → EN: **One move, before braking**
- rule_line_2 (screen, 30.80–34.50) → EN: **Make him go the long way**
- cta_chip (screen, 32.30–34.50) → EN: **Cover the inside or keep the racing line?**
- section_chip_top_left_2 (screen, 29.50–34.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–34.50) → EN: **SPORT IQ · F1 DEFENDING**

**VO EN:** Cover the inside with one move. Inside or racing line?  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
