# EP005 — Play-Action: One Step That Opens a Window · storyboard.md

One master timeline (EN only). Source of truth: `production.json` (this file is generated from it).

**Coordinates:** normalized 0-100; units: normalized 0-100 over a 50-yard window of the field; x: 0 = 15 yd behind the line of scrimmage, 100 = 35 yd beyond it; the offense attacks +x; LOS at x = 30; 1 yd = 2 x-units; y: 0 = left sideline, 100 = right sideline, as seen by the offense (field width 53.33 yd; 1 yd = 1.875 y-units); landmarks: LOS x=30; hash marks drawn per level chosen by the adapter (NFL hashes y~45.3/54.7); yard lines every 5 yd (10 x-units); z: ball height not specified except the throw (spiral arc, apex ~4 m)

```json
{
 "units": "normalized 0-100 over a 50-yard window of the field",
 "x": "0 = 15 yd behind the line of scrimmage, 100 = 35 yd beyond it; the offense attacks +x; LOS at x = 30; 1 yd = 2 x-units",
 "y": "0 = left sideline, 100 = right sideline, as seen by the offense (field width 53.33 yd; 1 yd = 1.875 y-units)",
 "size_m": {
  "x": 45.72,
  "y": 48.77
 },
 "landmarks": "LOS x=30; hash marks drawn per level chosen by the adapter (NFL hashes y~45.3/54.7); yard lines every 5 yd (10 x-units)",
 "z": "ball height not specified except the throw (spiral arc, apex ~4 m)"
}
```

## Teams and actors (initial position)

| ID | Team | ROLE EN | x | y |
|---|---|---|---|---|
| QB | O | Quarterback (shotgun, 5 yd deep) | 20 | 50 |
| RB | O | Running back (offset left of QB) | 20 | 44 |
| C | O | Center | 29.5 | 50 |
| LG | O | Left guard | 29.5 | 45.5 |
| RG | O | Right guard | 29.5 | 54.5 |
| LT | O | Left tackle | 29.5 | 41 |
| RT | O | Right tackle | 29.5 | 59 |
| TE | O | Tight end (right, on the line) | 29.5 | 63.5 |
| X | O | Wide receiver, left (split end) | 29.5 | 8 |
| H | O | Slot receiver, left | 28 | 28 |
| Z | O | Wide receiver, right (flanker) - runs the CROSSING ROUTE | 28 | 84 |
| DE1 | D | Defensive end (left of offense) | 31 | 38 |
| DT1 | D | Defensive tackle | 31 | 47 |
| DT2 | D | Defensive tackle | 31 | 53 |
| DE2 | D | Defensive end (right of offense) | 31 | 64.5 |
| M | D | Middle linebacker - KEY DEFENDER 1 | 40 | 46 |
| W | D | Weak-side linebacker - KEY DEFENDER 2 | 40 | 56 |
| CB1 | D | Cornerback on X | 37 | 8 |
| NB | D | Nickel back on H | 38 | 28 |
| CB2 | D | Cornerback on Z | 37 | 84 |
| FS | D | Free safety (deep) | 54 | 40 |
| SS | D | Strong safety (deep) | 54 | 62 |

