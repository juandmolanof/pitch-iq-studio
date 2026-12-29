# EP012 — The Screen Pass: Why the Line Lets Them In · storyboard.md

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
| O1 | O | Quarterback (shotgun) | 22 | 50 |
| O2 | O | Running back (SCREEN RECEIVER) | 22 | 56 |
| O3 | O | Left tackle | 29 | 42 |
| O4 | O | Left guard | 29 | 46 |
| O5 | O | Center (releases) | 29 | 50 |
| O6 | O | Right guard (releases) | 29 | 54 |
| O7 | O | Right tackle (releases) | 29 | 58 |
| O8 | O | Wide receiver left (clear-out route) | 30 | 12 |
| O9 | O | Wide receiver right (clear-out route) | 30 | 88 |
| O10 | O | Tight end left | 29 | 37 |
| O11 | O | Slot receiver right | 29.5 | 76 |
| D1 | D | Defensive end (left side) | 31.5 | 39 |
| D2 | D | Defensive tackle | 31.5 | 47 |
| D3 | D | Defensive tackle (RUSHER) | 31.5 | 53 |
| D4 | D | Defensive end (RUSHER) | 31.5 | 60 |
| D5 | D | Linebacker | 40 | 46 |
| D6 | D | Linebacker (screen side) | 40 | 60 |
| D7 | D | Cornerback left | 36 | 12 |
| D8 | D | Cornerback right | 36 | 88 |
| D9 | D | Slot defender | 38 | 76 |

