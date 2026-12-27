# EP029 — Outside Zone: Why He Cuts Back · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a 50-yard window of the field; x: 0 = 15 yd behind the line of scrimmage, 100 = 35 yd beyond it; the offense attacks +x; LOS at x = 30; 1 yd = 2 x-units; y: 0 = left sideline, 100 = right sideline, as seen by the offense (field width 53.33 yd; 1 yd = 1.875 y-units); hashes: college/NFL-style hashes drawn generically at y 43.3 / 56.7 (NFL hash width 18.5 ft)

```json
{
 "units": "normalized 0-100 over a 50-yard window of the field",
 "x": "0 = 15 yd behind the line of scrimmage, 100 = 35 yd beyond it; the offense attacks +x; LOS at x = 30; 1 yd = 2 x-units",
 "y": "0 = left sideline, 100 = right sideline, as seen by the offense (field width 53.33 yd; 1 yd = 1.875 y-units)",
 "size_m": {
  "x": 45.72,
  "y": 48.77
 },
 "hashes": "college/NFL-style hashes drawn generically at y 43.3 / 56.7 (NFL hash width 18.5 ft)"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| O1 | O | Quarterback (under center) | 27 | 50 |
| O2 | O | Running back (YOU) | 22 | 50 |
| O3 | O | Left tackle | 29 | 42 |
| O4 | O | Left guard | 29 | 46 |
| O5 | O | Center | 29 | 50 |
| O6 | O | Right guard | 29 | 54 |
| O7 | O | Right tackle | 29 | 58 |
| O8 | O | Wide receiver left | 30 | 10 |
| O9 | O | Wide receiver right | 30 | 90 |
| O11 | O | Tight end right | 29 | 62 |
| D1 | D | Backside defensive end | 31.5 | 38 |
| D2 | D | Defensive tackle | 31.5 | 46 |
| D3 | D | Defensive tackle | 31.5 | 54 |
| D4 | D | Edge defender | 31.5 | 66 |
| D5 | D | Linebacker | 37 | 46 |
| D6 | D | Linebacker | 37 | 58 |
| D7 | D | Cornerback left | 36 | 10 |
| D8 | D | Cornerback right | 36 | 90 |
| D9 | D | Safety | 48 | 52 |

Teams: O = Offense (#2F6BFF); D = Defense (#FF7A1A)
Initial state: {"ball_holder": "O5", "ball_position": {"x": 29.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: everyone one way · 00.00–03.50 s

**Camera:** all22_high, target (32,54), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O5; O2 (22,50); D4 (31.5,66); D6 (37,58); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | O2 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **THEY ALL FLOW
cut back**
- arrow_orange (defense, 00.60–03.50) → EN: **FLOW**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **WHY?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · OUTSIDE ZONE**

**VO EN:** The whole defense runs one way. So why run with them?  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: outside zone · 03.50–07.00 s

**Camera:** all22_high, target (32,54), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O2 (22,50); D4 (31.5,66); D6 (37,58); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | O2 | — | — | 3.0 |  |

**Overlays:**
- arrow_blue (line, 03.80–07.00) → EN: **STRETCH**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · OUTSIDE ZONE**

**VO EN:** Outside zone: the whole line steps right together.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Keeps going wide · 07.00–14.00 s

**Camera:** all22_high, target (32,54), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O2 (22,50); D4 (31.5,66); D6 (37,58); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | aim_outside | O2 | — | (22,50) → (26,57) | 0.6 |  |
| 07.20 | zone_step | O3 | — | (29,42) → (30,48) | 0.8 |  |
| 07.20 | zone_step | O4 | — | (29,46) → (30,52) | 0.8 |  |
| 07.20 | zone_step | O5 | — | (29,50) → (30,56) | 0.8 |  |
| 07.20 | zone_step | O6 | — | (29,54) → (30,60) | 0.8 |  |
| 07.20 | zone_step | O7 | — | (29,58) → (30,64) | 0.8 |  |
| 07.20 | reach_block | O11 | — | (29,62) → (30,68) | 0.8 |  |
| 07.20 | snap | O5 | O1 | (29,50) → (26.75,51.25) | 0.2 |  |
| 07.30 | reverse_pivot | O1 | — | (27,50) → (26,55) | 0.4 |  |
| 07.30 | flow | D2 | — | (31.5,46) → (31,57) | 1.0 |  |
| 07.30 | flow | D3 | — | (31.5,54) → (31,63) | 1.0 |  |
| 07.30 | flow | D5 | — | (37,46) → (36,60) | 1.2 |  |
| 07.30 | flow | D6 | — | (37,58) → (35,70) | 1.2 |  |
| 07.30 | set_edge | D4 | — | (31.5,66) → (31,72) | 0.8 |  |
| 07.30 | chase | D1 | — | (31.5,38) → (31,44) | 1.0 |  |
| 07.70 | handoff | O1 | O2 | (26,55) → (26,57) | 0.2 |  |
| 07.90 | bounce_outside | O2 | — | (26,57) → (33,74) | 1.1 |  |
| 09.10 | freeze_frame | None | — | — | 4.9 | O2 meets the edge and the flow. |

**Overlays:**
- flow_arrows_grey (defense, 07.30–08.50)
- red_x_icon_and_ring (O2, 09.10–14.00) → EN: **INTO THE PURSUIT**
- section_chip_top_left_2 (screen, 07.00–14.00) → EN: **A · WIDE**
- brand_chip_top_left (screen, 07.00–14.00) → EN: **SPORT IQ · OUTSIDE ZONE**

**VO EN:** Everyone flows, and he keeps going wide. Straight into the pursuit.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.2 s snap; 9.1 s freeze click + short negative tone

## S4 · Reset: same start · 14.00–16.00 s

**Camera:** all22_high, target (32,54), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder O2; O2 (33,74); D4 (31,72); D6 (35,70); ball {'x': 33, 'y': 74, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 14.00 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 14.00–16.00) → EN: **SAME START**
- section_chip_top_left_2 (screen, 14.00–16.00) → EN: **RESET**
- brand_chip_top_left (screen, 14.00–16.00) → EN: **SPORT IQ · OUTSIDE ZONE**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 14.0 s rewind whoosh (original/licensed)

## S5 · B · Press, then cut back · 16.00–23.50 s

**Camera:** all22_high, target (32,54), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O2 (22,50); D4 (31.5,66); D6 (37,58); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 16.20 | aim_outside | O2 | — | (22,50) → (26,57) | 0.6 |  |
| 16.20 | zone_step | O3 | — | (29,42) → (30,48) | 0.8 |  |
| 16.20 | zone_step | O4 | — | (29,46) → (30,52) | 0.8 |  |
| 16.20 | zone_step | O5 | — | (29,50) → (30,56) | 0.8 |  |
| 16.20 | zone_step | O6 | — | (29,54) → (30,60) | 0.8 |  |
| 16.20 | zone_step | O7 | — | (29,58) → (30,64) | 0.8 |  |
| 16.20 | reach_block | O11 | — | (29,62) → (30,68) | 0.8 |  |
| 16.20 | snap | O5 | O1 | (29,50) → (26.75,51.25) | 0.2 |  |
| 16.30 | reverse_pivot | O1 | — | (27,50) → (26,55) | 0.4 |  |
| 16.30 | flow | D2 | — | (31.5,46) → (31,57) | 1.0 |  |
| 16.30 | flow | D3 | — | (31.5,54) → (31,63) | 1.0 |  |
| 16.30 | flow | D5 | — | (37,46) → (36,60) | 1.2 |  |
| 16.30 | flow | D6 | — | (37,58) → (35,70) | 1.2 |  |
| 16.30 | set_edge | D4 | — | (31.5,66) → (31,72) | 0.8 |  |
| 16.30 | chase | D1 | — | (31.5,38) → (31,44) | 1.0 |  |
| 16.70 | handoff | O1 | O2 | (26,55) → (26,57) | 0.2 |  |
| 16.90 | press_edge | O2 | — | (26,57) → (29,62) | 0.5 |  |
| 17.00 | cut_off_block | O3 | — | (30,48) → (31,42) | 0.8 |  |
| 17.40 | plant_and_cutback | O2 | — | (29,62) → (36,47) | 1.0 |  |
| 18.50 | freeze_frame | None | — | — | 5.0 | O2 in the backside lane. |

**Overlays:**
- flow_arrows_grey (defense, 16.30–17.50)
- run_line_dashed_blue (O2 path, 17.40–18.40)
- label_chip_green_check (O2, 18.50–23.50) → EN: **THE LANE THEY LEFT**
- section_chip_top_left_2 (screen, 16.00–23.50) → EN: **B · CUT BACK**
- brand_chip_top_left (screen, 16.00–23.50) → EN: **SPORT IQ · OUTSIDE ZONE**

**VO EN:** Now he presses the edge, sees them overflow, plants, and cuts back into the lane they left.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 16.2 s snap; 18.5 s freeze click

## S6 · Why: the space is behind them · 23.50–29.50 s

**Camera:** all22_high, target (32,54), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O2; O2 (29,62); D4 (31,72); D6 (35.17,69.0); ball {'x': 29, 'y': 62, 'z_m': 1.0}. Freeze of master time 17.4 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.70 | highlight | O2 | — | — | 5.5 |  |

**Overlays:**
- ground_zone_green_translucent (polygon:(32,42)(40,42)(40,54)(32,54), 23.70–29.50) → EN: **CUTBACK LANE**
- section_chip_top_left_2 (screen, 23.50–29.50) → EN: **WHY**
- brand_chip_top_left (screen, 23.50–29.50) → EN: **SPORT IQ · OUTSIDE ZONE**

**VO EN:** Pressing the edge makes them commit. Once they all flow, the space is behind them.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.50–38.00 s

**Camera:** all22_high, target (32,54), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O2; O2 (36,47); D4 (31,72); D6 (35,70); ball {'x': 36, 'y': 47, 'z_m': 1.0}. Freeze of master time 23.5 s.

**Overlays:**
- title_card (screen, 29.60–38.00) → EN: **CUT IT BACK**
- rule_line_1 (screen, 30.00–38.00) → EN: **Press the edge first**
- rule_line_2 (screen, 30.80–38.00) → EN: **They all flow? Cut back**
- cta_chip (screen, 32.30–34.50) → EN: **Running backs: bounce it or cut it back?**
- follow_cta_card (screen, 34.50–38.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 29.50–38.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.50–38.00) → EN: **SPORT IQ · OUTSIDE ZONE**

**VO EN:** Press the edge, then read the flow. Bounce it or cut it back? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 30.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