Teams: O = Offense (#2F6BFF); D = Defense (#FF7A1A)
Initial state: {"ball_holder": "C", "ball_position": {"x": 30.2, "y": 50, "z_m": 0.1}, "positions": "players[].initial_position", "down_distance": "illustrative 1st & 10, not shown on screen"}

## S1 · Hook: linebacker forward, ball backward · 00.00–03.00 s

**Camera:** top_down_tilted, target (38,50), FOV 52°, slow push-in 5% on M and W.

**Initial state (key actors):** ball holder QB; QB (19.2,50.0); RB (22.6,47.6); Z (33.71,81.14); M (37.0,46.38); W (37.37,53.75); ball {'x': 18.5, 'y': 50.6, 'z_m': 0.11}. Freeze of master time 19.0 s. Preview: exact state of S5 at 19.0 s (fake done, QB dropping, linebackers stepping up).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 00.30 | highlight | M | — | — | 2.7 | Orange arrow on M/W pointing forward (+x... toward the offense, i.e. -x on screen); blue arrow on the ball pointing back. |

**Overlays:**
- brand_chip_top_left (screen, 00.00–03.00) → EN: **SPORT IQ · PLAY-ACTION**
- arrow_orange (M,W, 00.30–03.00) → EN: **FORWARD**
- arrow_blue (ball, 00.90–03.00) → EN: **BACKWARD**
- section_chip_top_left_2 (screen, 00.00–03.00) → EN: **THE QUESTION**

**VO EN:** Why did the linebacker step forward when the ball went backward?  

**Transition:** cut.  **Audio/SFX:** 0.0 s crowd murmur; 2.7 s short riser

## S2 · Pre-snap: same formation, watch the linebackers · 03.00–08.00 s

**Camera:** top_down_tilted, target (38,50), FOV 52°, static.

**Initial state (key actors):** ball holder C; QB (20,50); RB (20,44); Z (28,84); M (40,46); W (40,56); ball {'x': 30.2, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 03.20 | pre_snap_set | None | — | — | 4.8 | Everyone set. QB scans. No motion (keeps both plays identical). |

**Overlays:**
- label_chip_orange_ring (M,W, 03.40–08.00) → EN: **LINEBACKERS**
- ground_zone_translucent_white (polygon:(42,30)(52,30)(52,70)(42,70), 04.60–08.00) → EN: **THE WINDOW**
- line_of_scrimmage (x=30, 03.40–08.00)
- section_chip_top_left_2 (screen, 03.00–08.00) → EN: **PRE-SNAP**
- brand_chip_top_left (screen, 03.00–08.00) → EN: **SPORT IQ · PLAY-ACTION**

**VO EN:** Same formation every time. Watch the two linebackers. On a run, their job is to attack the line.  

**Transition:** cut.  **Audio/SFX:** 3.0 s crowd murmur, cadence call (generic, no team words)

## S3 · The run: linebackers fill the gap · 08.00–15.00 s

**Camera:** top_down_tilted, target (38,50), FOV 52°, follow ball, 0.2 s lag.

**Initial state (key actors):** ball holder C; QB (20,50); RB (20,44); Z (28,84); M (40,46); W (40,56); ball {'x': 30.2, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 08.50 | drive_block | LT | — | (29.5,41) → (31,41) | 0.6 | Drive block. |
| 08.50 | engage | DE1 | — | (31,38) → (31.6,38) | 0.6 | Engages the blocker at the line. |
| 08.50 | drive_block | LG | — | (29.5,45.5) → (31,45.5) | 0.6 | Drive block. |
| 08.50 | engage | DT1 | — | (31,47) → (31.6,47) | 0.6 | Engages the blocker at the line. |
| 08.50 | drive_block | RG | — | (29.5,54.5) → (31,54.5) | 0.6 | Drive block. |
| 08.50 | engage | DT2 | — | (31,53) → (31.6,53) | 0.6 | Engages the blocker at the line. |
| 08.50 | drive_block | RT | — | (29.5,59) → (31,59) | 0.6 | Drive block. |
| 08.50 | engage | DE2 | — | (31,64.5) → (31.6,64.5) | 0.6 | Engages the blocker at the line. |
| 08.50 | snap | C | QB | (30.2,50) → (20.6,50) | 0.3 | Shotgun snap to QB. |
| 08.80 | mesh | RB | — | (20,44) → (21,48) | 0.4 | RB to the mesh point. |
| 09.10 | fill_gap | M | — | (40,46) → (34,46) | 1.0 | Downhill: fills the A-gap. |
| 09.10 | fill_gap | W | — | (40,56) → (35,50) | 1.0 | Fills behind the DT. |
| 09.20 | handoff | QB | RB | (20.6,50) → (21,48) | 0.1 | Real handoff. New ball holder: RB. |
| 09.30 | inside_run | RB | — | (21,48) → (33,46) | 1.5 | Inside run between C and LG. |
| 09.30 | step_up_support | SS | — | (54,62) → (50,58) | 1.2 |  |
| 09.30 | step_up_support | FS | — | (54,40) → (50,44) | 1.2 |  |
| 10.80 | freeze_frame | None | — | — | 4.2 | Freeze at first contact (10.8 s). No tackle animation. |

**Overlays:**
- label_chip_white (RB, 09.20–15.00) → EN: **RUN**
- label_chip_green_check (M, 10.80–15.00) → EN: **GAP FILLED**
- section_chip_top_left_2 (screen, 08.00–15.00) → EN: **THE RUN**
- brand_chip_top_left (screen, 08.00–15.00) → EN: **SPORT IQ · PLAY-ACTION**

**VO EN:** On the run, they step up and fill the gap. Good defense.  

**Transition:** rewind_effect.  **Audio/SFX:** 8.5 s snap thud + pads; 10.8 s freeze click

## S4 · Rewind: same snap · 15.00–17.50 s

**Camera:** top_down_tilted, target (38,50), FOV 52°, static.

**Initial state (key actors):** ball holder RB; QB (20,50); RB (33,46); Z (28,84); M (34,46); W (35,50); ball {'x': 31.5, 'y': 46.2, 'z_m': 0.11}

**Rewind restore:** ends exactly on `restore_state_at_end` (master time 8.0 s).

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 15.00 | rewind | None | — | — | 2.5 | Reverse S3 to master 8.0 s. Ends EXACTLY at restore_state_at_end. |

**Overlays:**
- rewind_chevrons_center (screen, 15.00–17.50) → EN: **SAME SNAP**
- section_chip_top_left_2 (screen, 15.00–17.50) → EN: **REWIND**
- brand_chip_top_left (screen, 15.00–17.50) → EN: **SPORT IQ · PLAY-ACTION**

**VO EN:** Same snap.  

**Transition:** cut.  **Audio/SFX:** 15.0 s rewind whoosh

## S5 · Same handoff look - pause and predict · 17.50–21.00 s

**Camera:** top_down_tilted, target (38,50), FOV 52°, static.

**Initial state (key actors):** ball holder C; QB (20,50); RB (20,44); Z (28,84); M (40,46); W (40,56); ball {'x': 30.2, 'y': 50, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 18.00 | run_block_look | LT | — | (29.5,41) → (31,41) | 0.6 | Run-look first step, then holds at the line (no further than 1 yd) and pass-protects. |
| 18.00 | engage | DE1 | — | (31,38) → (31.6,38) | 0.6 | Engages the blocker at the line. |
| 18.00 | run_block_look | LG | — | (29.5,45.5) → (31,45.5) | 0.6 | Run-look first step, then holds at the line (no further than 1 yd) and pass-protects. |
| 18.00 | engage | DT1 | — | (31,47) → (31.6,47) | 0.6 | Engages the blocker at the line. |
| 18.00 | run_block_look | RG | — | (29.5,54.5) → (31,54.5) | 0.6 | Run-look first step, then holds at the line (no further than 1 yd) and pass-protects. |
| 18.00 | engage | DT2 | — | (31,53) → (31.6,53) | 0.6 | Engages the blocker at the line. |
| 18.00 | run_block_look | RT | — | (29.5,59) → (31,59) | 0.6 | Run-look first step, then holds at the line (no further than 1 yd) and pass-protects. |
| 18.00 | engage | DE2 | — | (31,64.5) → (31.6,64.5) | 0.6 | Engages the blocker at the line. |
| 18.00 | snap | C | QB | (30.2,50) → (20.6,50) | 0.3 | Shotgun snap to QB. |
| 18.00 | stem | Z | — | (28,84) → (36,80) | 1.4 | Vertical stem, sells a go route. |
| 18.00 | backpedal | CB2 | — | (37,84) → (37,80) | 1.4 |  |
| 18.00 | hold_depth | SS | — | (54,62) → (57,62) | 1.4 | Safeties stay deep. |
| 18.00 | hold_depth | FS | — | (54,40) → (57,40) | 1.4 |  |
| 18.30 | mesh_fake | RB | — | (20,44) → (21,48) | 0.4 | Same path as the real handoff. |
| 18.30 | ride_fake | QB | — | (20.6,50) → (20.3,49.5) | 0.5 | QB extends the ball to the RB's belly and pulls it back at 18.8 s. QB KEEPS the ball. |
| 18.40 | bite | M | — | (40,46) → (36,46.5) | 0.8 | Reads run: two steps downhill. |
| 18.40 | bite | W | — | (40,56) → (36.5,53) | 0.8 | Same. |
| 18.80 | fake_run | RB | — | (21,48) → (29,46) | 1.0 | RB carries out the fake with empty hands, then stays in to block. |
| 18.80 | drop_after_fake | QB | — | (20.3,49.5) → (17,51) | 0.6 | Turns his back to the defense after the fake, then sets. |
| 19.40 | freeze_frame | None | — | — | 1.6 | PREDICTION PAUSE 19.4-21.0 s. Full freeze; question chip. |

**Overlays:**
- question_card_center (screen, 19.40–21.00) → EN: **RUN OR PASS?**
- pause_icon (screen, 19.40–21.00)
- section_chip_top_left_2 (screen, 17.50–21.00) → EN: **PAUSE & PREDICT**
- brand_chip_top_left (screen, 17.50–21.00) → EN: **SPORT IQ · PLAY-ACTION**

**VO EN:** Same snap, same handoff look. Run or pass? Decide now.  

**Transition:** unfreeze.  **Audio/SFX:** 18.0 s snap thud; 19.4 s pause tick

## S6 · Reveal: the window behind the linebackers · 21.00–29.00 s

**Camera:** top_down_tilted, target (38,50), FOV 52°, follow ball, 0.2 s lag; ease to frame Z by 22.4 s.

**Initial state (key actors):** ball holder QB; QB (17,51); RB (29,46); Z (36,80); M (36,46.5); W (36.5,53); ball {'x': 17.3, 'y': 51, 'z_m': 0.11}

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 21.00 | cross | Z | — | (36,80) → (48,45) | 2.6 | Deep crossing route right-to-left, BEHIND the linebackers and IN FRONT of the safeties. |
| 21.00 | trail | CB2 | — | (37,80) → (46,49) | 2.6 | Trails Z by ~1.5 yd. |
| 21.40 | recover_depth | M | — | (36,46.5) → (41,46) | 1.2 | Realises it is a pass and turns back. Late. |
| 21.40 | recover_depth | W | — | (36.5,53) → (41,54) | 1.2 |  |
| 21.80 | throw | QB | Z | (17.3,51) → (43.4,58.5) | 0.8 | Feet set, throws over the linebackers into the window. Arrives 22.6 s. |
| 22.60 | catch | Z | — | (43.4,58.5) → (43.4,58.5) | 0.0 | Catch between linebacker level (x~41) and safety level (x~57). New ball holder: Z. Z keeps running on the cross path. |
| 23.60 | freeze_frame | None | — | — | 5.4 | Freeze 23.6-29.0 s. No touchdown, no tackle shown. |

**Overlays:**
- ground_zone_green_translucent (polygon:(41,30)(55,30)(55,70)(41,70), 21.00–29.00) → EN: **THE WINDOW**
- pass_line_solid_green (QB->Z, 21.80–22.60)
- run_line_dashed_green (Z path, 21.00–29.00)
- label_chip_green_check (Z, 23.60–29.00) → EN: **PLAY-ACTION**
- section_chip_top_left_2 (screen, 21.00–29.00) → EN: **THE REVEAL**
- brand_chip_top_left (screen, 21.00–29.00) → EN: **SPORT IQ · PLAY-ACTION**

**VO EN:** It's play-action. The QB kept the ball. The linebackers stepped forward, and the window behind them opened.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 21.8 s throw; 22.6 s catch pop; 23.6 s freeze click

## S7 · Why it works, and when it doesn't · 29.00–35.00 s

**Camera:** top_down_tilted, target (38,50), FOV 52°, slow 8-degree orbit.

**Initial state (key actors):** ball holder None; QB (17,51); RB (29,46); Z (40.62,66.54); M (38.5,46.25); W (38.75,53.5); ball {'x': 25.8, 'y': 53.4, 'z_m': 0.11}. Freeze of master time 22.0 s. Ball in the air between QB and Z.

| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |
|---|---|---|---|---|---|---|
| 29.20 | highlight | M | — | — | 2.8 | Footprint trail: M's two steps forward (x 40 -> 36) glow orange; same for W. |
| 32.00 | highlight | Z | — | — | 3.0 | Window polygon pulses; ruler shows its depth. |

**Overlays:**
- footprints_orange (M,W, 29.20–35.00) → EN: **2 STEPS FORWARD**
- ground_zone_green_translucent (polygon:(41,30)(55,30)(55,70)(41,70), 32.00–35.00) → EN: **SPACE BEHIND**
- section_chip_top_left_2 (screen, 29.00–35.00) → EN: **WHY**
- brand_chip_top_left (screen, 29.00–35.00) → EN: **SPORT IQ · PLAY-ACTION**

**VO EN:** The fake only works if the run looks real. A disciplined linebacker may not bite.  

**Transition:** dark_dissolve_0.4s.  **Audio/SFX:** 29.0 s ambience ducks -12 dB

## S8 · Rule card + CTA · 35.00–42.00 s

**Camera:** top_down_tilted, target (38,50), FOV 52°, static; frozen field blurred behind 80% overlay.

**Initial state (key actors):** ball holder None; QB (17,51); RB (29,46); Z (40.62,66.54); M (38.5,46.25); W (38.75,53.5); ball {'x': 25.8, 'y': 53.4, 'z_m': 0.11}. Freeze of master time 22.0 s.

**Overlays:**
- title_card (screen, 35.10–42.00) → EN: **PLAY-ACTION**
- rule_line_1 (screen, 35.60–42.00) → EN: **The fake may move a defender**
- rule_line_2 (screen, 36.20–42.00) → EN: **The QB still reads the coverage**
- rule_line_3 (screen, 36.80–42.00) → EN: **…and protects the ball**
- cta_chip (screen, 39.40–42.00) → EN: **Would you bite on the run fake?**
- section_chip_top_left_2 (screen, 35.00–42.00) → EN: **KEY PRINCIPLE**
- brand_chip_top_left (screen, 35.00–42.00) → EN: **SPORT IQ · PLAY-ACTION**

**VO EN:** One fake can move a defender. The quarterback still has to read the coverage. Would you bite on the run fake?  

**Transition:** end.  **Audio/SFX:** 35.6 s soft UI tick per rule line

## Risks per scene

- **S1:** Hook freeze = still of S6 at 19.0 s, LBs stepping forward and the ball still with the QB.
- **S3:** Handoff at 9.2 s is a hand-to-hand exchange in the backfield, not a pass.
- **S4:** Rewind must end in the exact S2 pre-snap state.
- **S5:** Same handoff look as S3; the QB keeps the ball (fake). Prediction pause card stays on screen until 21.0.
- **S6:** Throw 21.8 → catch 22.6 behind the LBs at (43.4,58.5); window highlight between LBs and safeties. No touchdown shown.
- **S7:** Must state the limit: a disciplined linebacker may not bite; protection and coverage still matter.