Teams: O = Offense (#2F6BFF); D = Defense (#FF7A1A)
Initial state: {"ball_holder": "O5", "ball_position": {"x": 29.5, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"}

## S1 · Hook: they let them in · 00.00–03.50 s

**Camera:** all22_high, target (32,55), FOV 52°, slow push-in 5%.

**Initial state (key actors):** ball holder O5; O1 (22,50); O2 (22,56); O5 (29,50); O6 (29,54); O7 (29,58); D3 (31.5,53); D5 (40,46); ball {'x': 29.5, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.20 | highlight | D3 | — | — | 3.3 | Orange arrows from D3 and D4 straight at the quarterback. |

**Overlays:**
- label_chip_question (O6, 00.60–03.50) → EN: **MISTAKE?**
- section_chip_top_left_2 (screen, 00.00–03.50) → EN: **MISTAKE?**
- brand_chip_top_left (screen, 00.00–03.50) → EN: **SPORT IQ · SCREEN PASS**

**VO EN:** Why would a line let the pass rush through?  

**Transition:** cut.  **Audio/SFX:** 0.0 s stadium ambience; 3.2 s short riser 0.3 s

## S2 · Setup: pass play · 03.50–07.00 s

**Camera:** all22_high, target (32,55), FOV 52°, static.

**Initial state (key actors):** ball holder O5; O1 (22,50); O2 (22,56); O5 (29,50); O6 (29,54); O7 (29,58); D3 (31.5,53); D5 (40,46); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.80 | highlight | O2 | — | — | 3.0 | Blue ring under the running back. |

**Overlays:**
- label_chip_white (O1, 03.50–07.00) → EN: **QB**
- label_chip_white (O2, 03.90–07.00) → EN: **RUNNING BACK**
- label_chip_orange_ring (D3, 04.30–07.00) → EN: **RUSH**
- section_chip_top_left_2 (screen, 03.50–07.00) → EN: **THE SETUP**
- brand_chip_top_left (screen, 03.50–07.00) → EN: **SPORT IQ · SCREEN PASS**

**VO EN:** Pass play. The defense is bringing pressure.  

**Transition:** cut.  **Audio/SFX:** —

## S3 · Play: the rush gets through · 07.00–13.00 s

**Camera:** all22_high, target (32,55), FOV 52°, static.

**Initial state (key actors):** ball holder O5; O1 (22,50); O2 (22,56); O5 (29,50); O6 (29,54); O7 (29,58); D3 (31.5,53); D5 (40,46); ball {'x': 29, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 07.20 | snap | O5 | O1 | (29,50) → (22.0,50.0) | 0.4 | Shotgun snap. |
| 07.40 | pass_rush | D3 | — | (31.5,53) → (24,53) | 1.6 | Allowed through after a brief block. |
| 07.40 | pass_rush | D4 | — | (31.5,60) → (22,58) | 1.6 | Allowed through. |
| 07.40 | pass_rush | D2 | — | (31.5,47) → (27,48) | 1.6 | Engaged by O4. |
| 07.40 | pass_rush | D1 | — | (31.5,39) → (26,41) | 1.6 | Engaged by O3. |
| 07.60 | dropback | O1 | — | (22,50) → (17,50) | 1.2 | Deep drop: sells a long pass. |
| 07.60 | fake_block | O2 | — | (22,56) → (21,60) | 0.6 | RB pretends to block, then slips out. |
| 07.60 | clear_out_route | O8 | — | (30,12) → (60,12) | 2.4 | Takes the cornerback deep. |
| 07.60 | clear_out_route | O9 | — | (30,88) → (60,88) | 2.4 | Takes the cornerback deep. |
| 07.60 | carry_deep | D7 | — | (36,12) → (58,14) | 2.4 |  |
| 07.60 | carry_deep | D8 | — | (36,88) → (58,86) | 2.4 |  |
| 08.60 | slip_to_flat | O2 | — | (21,60) → (25,70) | 1.0 | RB settles behind the right side of the line, behind the LOS. |
| 09.60 | freeze_frame | None | — | — | 3.4 | Freeze: rushers inside, linemen apparently 'beaten'. |

**Overlays:**
- rush_arrow_orange (D3, D4 -> O1, 07.40–13.00)
- label_chip_question (O6, 09.60–13.00) → EN: **BEATEN?**
- section_chip_top_left_2 (screen, 07.00–13.00) → EN: **THE RUSH**
- brand_chip_top_left (screen, 07.00–13.00) → EN: **SPORT IQ · SCREEN PASS**

**VO EN:** The quarterback drops back. The line blocks for a moment and then lets the rushers through.  

**Transition:** cut.  **Audio/SFX:** 7.2 s snap; 9.6 s freeze click

## S4 · Predict: mistake or plan? · 13.00–15.50 s

**Camera:** all22_high, target (32,55), FOV 52°, static.

**Initial state (key actors):** ball holder O1; O1 (17,50); O2 (25,70); O5 (29,50); O6 (29,54); O7 (29,58); D3 (24,53); D5 (40,46); ball {'x': 17, 'y': 50, 'z_m': 1.0}. Freeze of master time 13.0 s.

**Overlays:**
- countdown_3_2_1 (screen, 13.00–15.50) → EN: **MISTAKE OR PLAN?**
- section_chip_top_left_2 (screen, 13.00–15.50) → EN: **YOUR CALL**
- brand_chip_top_left (screen, 13.00–15.50) → EN: **SPORT IQ · SCREEN PASS**

**VO EN:** (silence)  

**Transition:** cut.  **Audio/SFX:** 13.0 s music drops to silence; soft ticks 3-2-1

## S5 · Reveal: it's a screen · 15.50–23.00 s

**Camera:** all22_high, target (32,55), FOV 52°, static.

**Initial state (key actors):** ball holder O1; O1 (17,50); O2 (25,70); O5 (29,50); O6 (29,54); O7 (29,58); D3 (24,53); D5 (40,46); ball {'x': 17, 'y': 50, 'z_m': 1.0}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.50 | release | O5 | — | (29,50) → (31,62) | 0.9 | Releases right, stays within 1 yd of the LOS. |
| 15.50 | release | O6 | — | (29,54) → (31.5,68) | 0.9 |  |
| 15.50 | release | O7 | — | (29,58) → (31.5,74) | 0.9 |  |
| 15.50 | block_downfield_setup | O11 | — | (29.5,76) → (36,80) | 1.0 | Slot looks to block D9 after the catch. |
| 15.50 | read_and_flow | D5 | — | (40,46) → (36,52) | 1.0 |  |
| 15.70 | flow_to_screen | D6 | — | (40,60) → (37,64) | 1.0 |  |
| 15.80 | pass_rush | D3 | — | (24,53) → (20,52) | 0.6 |  |
| 15.80 | throw | O1 | O2 | (17,50) → (25,70) | 0.5 | Soft throw over the rushers to O2 at (25,70), behind the LOS. |
| 16.50 | freeze_frame | None | — | — | 6.5 | Freeze on the catch: three linemen in front of the running back. No tackle, no touchdown. |

**Overlays:**
- release_arrows_blue (O5,O6,O7, 15.50–23.00)
- pass_line_solid_white (O1->O2, 15.80–16.30)
- label_chip_green_check (O6, 16.50–23.00) → EN: **BLOCKERS IN FRONT**
- section_chip_top_left_2 (screen, 15.50–23.00) → EN: **THE SCREEN**
- brand_chip_top_left (screen, 15.50–23.00) → EN: **SPORT IQ · SCREEN PASS**

**VO EN:** It's a plan. The linemen release in front of the running back, and the pass goes behind the rush.  

**Transition:** flash_to_freeze.  **Audio/SFX:** 15.8 s throw; 16.5 s catch + freeze click

## S6 · Why: the rush is behind the ball · 23.00–29.00 s

**Camera:** all22_high, target (32,55), FOV 52°, slow 6-degree orbit.

**Initial state (key actors):** ball holder O2; O1 (17,50); O2 (25,70); O5 (31,62); O6 (31.5,68); O7 (31.5,74); D3 (20,52); D5 (36,52); ball {'x': 25, 'y': 70, 'z_m': 1.0}. Freeze of master time 16.5 s.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 23.20 | highlight | D3 | — | — | 2.5 | D3, D4 rings: behind the ball. |
| 25.00 | highlight | O2 | — | — | 3.8 | Green lane in front of O2. |

**Overlays:**
- label_chip_orange (D3, 23.20–29.00) → EN: **BEHIND THE BALL**
- ground_zone_green_translucent (polygon:(27,60)(40,60)(40,80)(27,80), 24.80–29.00) → EN: **BLOCKERS IN FRONT**
- section_chip_top_left_2 (screen, 23.00–29.00) → EN: **WHY**
- brand_chip_top_left (screen, 23.00–29.00) → EN: **SPORT IQ · SCREEN PASS**

**VO EN:** The rushers ran past the play. Now they're behind the ball, blockers in front.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 23.0 s freeze click + ambience ducks -12 dB

## S7 · Rule card + CTA · 29.00–34.00 s

**Camera:** all22_high, target (32,55), FOV 52°, static; frozen pitch blurred behind 80% dark overlay.

**Initial state (key actors):** ball holder O2; O1 (17,50); O2 (25,70); O5 (31,62); O6 (31.5,68); O7 (31.5,74); D3 (20,52); D5 (36,52); ball {'x': 25, 'y': 70, 'z_m': 1.0}. Freeze of master time 23.0 s.

**Overlays:**
- title_card (screen, 29.10–34.00) → EN: **THE SCREEN PASS**
- rule_line_1 (screen, 29.50–34.00) → EN: **Let the rush in**
- rule_line_2 (screen, 30.30–34.00) → EN: **Block in front of the ball**
- cta_chip (screen, 31.80–34.00) → EN: **Mistake or plan: did you call it?**
- section_chip_top_left_2 (screen, 29.00–34.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 29.00–34.00) → EN: **SPORT IQ · SCREEN PASS**

**VO EN:** Let them in, block in front. Mistake or plan: did you call it?  

**Transition:** end.  **Audio/SFX:** 29.5 s soft UI tick per rule line

## Risks per scene

- **S3:** The line must look like it 'gives up' naturally, not fall over.
- **S4:** Silent beat: no VO, captions empty. Countdown readable.
- **S5:** Starts from S3's exact end state. Catch behind the LOS.
