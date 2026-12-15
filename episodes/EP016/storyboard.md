# EP016 — F1 2026: Why the Attack Starts a Lap Earlier · storyboard.md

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
| CA | TA | Car A: the chasing car (blue) | 18 | 70 |
| CB | TB | Car B: the car ahead (orange) | 26 | 70 |

Teams: TA = Car A team (generic) (#2F6BFF); TB = Car B team (generic) (#FF7A1A)
Initial state: {"positions": "players[].initial_position"}

## S1 · Hook: no DRS · 00.00–03.50 s

**Camera:** schematic_topdown, target (50,55), FOV 0°, static.

**Initial state (key actors):** CA (18,70); CB (26,70)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | CA | — | — | 3.3 |  |

**Overlays:**
- crossed_icon (screen, 00.40–03.50) → EN: **DRS**
- label_chip_question (CA, 01.00–03.50) → EN: **ATTACK HOW?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **NO DRS?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · F1 OVERTAKE MODE**

**VO EN:** No DRS anymore. So how does the car behind attack?  

**Transition:** cut.  **Audio/SFX:** 0.0 s minimal electronic pulse; 3.2 s short riser 0.3 s

## S2 · Setup: the detection point · 03.50–07.50 s

**Camera:** schematic_topdown, target (50,55), FOV 0°, static.

**Initial state (key actors):** CA (18,70); CB (26,70)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | CA | — | — | 3.5 |  |

**Overlays:**
- detection_line_marker (x 30 line, 04.10–07.50) → EN: **DETECTION POINT**
- gap_chip (CA-CB, 04.70–07.50) → EN: **GAP: ? s**
- section_chip_top_left_2 (screen, 03.50–07.50) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.50) → EN: **SPORT IQ · F1 OVERTAKE MODE**

**VO EN:** Car A chases car B. Watch the line before the straight.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · More than one second · 07.50–14.50 s

**Camera:** schematic_topdown, target (50,55), FOV 0°, static.

**Initial state (key actors):** CA (18,70); CB (26,70)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.70 | drive | CB | — | (26,70) → (78,70) | 3.0 |  |
| 07.70 | drive | CA | — | (18,70) → (64,70) | 3.0 |  |
| 10.90 | freeze_frame | None | — | — | 3.6 | Freeze on the straight, gap unchanged. |

**Overlays:**
- gap_chip_red (CA-CB at detection, 08.50–14.50) → EN: **GAP 1.2 s · ILLUSTRATIVE**
- red_x_icon_and_ring (CA, 10.90–14.50) → EN: **NO OVERTAKE MODE**
- section_chip_top_left_2 (screen, 07.50–14.50) → EN: **A · TOO FAR**
- brand_chip_top_left (screen, 07.50–14.50) → EN: **SPORT IQ · F1 OVERTAKE MODE**

**VO EN:** He crosses the line more than a second behind. No extra energy next lap. He's stuck.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.5 s timing beep (low); 10.9 s freeze click + short negative tone

## S4 · Reset: same chase · 14.50–16.50 s

**Camera:** schematic_topdown, target (50,55), FOV 0°, ease back to the setup framing.

**Initial state (key actors):** CA (64,70); CB (78,70)

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME CHASE**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **SPORT IQ · F1 OVERTAKE MODE**

**VO EN:** Same chase.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Within one second · 16.50–25.00 s

**Camera:** schematic_topdown, target (50,55), FOV 0°, static.

**Initial state (key actors):** CA (18,70); CB (26,70)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.70 | drive | CB | — | (26,70) → (78,70) | 3.0 |  |
| 16.70 | drive_push | CA | — | (18,70) → (72,70) | 3.0 | Better exit from the final corners; closes the gap before the line. |
| 20.10 | drive_next_lap | CB | — | (78,70) → (90,70) | 1.6 | NEXT LAP (schematic jump shown with a chip). |
| 20.10 | attack_with_overtake_mode | CA | — | (72,70) → (90,64) | 1.6 | Pulls alongside. |
| 21.90 | freeze_frame | None | — | — | 3.1 | Freeze side by side. Overtake not completed. |

**Overlays:**
- gap_chip_green (CA-CB at detection, 17.50–25.00) → EN: **GAP 0.9 s · ILLUSTRATIVE**
- next_lap_chip (screen, 19.90–25.00) → EN: **NEXT LAP**
- energy_glow_blue (CA, 20.10–25.00) → EN: **OVERTAKE MODE**
- section_chip_top_left_2 (screen, 16.50–25.00) → EN: **B · WITHIN 1 s**
- brand_chip_top_left (screen, 16.50–25.00) → EN: **SPORT IQ · F1 OVERTAKE MODE**

**VO EN:** Now he pushes through the last corners and crosses within one second. Next lap: extra electrical energy. Now he can attack.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 17.5 s timing beep (high); 20.1 s electric whine rising; 21.9 s freeze click

## S6 · Why: earned a lap earlier · 25.00–31.00 s

**Camera:** schematic_topdown, target (50,55), FOV 0°, slow 6-degree orbit.

**Initial state (key actors):** CA (32.4,70.0); CB (39.87,70.0). Freeze of master time 17.5 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 25.20 | highlight | CA | — | — | 5.5 | Detection line pulses. |

**Overlays:**
- detection_line_marker (x 30 line, 25.20–31.00) → EN: **WITHIN 1 s HERE**
- info_chip (screen, 26.40–31.00) → EN: **= EXTRA ENERGY NEXT LAP**
- source_chip_small (screen, 27.40–31.00) → EN: **Source: F1 2026 beginner's guide**
- section_chip_top_left_2 (screen, 25.00–31.00) → EN: **WHY**
- brand_chip_top_left (screen, 25.00–31.00) → EN: **SPORT IQ · F1 OVERTAKE MODE**

**VO EN:** The pass is earned a lap earlier, at one point on the track. The fight starts before the straight.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 25.0 s freeze click + music ducks -12 dB

## S7 · Rule card + CTA · 31.00–36.00 s

**Camera:** schematic_topdown, target (50,55), FOV 0°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** CA (90,64); CB (90,70). Freeze of master time 25.0 s.

**Overlays:**
- title_card (screen, 31.10–36.00) → EN: **OVERTAKE MODE**
- rule_line_1 (screen, 31.50–36.00) → EN: **Within 1 s at the detection point**
- rule_line_2 (screen, 32.30–36.00) → EN: **Extra energy for the next lap**
- cta_chip (screen, 33.80–36.00) → EN: **Where would you attack: the straight or the braking zone?**
- section_chip_top_left_2 (screen, 31.00–36.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 31.00–36.00) → EN: **SPORT IQ · F1 OVERTAKE MODE**

**VO EN:** Within one second at the line, attack next lap. Where would you attack?  

**Transition:** end.  **Audio/SFX:** 31.5 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
