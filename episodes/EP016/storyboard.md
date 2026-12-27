# EP016 — The Blitz: Throw Where He Came From · storyboard.md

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
| O1 | O | Quarterback (shotgun) | 20 | 50 |
| O2 | O | Running back | 20 | 56 |
| O3 | O | Left tackle | 29 | 42 |
| O4 | O | Left guard | 29 | 46 |
| O5 | O | Center | 29 | 50 |
| O6 | O | Right guard | 29 | 54 |
| O7 | O | Right tackle | 29 | 58 |
| O8 | O | Wide receiver left | 30 | 10 |
| O9 | O | Wide receiver right | 30 | 90 |
| O10 | O | Slot right (HOT) | 29.5 | 76 |
| O11 | O | Slot left | 29.5 | 26 |
| D1 | D | Defensive end | 31.5 | 40 |
| D2 | D | Defensive tackle | 31.5 | 47 |
| D3 | D | Defensive tackle | 31.5 | 53 |
| D4 | D | Defensive end | 31.5 | 60 |
| D5 | D | Linebacker | 38 | 46 |
| D6 | D | Linebacker (BLITZ) | 37 | 66 |
| D7 | D | Cornerback left | 36 | 10 |
| D8 | D | Cornerback right | 36 | 90 |
| D9 | D | Safety | 52 | 40 |
| D10 | D | Safety | 50 | 76 |

