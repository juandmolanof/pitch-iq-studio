"""EP004 · basketball · The Second Defender Decides the Pick-and-Roll · multisport-en (EN only)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pitchlib
from pitchlib import *
OUT, REPO = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
pitchlib.PITCH_M = (14.33, 15.24)   # half court: half-court line -> baseline 14.33 m, sideline -> sideline 15.24 m (NBA dimensions)
pitchlib.PLAYER_LIMIT = 8.0

teams = [{"id": "O", "name_en": "Offense", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "X", "name_en": "Defense", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]
def A(id, team, en, x, y): return {"id": id, "team": team, "role_en": en, "initial_position": {"x": x, "y": y}}
players = [
 A("O1","O","Ball handler (point guard)",30,50), A("O5","O","Screener (center) - sets the screen, then rolls",52,62),
 A("O2","O","Left corner shooter (spacing, faded 40%)",80,6), A("O3","O","Right corner shooter (spacing, faded 40%)",80,94), A("O4","O","Left wing (spacing, faded 40%)",46,12),
 A("X1","X","On-ball defender (guards O1)",35,50), A("X5","X","SECOND DEFENDER: guards the screener O5",56,60),
 A("X2","X","Guards O2 (faded 40%)",75,12), A("X3","X","Guards O3 (faded 40%; helps in branch B)",76,88), A("X4","X","Guards O4 (faded 40%)",50,18),
]
PIDS = {p["id"] for p in players}
INIT = {p["id"]: (p["initial_position"]["x"], p["initial_position"]["y"]) for p in players}
RIM = (88.8, 50)
CAM = {"type": "overhead_tilted", "position_desc": "High behind the offense at half court, tilted ~55 deg down, looking toward the basket (+x). Frame: x 25-92, full width.",
       "target": {"x": 55, "y": 55}, "fov_deg_vertical": 50, "movement": "static"}
def st(pos=None, holder="O1", ball=(30.8, 50), **kw):
    p = dict(INIT); p.update(pos or {}); return mk_state(p, holder, ball, **kw)
def S(id, name, a, b, cam, init, events, overlays, vo, cues, transition="cut", sfx=(), **kw):
    d = {"id": id, "name": name, "start_sec": a, "end_sec": b, "camera": cam, "initial_state": init, "events": events, "overlays": overlays,
         "voiceover_en": vo, "caption_cues_en": cues, "transition": transition, "sfx": list(sfx)}
    d.update(kw); return d

# S2 setup: the screen is set (3-8)
s2 = S("S2", "Setup: two defenders, one decides", 3.0, 8.0, CAM, st(),
 [ev(3.2, "dribble_in_place", "O1", notes="O1 holds the ball at the top, live dribble, eyes up."),
  ev(4.0, "set_screen", "O5", (52, 62), (36, 55.5), 1.2, notes="O5 sprints up and sets a screen on X1's right hip. Arrives 5.2 s and is STATIONARY from then on (legal screen)."),
  ev(4.0, "follow_to_level", "X5", (56, 60), (44, 57), 1.2, notes="X5 follows O5 up to a neutral spot, two steps below the screen."),
 ],
 [ov1(3.2, 8.0, "label_chip_white", "BALL HANDLER", "O1"), ov1(4.2, 8.0, "label_chip_white", "SCREENER", "O5"),
  ov1(5.4, 8.0, "label_chip_orange_ring", "SECOND DEFENDER", "X5"), ov1(5.2, 8.0, "screen_marker", "", "O5")],
 "Two defenders guard the pick-and-roll. The second one decides it.",
 [cue(3.2, 5.4, "Two defenders guard the pick-and-roll."), cue(5.4, 7.6, "The second one decides it.")],
 sfx=[{"time_sec": 3.0, "desc": "ball dribble loop (gym ambience)"}, {"time_sec": 5.2, "desc": "sneaker squeak as screen is set"}])
SET = end_positions(s2)

def branch_common(t0):
    return [ev(t0 + 0.2, "drive_off_screen", "O1", (30, 50), (38, 63), 0.7, notes="O1 uses the screen to his right, tight to O5's hip."),
            ev(t0 + 0.2, "into_screen", "X1", (35, 50), (36.5, 53.5), 0.6, notes="X1 runs into the screen (contact on O5's chest) and has to go over it.")]

# S3 mistake (8-13): X5 steps up, O1 shoots anyway
s3 = S("S3", "Mistake: shoots without reading the second defender", 8.0, 13.0, {**CAM, "movement": "slight push-in on O1"}, mk_state(SET, "O1", (30.8, 50)),
 branch_common(8.0) + [
  ev(8.4, "step_up_hedge", "X5", (44, 57), (41.5, 62.5), 0.8, notes="X5 steps up into O1's path (show/hedge)."),
  ev(8.8, "trail_over_screen", "X1", (36.5, 53.5), (35.5, 58), 0.8, notes="X1 recovers over the top."),
  ev(8.6, "roll", "O5", (36, 55.5), (62, 54), 1.4, notes="O5 rolls to the rim. Nobody is with him."),
  ev(9.3, "jump_shot", "O1", (38, 63), RIM, 1.0, notes="Pull-up jumper with X5's hand up ~0.5 m away. FREEZE at 9.6 s (ball just released, outcome never shown)."),
  ev(9.6, "freeze_frame", None, dur=3.4, notes="Hold 9.6-13.0 s."),
 ],
 [ov1(9.6, 13.0, "red_x_icon_and_ring", "CONTESTED", "O1"), ov1(9.8, 13.0, "label_chip_green_faded", "OPEN", "O5"), ov1(8.6, 10.0, "run_line_dashed_white", "", "O5 path")],
 "He shoots without reading him. The second defender already stepped up.",
 [cue(8.2, 10.2, "He shoots without reading him."), cue(10.2, 12.6, "The second defender already stepped up.")],
 transition="rewind_effect", sfx=[{"time_sec": 9.3, "desc": "shot release"}, {"time_sec": 9.6, "desc": "freeze click + short negative tone"}])

# S1 hook = static freeze of the S3 shot (0-3)
HOOK = {pid: pos_at(s3, pid, 9.6) for pid in [p["id"] for p in players]}
s1 = S("S1", "Hook: the screen worked, the shot is wrong", 0.0, 3.0, {**CAM, "movement": "slow push-in 5% on O1"},
 mk_state(HOOK, None, (38.6, 62.8), freeze_of_master_time_sec=9.6, note="Preview: exact state of S3 at 9.6 s (shot just released)."),
 [ev(0.3, "highlight", "O5", dur=2.7, notes="Green check over the screen. Red X over the shot.")],
 [ov1(0.0, 3.0, "brand_chip_top_left", "SPORT IQ · PICK-AND-ROLL", "screen"),
  ov1(0.3, 3.0, "label_chip_green_check", "SCREEN ✓", "O5"), ov1(1.2, 3.0, "label_chip_red_x", "SHOT ✗", "O1")],
 "The screen worked. Why is the shot still wrong?",
 [cue(0.2, 1.3, "The screen worked."), cue(1.3, 2.9, "Why is the shot still wrong?")],
 sfx=[{"time_sec": 0.0, "desc": "gym ambience, dribble echo"}, {"time_sec": 2.7, "desc": "short riser"}])

s4 = S("S4", "Rewind to the screen", 13.0, 15.0, {**CAM, "movement": "ease back to S2 framing"},
 mk_state(end_positions(s3), None, (38.6, 62.8)),
 [ev(13.0, "rewind", None, dur=2.0, notes="Reverse S3 (12.99 -> 8.0 s master) at ~2.5x with rewind treatment. Ends EXACTLY at restore_state_at_end (screen set, O1 with the ball).")],
 [ov1(13.0, 15.0, "rewind_chevrons_center", "REWIND", "screen")],
 "Rewind.", [cue(13.2, 14.6, "Rewind.")],
 restore_state_at_end=mk_state(SET, "O1", (30.8, 50), restored_from_time_sec=8.0), sfx=[{"time_sec": 13.0, "desc": "rewind whoosh"}])

# S5 branch A drop (15-22)
s5 = S("S5", "Branch A: the second defender drops -> pull-up space", 15.0, 22.0, {**CAM, "movement": "follow ball, 0.15 s lag"}, mk_state(SET, "O1", (30.8, 50)),
 branch_common(15.0) + [
  ev(15.3, "drop", "X5", (44, 57), (62, 55), 1.2, notes="X5 backs up toward the rim (drop): protects the paint and the roll."),
  ev(15.8, "chase_over", "X1", (36.5, 53.5), (44, 60), 1.6, notes="X1 chases over the screen, a step behind O1."),
  ev(15.6, "roll", "O5", (36, 55.5), (66, 53), 1.6, notes="O5 rolls; X5 stays between him and the ball."),
  ev(15.9, "drive", "O1", (38, 63), (48, 60), 1.1, notes="O1 attacks the open space in front of X5."),
  ev(17.1, "jump_shot", "O1", (48, 60), RIM, 1.0, notes="Open pull-up ~6 m from the rim (inside the arc). X5 ~2 m away. FREEZE at 17.4 s, outcome never shown."),
  ev(17.4, "freeze_frame", None, dur=4.6, notes="Hold 17.4-22.0 s."),
 ],
 [ov1(15.4, 22.0, "label_chip_orange", "DROPS", "X5"), ov1(15.6, 22.0, "ground_zone_green_translucent", "SPACE", "polygon:(44,55)(56,55)(56,66)(44,66)"),
  ov1(17.4, 22.0, "label_chip_green_check", "PULL UP", "O1")],
 "Branch A: he drops back to protect the rim. The space is in front of him. Pull up.",
 [cue(15.1, 16.2, "Branch A:"), cue(16.2, 18.0, "he drops back to protect the rim."), cue(18.0, 19.8, "The space is in front of him."), cue(19.8, 21.0, "Pull up.")],
 transition="cut", sfx=[{"time_sec": 17.1, "desc": "shot release"}, {"time_sec": 17.4, "desc": "freeze click"}])

s6 = S("S6", "Reset: same screen", 22.0, 24.0, {**CAM, "movement": "ease back to S2 framing"}, mk_state(end_positions(s5), None, (49, 59.7)),
 [ev(22.0, "rewind", None, dur=2.0, notes="Reverse S5 to master 15.0 s. Ends EXACTLY at restore_state_at_end.")],
 [ov1(22.0, 24.0, "rewind_chevrons_center", "SAME SCREEN", "screen")],
 "Same screen.", [cue(22.2, 23.6, "Same screen.")],
 restore_state_at_end=mk_state(SET, "O1", (30.8, 50), restored_from_time_sec=15.0), sfx=[{"time_sec": 22.0, "desc": "rewind whoosh"}])

# S7 branch B step up (24-32)
s7 = S("S7", "Branch B: the second defender steps up -> hit the roll", 24.0, 32.0, {**CAM, "movement": "follow ball, 0.15 s lag"}, mk_state(SET, "O1", (30.8, 50)),
 branch_common(24.0) + [
  ev(24.4, "step_up_hedge", "X5", (44, 57), (41.5, 62.5), 0.8, notes="X5 steps up into O1's path. Same move as S3."),
  ev(24.8, "trail_over_screen", "X1", (36.5, 53.5), (37.5, 61), 1.0, notes="X1 recovers: two defenders are now on the ball."),
  ev(25.0, "retreat_dribble", "O1", (38, 63), (36, 65), 0.5, notes="O1 protects the dribble and keeps his eyes up."),
  ev(24.6, "roll", "O5", (36, 55.5), (64, 54), 1.6, notes="O5 rolls into the lane behind X5."),
  ev(25.8, "late_help", "X3", (76, 88), (70, 70), 1.2, notes="X3 tries to help from the corner, too late."),
  ev(25.8, "bounce_pass", "O1", (36, 65), (63.8, 54), 0.6, target="O5", notes="Bounce pass into O5's path. Arrives 26.4 s."),
  ev(26.4, "receive", "O5", (64, 54), (64, 54), 0.0, notes="O5 catches in the lane ~3.6 m from the rim. New ball holder: O5. FREEZE at 26.8 s; finish not shown."),
  ev(26.8, "freeze_frame", None, dur=5.2, notes="Hold 26.8-32.0 s."),
 ],
 [ov1(24.6, 32.0, "label_chip_orange", "STEPS UP", "X5"), ov1(25.0, 32.0, "two_on_ball_bracket", "2 ON THE BALL", "O1"),
  ov1(25.8, 26.4, "pass_line_solid_green", "", "O1->O5"), ov1(26.8, 32.0, "label_chip_green_check", "HIT THE ROLL", "O5")],
 "Branch B: he steps up. Now two defenders are on the ball, so your screener is open. Hit the roll.",
 [cue(24.1, 25.8, "Branch B: he steps up."), cue(25.8, 28.0, "Now two defenders are on the ball,"), cue(28.0, 29.8, "so your screener is open."), cue(29.8, 31.4, "Hit the roll.")],
 transition="dark_dissolve_0.4s", sfx=[{"time_sec": 25.8, "desc": "bounce pass thud"}, {"time_sec": 26.8, "desc": "freeze click"}])

FZ = {pid: pos_at(s7, pid, 26.8) for pid in [p["id"] for p in players]}
s8 = S("S8", "Rule card + CTA", 32.0, 38.0, {**CAM, "movement": "static; frozen court blurred behind 80% overlay"},
 mk_state(FZ, "O5", (64, 54), freeze_of_master_time_sec=26.8), [],
 [ov1(32.1, 38.0, "title_card", "THE SCREEN CREATES A DECISION", "screen"),
  ov1(32.6, 38.0, "rule_line_1", "Second defender drops → pull up", "screen"),
  ov1(33.2, 38.0, "rule_line_2", "Second defender steps up → hit the roll", "screen"),
  ov1(35.6, 38.0, "cta_chip", "Which defender would you read first?", "screen")],
 "The screen doesn't give you the answer. The second defender does. Which defender would you read first?",
 [cue(32.1, 34.0, "The screen doesn't give you the answer."), cue(34.0, 35.6, "The second defender does."), cue(35.6, 37.8, "Which defender would you read first?")],
 transition="end", sfx=[{"time_sec": 32.6, "desc": "soft UI tick per rule line"}])

scenes = [s1, s2, s3, s4, s5, s6, s7, s8]
SECTION = {"S1": "THE QUESTION", "S2": "THE SETUP", "S3": "THE MISTAKE", "S4": "REWIND", "S5": "A · DROP", "S6": "SAME SCREEN", "S7": "B · STEP UP", "S8": "KEY PRINCIPLE"}
for sc in scenes:
    sc["overlays"].append(ov1(sc["start_sec"], sc["end_sec"], "section_chip_top_left_2", SECTION[sc["id"]], "screen"))
    if sc["id"] != "S1": sc["overlays"].append(ov1(sc["start_sec"], sc["end_sec"], "brand_chip_top_left", "SPORT IQ · PICK-AND-ROLL", "screen"))

prod = {"episode_id": "EP004", "title_en": "The Second Defender Decides the Pick-and-Roll", "status": "SCRIPT_READY", "version": "v01",
 "sport": "basketball", "visual_format": "A/B branching from identical setup (+ mistake first)", "duration_sec": 38.0, "fps": 30, "width": 1080, "height": 1920,
 "coordinate_system": {"units": "normalized 0-100 over a HALF court", "x": "0 = half-court line, 100 = attacking baseline (offense attacks +x)",
   "y": "0 = left sideline, 100 = right sideline, as seen by the offense facing the basket", "size_m": {"x": 14.33, "y": 15.24},
   "conversion": "x_m = x*0.1433 from half-court line; y_m = y*0.1524 from left sideline",
   "landmarks": "rim centre (88.8,50); free-throw line x=59.5; lane (paint) y 34-66 from x=59.5 to 100; 3-pt arc radius 7.24 m around the rim (top of arc x~38.3); dimensions follow NBA court; FIBA courts are slightly smaller (adapter may scale)",
   "z": "ball height not specified except shots (arc to rim height 3.05 m)"},
 "teams": teams, "players": players,
 "scenes": scenes,
 "audio": {"voiceover": {"en": {"style": "calm coach, clear, ~150 wpm", "accent": "international English", "source_status": "PENDING: licensed TTS or human VO; record in licenses/"},
                         "pronunciation": [{"term": "pick-and-roll", "note": "said as one phrase"}], "word_count": {"en": None}},
           "music": {"suggestion": "light hip-hop-style beat without vocals; identical loop under A and B", "status": "PENDING: original or licensed"},
           "sfx_status": "PENDING: original or licensed (dribbles, squeaks, swish NOT used because outcomes are never shown)", "mix_target": "-14 LUFS integrated, true peak <= -1.5 dBTP"},
 "assets": {"required": [{"name": "basketball half-court adapter (floor, lines, hoop, backboard) built from coordinate_system landmarks", "status": "to be built in engine/ (original)"},
                         {"name": "player rig: dribble, screen stance, hedge/drop footwork, jump shot, bounce pass, catch", "status": "to be built (original)"},
                         {"name": "40% opacity 'faded' material for spacing players", "status": "to be built"}, {"name": "font", "status": "PENDING: open licence (OFL)"}],
            "do_not_use": ["NBA/FIBA/club logos or jerseys", "real player likenesses or names", "broadcast footage", "third-party music"]},
 "qa_checks": ["JSON validates against docs/PRODUCTION_CONTRACT.md v3 (EN only, multisport-en)",
   "O5 is stationary from 5.2 s until X1 contacts the screen (legal screen); no moving screen",
   "S3, S5 and S7 start from the IDENTICAL state (end of S2); rewinds S4/S6 end exactly on restore_state_at_end",
   "No made or missed shot is ever shown; freezes at 9.6, 17.4 and 26.8 s",
   "Drop branch: X5 stays between ball and roller; step-up branch: two defenders on the ball before the pass",
   "Spacing players O2-O4 / X2-X4 faded to 40% so the 2v2 reads clearly",
   "English only: no Spanish text, captions or VO anywhere (channel multisport-en)",
   "Captions <= 42 chars per cue, max 2 lines, safe area y 250-1500 px; re-align to real VO"]}
prod = to_v3(prod, football=False, initial_state={"ball_holder": "O1", "ball_position": {"x": 30.8, "y": 50, "z_m": 1.0}, "positions": "players[].initial_position"})
finish(prod, PIDS, OUT, REPO, continuity_skip=("S2",))
