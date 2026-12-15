# EP041 — F1: Why Everyone Pits Under the Safety Car · storyboard.md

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
| CA | TA | Car A: the car that pits (blue) | 25 | 70 |
| CB | TB | Car B: stays out (orange) | 15 | 70 |

Teams: TA = Car A team (generic) (#2F6BFF); TB = Car B team (generic) (#FF7A1A)
Initial state: {"positions": "players[].initial_position"}

## S1 · Hook: everyone pits · 00.00–03.50 s

**Camera:** schematic_topdown, target (50,70), FOV 0°, static.

**Initial state (key actors):** CA (25,70); CB (15,70)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | CA | — | — | 3.3 |  |

**Overlays:**
- flag_chip_yellow (screen, 00.60–03.50) → EN: **SAFETY CAR**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · F1 SAFETY CAR**

**VO EN:** Safety car out. Why does everyone dive into the pits?  

**Transition:** cut.  **Audio/SFX:** 0.0 s minimal electronic pulse; 3.2 s short riser 0.3 s

## S2 · Setup: pit lane · 03.50–07.00 s

**Camera:** schematic_topdown, target (50,70), FOV 0°, static.

**Initial state (key actors):** CA (25,70); CB (15,70)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | CA | — | — | 3.0 |  |

**Overlays:**
- pit_lane_highlight (y 80, 03.50–07.00) → EN: **PIT LANE**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · F1 SAFETY CAR**

**VO EN:** The pit lane has a speed limit. Stops cost time.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Green flag · 07.00–14.50 s

**Camera:** schematic_topdown, target (50,70), FOV 0°, static.

**Initial state (key actors):** CA (25,70); CB (15,70)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | pit_entry | CA | — | (25,70) → (30,80) | 0.4 |  |
| 07.20 | race_speed | CB | — | (15,70) → (95,70) | 3.2 |  |
| 07.60 | pit_lane_limit | CA | — | (30,80) → (50,80) | 1.2 |  |
| 08.80 | pit_stop | CA | — | — | 0.6 |  |
| 09.40 | pit_lane_limit | CA | — | (50,80) → (75,80) | 1.4 |  |
| 10.80 | pit_exit | CA | — | (75,80) → (80,70) | 0.4 |  |
| 11.30 | freeze_frame | None | — | — | 3.2 | CA rejoins far behind CB. |

**Overlays:**
- time_lost_bar_red (screen, 07.20–14.50) → EN: **TIME LOST · ILLUSTRATIVE**
- red_x_icon_and_ring (CA, 11.30–14.50) → EN: **FAR BEHIND**
- section_chip_top_left_2 (screen, 07.00–14.50) → EN: **A · GREEN FLAG**
- brand_chip_top_left (screen, 07.00–14.50) → EN: **SPORT IQ · F1 SAFETY CAR**

**VO EN:** Under green flag, he crawls down the pit lane while his rival races. He rejoins far behind.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.8 s air guns; 11.3 s freeze click + short negative tone

## S4 · Reset: same start · 14.50–16.50 s

**Camera:** schematic_topdown, target (50,70), FOV 0°, ease back to the setup framing.

**Initial state (key actors):** CA (80,70); CB (95,70)

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.50–16.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 14.50–16.50) → EN: **RESET**
- brand_chip_top_left (screen, 14.50–16.50) → EN: **SPORT IQ · F1 SAFETY CAR**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.5 s rewind whoosh (original/licensed)

## S5 · B · Safety car · 16.50–24.50 s

**Camera:** schematic_topdown, target (50,70), FOV 0°, static.

**Initial state (key actors):** CA (25,70); CB (15,70)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.70 | pit_entry | CA | — | (25,70) → (30,80) | 0.4 |  |
| 16.70 | safety_car_speed | CB | — | (15,70) → (72,70) | 4.0 |  |
| 17.10 | pit_lane_limit | CA | — | (30,80) → (50,80) | 1.2 |  |
| 18.30 | pit_stop | CA | — | — | 0.6 |  |
| 18.90 | pit_lane_limit | CA | — | (50,80) → (75,80) | 1.4 |  |
| 20.30 | pit_exit | CA | — | (75,80) → (80,70) | 0.4 |  |
| 20.80 | freeze_frame | None | — | — | 3.7 | CA rejoins just ahead of CB (illustrative case). |

**Overlays:**
- flag_chip_yellow (screen, 16.50–24.50) → EN: **SAFETY CAR**
- time_lost_bar_green (screen, 16.70–24.50) → EN: **TIME LOST · ILLUSTRATIVE**
- label_chip_green_check (CA, 20.80–24.50) → EN: **STILL AHEAD**
- section_chip_top_left_2 (screen, 16.50–24.50) → EN: **B · SAFETY CAR**
- brand_chip_top_left (screen, 16.50–24.50) → EN: **SPORT IQ · F1 SAFETY CAR**

**VO EN:** Under the safety car, everyone else is slow too. Same stop, much less lost, and here he rejoins ahead.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 18.3 s air guns; 20.8 s freeze click

## S6 · Why: relative time · 24.50–30.50 s

**Camera:** schematic_topdown, target (50,70), FOV 0°, slow 6-degree orbit.

**Initial state (key actors):** CA (80,70); CB (72,70). Freeze of master time 20.7 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 24.70 | highlight | CB | — | — | 5.5 |  |

**Overlays:**
- two_bars_compare (screen, 24.70–30.50) → EN: **GREEN vs SAFETY CAR · ILLUSTRATIVE**
- section_chip_top_left_2 (screen, 24.50–30.50) → EN: **WHY**
- brand_chip_top_left (screen, 24.50–30.50) → EN: **SPORT IQ · F1 SAFETY CAR**

**VO EN:** The stop takes the same time. What changes is how far everyone else goes meanwhile.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 24.5 s freeze click + music ducks -12 dB

## S7 · Rule card + CTA · 30.50–35.50 s

**Camera:** schematic_topdown, target (50,70), FOV 0°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** CA (80,70); CB (72,70). Freeze of master time 24.5 s.

**Overlays:**
- title_card (screen, 30.60–35.50) → EN: **SAFETY CAR STOP**
- rule_line_1 (screen, 31.00–35.50) → EN: **Same time in the pit lane**
- rule_line_2 (screen, 31.80–35.50) → EN: **Rivals slow = smaller loss**
- cta_chip (screen, 33.30–35.50) → EN: **Pit or stay out: what would you call?**
- section_chip_top_left_2 (screen, 30.50–35.50) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 30.50–35.50) → EN: **SPORT IQ · F1 SAFETY CAR**

**VO EN:** A stop costs less when everyone else is slow. Pit or stay out?  

**Transition:** end.  **Audio/SFX:** 31.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