Teams: O = Offense (#2F6BFF); D = Defense (#FF7A1A)
Initial state: {"ball_holder": "O5", "ball_position": {"x": 29.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: you know the rest · 00.00–03.50 s

**Camera:** all22_high, target (30,58), FOV 54°, OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), then pull out to the tactical framing by 2.0 s; then slow push-in 5%.

**Initial state (key actors):** ball holder O5; O1 (20,50); O10 (29.5,76); D6 (37,66); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D6 | — | — | 3.3 |  |

**Overlays:**
- hook_headline_xl (screen, 00.00–02.50) → EN: **BLITZ
throw hot**
- label_chip_orange_ring (D6, 00.60–03.50) → EN: **BLITZ**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **BLITZ**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · HOT ROUTE**

**VO EN:** He blitzed. The quarterback held the ball. You know the rest.  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: who's coming · 03.50–07.00 s

**Camera:** all22_high, target (30,58), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O1 (20,50); O10 (29.5,76); D6 (37,66); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | D6 | — | — | 3.0 |  |

**Overlays:**
- count_chip_white (screen, 03.80–07.00) → EN: **5 v 6**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · HOT ROUTE**

**VO EN:** Five blockers, six rushers. Someone is free.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · A · Holds it · 07.00–13.50 s

**Camera:** all22_high, target (30,58), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O1 (20,50); O10 (29.5,76); D6 (37,66); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | snap | O5 | O1 | (29,50) → (20,50) | 0.3 |  |
| 07.30 | blitz | D6 | — | (37,66) → (22,54) | 1.2 |  |
| 07.30 | quick_slant | O10 | — | (29.5,76) → (36,64) | 0.8 |  |
| 07.30 | go_route | O9 | — | (30,90) → (50,90) | 1.2 |  |
| 07.50 | drop | O1 | — | (20,50) → (18,50) | 0.4 |  |
| 07.60 | highlight | O9 | — | — | 1.0 | QB eyes on the deep route |
| 08.60 | freeze_frame | None | — | — | 4.9 | D6 unblocked, before contact. |

**Overlays:**
- arrow_orange (D6 path, 07.30–08.50)
- red_x_icon_and_ring (D6, 08.60–13.50) → EN: **UNBLOCKED**
- ground_zone_neutral (polygon:(33,58)(40,58)(40,70)(33,70), 08.60–13.50) → EN: **EMPTY**
- section_chip_top_left_2 (screen, 07.00–13.50) → EN: **A · HOLDS IT**
- brand_chip_top_left (screen, 07.00–13.50) → EN: **SPORT IQ · HOT ROUTE**

**VO EN:** He looks deep and holds the ball. The blitzer is free.  

**Transition:** rewind_effect.  **Audio/SFX:** 7.2 s snap; 8.6 s freeze click + short negative tone

## S4 · Reset: same start · 13.50–15.50 s

**Camera:** all22_high, target (30,58), FOV 54°, ease back to the setup framing.

**Initial state (key actors):** ball holder O1; O1 (18,50); O10 (36,64); D6 (22,54); ball {'x': 18, 'y': 50, 'z_m': 1.0}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 0.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 13.50 | rewind | None | — | — | 2.0 | Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time 0.0 s). |

**Overlays:**
- rewind_chevrons_center (screen, 13.50–15.50) → EN: **SAME START**
- section_chip_top_left_2 (screen, 13.50–15.50) → EN: **RESET**
- brand_chip_top_left (screen, 13.50–15.50) → EN: **SPORT IQ · HOT ROUTE**

**VO EN:** Same start.  

**Transition:** cut.  **Audio/SFX:** 13.5 s rewind whoosh (original/licensed)

## S5 · B · Throw hot · 15.50–22.50 s

**Camera:** all22_high, target (30,58), FOV 54°, static.

**Initial state (key actors):** ball holder O5; O1 (20,50); O10 (29.5,76); D6 (37,66); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.70 | snap | O5 | O1 | (29,50) → (20,50) | 0.3 |  |
| 15.80 | blitz | D6 | — | (37,66) → (22,54) | 1.2 |  |
| 15.80 | quick_slant | O10 | — | (29.5,76) → (36,64) | 0.8 |  |
| 15.80 | go_route | O9 | — | (30,90) → (50,90) | 1.2 |  |
| 16.00 | drop | O1 | — | (20,50) → (18,50) | 0.4 |  |
| 16.40 | throw | O1 | O10 | (18,50) → (36,64) | 0.5 |  |
| 17.00 | freeze_frame | None | — | — | 5.5 | O10 catches in the vacated space. |

**Overlays:**
- pass_line_solid_white (O1->O10, 16.40–16.90)
- label_chip_green_check (O10, 17.00–22.50) → EN: **WHERE HE CAME FROM**
- section_chip_top_left_2 (screen, 15.50–22.50) → EN: **B · THROW HOT**
- brand_chip_top_left (screen, 15.50–22.50) → EN: **SPORT IQ · HOT ROUTE**

**VO EN:** Now he sees the blitz and throws right away, into the space the blitzer just left.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.7 s snap; 16.4 s throw; 17.0 s freeze click

## S6 · Why: he left a space · 22.50–28.50 s

**Camera:** all22_high, target (30,58), FOV 54°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O1; O1 (20,50); O10 (31.12,73.0); D6 (34.5,64.0); ball {'x': 20, 'y': 50, 'z_m': 1.0}. Freeze of master time 16.0 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 22.70 | highlight | D6 | — | — | 5.5 |  |

**Overlays:**
- ground_zone_green_translucent (polygon:(33,58)(40,58)(40,72)(33,72), 22.70–28.50) → EN: **HIS SPOT**
- section_chip_top_left_2 (screen, 22.50–28.50) → EN: **WHY**
- brand_chip_top_left (screen, 22.50–28.50) → EN: **SPORT IQ · HOT ROUTE**

**VO EN:** A blitzer has to leave his spot to rush. That spot is your answer.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 22.5 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 28.50–37.00 s

**Camera:** all22_high, target (30,58), FOV 54°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O10; O1 (18,50); O10 (36,64); D6 (22,54); ball {'x': 36, 'y': 64, 'z_m': 1.0}. Freeze of master time 22.5 s.

**Overlays:**
- title_card (screen, 28.60–37.00) → EN: **THROW HOT**
- rule_line_1 (screen, 29.00–37.00) → EN: **See the blitz early**
- rule_line_2 (screen, 29.80–37.00) → EN: **Throw where he left**
- cta_chip (screen, 31.30–33.50) → EN: **Quarterbacks: hold it or throw hot?**
- follow_cta_card (screen, 33.50–37.00) → EN: **FOLLOW · NEW PLAY TUE · THU · SAT**
- section_chip_top_left_2 (screen, 28.50–37.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 28.50–37.00) → EN: **SPORT IQ · HOT ROUTE**

**VO EN:** When he comes, throw where he came from. Hold it or throw hot? Follow for a new play every Tuesday, Thursday and Saturday.  

**Transition:** end.  **Audio/SFX:** 29.0 s soft UI tick per rule line

## Risks per scene

- **S4:** Must end in the exact S2 state.
