# EP006 — The Undercut: Pass Without Overtaking on Track · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** Schematic circuit map, not to scale. Positions are on the track polyline in production.json → coordinate_system_detail.

```json
{
 "units": "normalized 0-100 on a SCHEMATIC circuit map (not to scale, not a real circuit)",
 "x": "0 = left edge of the map, 100 = right edge",
 "y": "0 = top edge of the map, 100 = bottom edge (map occupies the top 55% of the frame)",
 "track_polyline_clockwise_on_screen": [
  [
   15,
   80
  ],
  [
   85,
   80
  ],
  [
   92,
   70
  ],
  [
   92,
   30
  ],
  [
   85,
   20
  ],
  [
   25,
   20
  ],
  [
   15,
   28
  ],
  [
   12,
   60
  ],
  [
   15,
   80
  ]
 ],
 "direction": "cars run left-to-right along the bottom (main) straight y=80, up the right side, right-to-left along the top straight, down the left side",
 "pit_lane": "parallel to the main straight at y=90: entry (22,80)->(25,90), pit box (50,90), exit (75,90)->(84,80)",
 "timing": "map speeds are schematic and compressed; time gaps are carried ONLY by the timing panel (illustrative seconds)"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| CA | TA | Car A: the chasing car (undercuts) | 52 | 80 |
| CB | TB | Car B: the leading car | 60 | 80 |

Teams: TA = Car A team (generic) (#2F6BFF); TB = Car B team (generic) (#FF7A1A)
Initial state: {"cars": {"CA": {"x": 52, "y": 80, "tyres": "worn"}, "CB": {"x": 60, "y": 80, "tyres": "worn"}}, "gap_sec_illustrative": 1.5, "ball": null}

## S1 · Hook: both pit, the one behind ends up ahead · 00.00–03.50 s

**Camera:** top_down_map, target (50,55), FOV 0°, static.

**Initial state (key actors):** CA (52,80); CB (60,80)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.00 | drive | CB | — | (60,80) → (80,80) | 3.5 | Main straight, worn tyres. |
| 00.00 | drive | CA | — | (52,80) → (72,80) | 3.5 | Right behind CB, cannot get alongside. |

**Overlays:**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · F1 UNDERCUT**
- gap_chip (CA-CB, 00.30–03.50) → EN: **GAP 1.5 s**
- question_card_center (screen, 01.60–03.50) → EN: **BEHIND → AHEAD?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **THE QUESTION**

**VO EN:** Both cars pit. The one behind comes out ahead. How?  

**Transition:** cut.  **Audio/SFX:** 0.0 s engine pass-by (synthesised, generic; no real car sound); 3.2 s short riser

## S2 · Problem: stuck behind in dirty air · 03.50–09.00 s

**Camera:** top_down_map, target (50,55), FOV 0°, static.

**Initial state (key actors):** CA (72,80); CB (80,80)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.50 | drive | CB | — | (80,80) → (30,80) | 5.5 | Around the loop via the track polyline (right curve, top straight, hairpin, left curve). |
| 03.50 | drive | CA | — | (72,80) → (22,80) | 5.5 | Follows CB around the loop. |
| 06.00 | pass_attempt_fails | CA | — | — | 0.8 | At the top-left hairpin (~(18,28)) CA pulls out, cannot get alongside, tucks back in. Turbulent-air ripples drawn behind CB. |

**Overlays:**
- dirty_air_ripples (behind CB, 03.60–09.00) → EN: **DIRTY AIR**
- red_x_icon (CA, 06.00–07.00) → EN: **NO WAY PAST**
- gap_chip (CA-CB, 03.60–09.00) → EN: **GAP 1.5 s**
- section_chip_top_left_2 (screen, 03.50–09.00) → EN: **THE PROBLEM**
- brand_chip_top_left (screen, 03.50–09.00) → EN: **SPORT IQ · F1 UNDERCUT**

**VO EN:** Car A is quicker, but it's stuck behind. Passing on track isn't working.  

**Transition:** cut.  **Audio/SFX:** 6.0 s engine note lifts then backs off

## S3 · Undercut: Car A pits first · 09.00–15.00 s

**Camera:** top_down_map, target (50,55), FOV 0°, static.

**Initial state (key actors):** CA (22,80); CB (30,80)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 09.00 | pit_entry | CA | — | (22,80) → (25,90) | 0.8 | Leaves the racing line into the pit lane (pit-lane speed limit applies). |
| 09.00 | drive | CB | — | (30,80) → (50,20) | 6.0 | CB stays out on worn tyres; now well ahead on the map because CA lost the pit time. |
| 09.80 | pit_lane | CA | — | (25,90) → (50,90) | 1.4 | Pit lane at the limited speed. |
| 11.20 | pit_stop | CA | — | (50,90) → (50,90) | 1.0 | Stationary tyre change. CA gets NEW tyres. |
| 12.20 | pit_lane | CA | — | (50,90) → (75,90) | 1.4 | Pit lane at the limited speed. |
| 13.60 | pit_exit | CA | — | (75,90) → (84,80) | 0.8 | Rejoins the track at the end of the main straight. |
| 14.40 | drive | CA | — | (84,80) → (88,72) | 0.6 | Out-lap begins on new tyres. |

**Overlays:**
- time_bar_A (panel top bar, 09.00–15.00) → EN: **CAR A · PIT LOSS**
- tyre_icon_new (CA, 11.20–12.20) → EN: **NEW TYRES**
- time_bar_B (panel bottom bar, 09.00–15.00) → EN: **CAR B · STAYS OUT**
- section_chip_top_left_2 (screen, 09.00–15.00) → EN: **PIT FIRST**
- brand_chip_top_left (screen, 09.00–15.00) → EN: **SPORT IQ · F1 UNDERCUT**

**VO EN:** So the team pits Car A first. It loses time in the pit lane.  

**Transition:** cut.  **Audio/SFX:** 11.2 s wheel-gun burst (synthesised)

## S4 · Fresh tyres vs worn tyres · 15.00–23.00 s

**Camera:** top_down_map, target (50,55), FOV 0°, static.

**Initial state (key actors):** CA (88,72); CB (50,20)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.00 | drive | CA | — | (88,72) → (50,20) | 8.0 | Flying lap on new tyres (map speed schematic; the timing panel carries the gain). |
| 15.00 | drive | CB | — | (50,20) → (22,80) | 8.0 | Last lap on worn tyres before its own stop. |

**Overlays:**
- lap_compare_card (panel, 15.20–23.00) → EN: **SAME LAP · NEW TYRES vs WORN**
- time_gain_counter (panel top bar, 17.00–23.00) → EN: **CAR A GAINS 2.0 s**
- illustrative_tag (panel corner, 15.20–23.00) → EN: **ILLUSTRATIVE NUMBERS**
- section_chip_top_left_2 (screen, 15.00–23.00) → EN: **NEW vs WORN**
- brand_chip_top_left (screen, 15.00–23.00) → EN: **SPORT IQ · F1 UNDERCUT**

**VO EN:** But on new tyres, Car A laps much faster than Car B on worn ones.  

**Transition:** cut.  **Audio/SFX:** 17.0 s soft counter ticks

## S5 · Car B pits a lap later and comes out behind · 23.00–30.00 s

**Camera:** top_down_map, target (50,55), FOV 0°, static.

**Initial state (key actors):** CA (50,20); CB (22,80)

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.00 | pit_entry | CB | — | (22,80) → (25,90) | 0.8 | Leaves the racing line into the pit lane (pit-lane speed limit applies). |
| 23.00 | drive | CA | — | (50,20) → (90,66) | 5.4 | Keeps lapping. Passes the pit exit just before CB rejoins. |
| 23.80 | pit_lane | CB | — | (25,90) → (50,90) | 1.4 | Pit lane at the limited speed. |
| 25.20 | pit_stop | CB | — | (50,90) → (50,90) | 1.0 | Stationary tyre change. CB gets new tyres. |
| 26.20 | pit_lane | CB | — | (50,90) → (75,90) | 1.4 | Pit lane at the limited speed. |
| 27.60 | pit_exit | CB | — | (75,90) → (84,80) | 0.8 | Rejoins the track at the end of the main straight. |
| 28.40 | drive | CA | — | (90,66) → (85,40) | 1.6 | Ahead. |
| 28.40 | drive | CB | — | (84,80) → (90,62) | 1.6 | Rejoins right behind CA. |

**Overlays:**
- time_bar_B (panel bottom bar, 23.00–30.00) → EN: **CAR B · SAME PIT LOSS**
- position_swap_chip (CA, 28.40–30.00) → EN: **CAR A AHEAD · 0.5 s**
- section_chip_top_left_2 (screen, 23.00–30.00) → EN: **THE SWAP**
- brand_chip_top_left (screen, 23.00–30.00) → EN: **SPORT IQ · F1 UNDERCUT**

**VO EN:** Car B pits one lap later, loses the same time, and comes out behind.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 25.2 s wheel-gun burst; 28.4 s position-change chime

## S6 · Why: the gain has to beat the gap · 30.00–37.00 s

**Camera:** top_down_map, target (50,55), FOV 0°, static.

**Initial state (key actors):** CA (85,40); CB (90,62). Freeze of master time 30.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 30.20 | highlight | None | — | — | 6.8 | Timing panel becomes an equation: GAP 1.5 s (orange bar) vs FRESH-TYRE GAIN 2.0 s (blue bar) -> CAR A AHEAD 0.5 s. Pit losses shown as two equal grey bars that cancel out. |

**Overlays:**
- equation_bars (panel, 30.20–37.00) → EN: **GAIN 2.0 s  >  GAP 1.5 s**
- equal_bars_cancel (panel, 31.00–37.00) → EN: **PIT LOSS = PIT LOSS**
- condition_chip (panel, 33.60–37.00) → EN: **+ CLEAN AIR ON REJOIN**
- condition_chip (panel, 35.00–37.00) → EN: **LEADER CAN PIT NEXT LAP TO COVER**
- illustrative_tag (panel corner, 30.20–37.00) → EN: **ILLUSTRATIVE NUMBERS**
- section_chip_top_left_2 (screen, 30.00–37.00) → EN: **WHY**
- brand_chip_top_left (screen, 30.00–37.00) → EN: **SPORT IQ · F1 UNDERCUT**

**VO EN:** It only works if the fresh-tyre gain beats the gap, and Car A rejoins in clean air.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 30.0 s freeze click

## S7 · Rule card + CTA · 37.00–42.00 s

**Camera:** top_down_map, target (50,55), FOV 0°, static; map dimmed 80%.

**Initial state (key actors):** CA (85,40); CB (90,62). Freeze of master time 30.0 s.

**Overlays:**
- title_card (screen, 37.10–42.00) → EN: **THE UNDERCUT**
- rule_line_1 (screen, 37.50–42.00) → EN: **Pit first · gain on new tyres**
- rule_line_2 (screen, 38.00–42.00) → EN: **Depends on pace, pit loss, traffic**
- cta_chip (screen, 39.60–42.00) → EN: **When would you cover the undercut?**
- section_chip_top_left_2 (screen, 37.00–42.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 37.00–42.00) → EN: **SPORT IQ · F1 UNDERCUT**

**VO EN:** An undercut is a chance, not a guarantee. When would you cover it?  

**Transition:** end.  **Audio/SFX:** 37.5 s soft UI tick per rule line

## Risks per scene

- **S2:** Dirty-air ripples must read as turbulence behind CB, not as speed lines.
- **S3:** Pit sequence order: entry → lane → stop → lane → exit. Cars never leave the polyline or pit lane.
- **S4:** Map speeds are schematic; the time-gain counter carries the story. Keep the ILLUSTRATIVE tag visible.
- **S5:** CA must cross the pit-exit point just before CB rejoins (28.4 s) so the swap is unambiguous.
- **S6:** Equation: GAIN 2.0 s > GAP 1.5 s → +0.5 s. Pit-loss bars equal length.
- **S7:** No logos, liveries, real circuit or driver names anywhere.
