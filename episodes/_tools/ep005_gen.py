"""EP005 · american_football · Play-Action: One Step That Opens a Window · multisport-en (EN only)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pitchlib
from pitchlib import *
OUT, REPO = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
# Window of the field: x 0-100 = 50 yards (15 yd behind the line of scrimmage to 35 yd beyond). y 0-100 = sideline to sideline (53.33 yd).
pitchlib.PITCH_M = (45.72, 48.77)
pitchlib.PLAYER_LIMIT = 9.5
pitchlib.BALL_LIMIT = 30.0
LOS = 30.0   # line of scrimmage at x = 30 (1 yard = 2 x-units; 1 yard = 1.875 y-units)

teams = [{"id": "O", "name_en": "Offense", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "D", "name_en": "Defense", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]
def A(id, team, en, x, y): return {"id": id, "team": team, "role_en": en, "initial_position": {"x": x, "y": y}}
players = [
 A("QB","O","Quarterback (shotgun, 5 yd deep)",20,50), A("RB","O","Running back (offset left of QB)",20,44),
 A("C","O","Center",29.5,50), A("LG","O","Left guard",29.5,45.5), A("RG","O","Right guard",29.5,54.5), A("LT","O","Left tackle",29.5,41), A("RT","O","Right tackle",29.5,59),
 A("TE","O","Tight end (right, on the line)",29.5,63.5), A("X","O","Wide receiver, left (split end)",29.5,8), A("H","O","Slot receiver, left",28,28),
 A("Z","O","Wide receiver, right (flanker) - runs the CROSSING ROUTE",28,84),
 A("DE1","D","Defensive end (left of offense)",31,38), A("DT1","D","Defensive tackle",31,47), A("DT2","D","Defensive tackle",31,53), A("DE2","D","Defensive end (right of offense)",31,64.5),
 A("M","D","Middle linebacker - KEY DEFENDER 1",40,46), A("W","D","Weak-side linebacker - KEY DEFENDER 2",40,56),
 A("CB1","D","Cornerback on X",37,8), A("NB","D","Nickel back on H",38,28), A("CB2","D","Cornerback on Z",37,84),
 A("FS","D","Free safety (deep)",54,40), A("SS","D","Strong safety (deep)",54,62),
]
ORDER = [p["id"] for p in players]
PIDS = set(ORDER)
INIT = {p["id"]: (p["initial_position"]["x"], p["initial_position"]["y"]) for p in players}
BALL0 = (30.2, 50)
CAM = {"type": "top_down_tilted", "position_desc": "High above and behind the offense, ~60 deg down, looking +x. Frame x 12-62 (LOS in lower third).",
       "target": {"x": 38, "y": 50}, "fov_deg_vertical": 52, "movement": "static"}
def S(id, name, a, b, cam, init, events, overlays, vo, cues, transition="cut", sfx=(), **kw):
    d = {"id": id, "name": name, "start_sec": a, "end_sec": b, "camera": cam, "initial_state": init, "events": events, "overlays": overlays,
         "voiceover_en": vo, "caption_cues_en": cues, "transition": transition, "sfx": list(sfx)}
    d.update(kw); return d
def st0(**kw): return mk_state(INIT, "C", BALL0, **kw)

def line_play(t, pass_pro):
    """Offensive line + defensive line at the snap. Run: OL drive 1 yd forward. Play-action: same first step (run look), never past +1 yd."""
    out = []
    for ol, dl in (("LT", "DE1"), ("LG", "DT1"), ("RG", "DT2"), ("RT", "DE2")):
        x0, y0 = INIT[ol]; dx0, dy0 = INIT[dl]
        out.append(ev(t, "run_block_look" if pass_pro else "drive_block", ol, (x0, y0), (31, y0), 0.6, notes=("Run-look first step, then holds at the line (no further than 1 yd) and pass-protects." if pass_pro else "Drive block.")))
        out.append(ev(t, "engage", dl, (dx0, dy0), (31.6, dy0), 0.6, notes="Engages the blocker at the line."))
    out.append(ev(t, "snap", "C", BALL0, (20.6, 50), 0.3, target="QB", notes="Shotgun snap to QB."))
    return out

# ---------- S2 pre-snap (3-8)
s2 = S("S2", "Pre-snap: same formation, watch the linebackers", 3.0, 8.0, CAM, st0(),
 [ev(3.2, "pre_snap_set", None, dur=4.8, notes="Everyone set. QB scans. No motion (keeps both plays identical).")],
 [ov1(3.4, 8.0, "label_chip_orange_ring", "LINEBACKERS", "M,W"), ov1(4.6, 8.0, "ground_zone_translucent_white", "THE WINDOW", "polygon:(42,30)(52,30)(52,70)(42,70)"),
  ov1(3.4, 8.0, "line_of_scrimmage", "", "x=30")],
 "Same formation every time. Watch the two linebackers. On a run, their job is to attack the line.",
 [cue(3.2, 5.0, "Same formation every time."), cue(5.0, 6.4, "Watch the two linebackers."), cue(6.4, 7.9, "On a run, their job is to attack the line.")],
 sfx=[{"time_sec": 3.0, "desc": "crowd murmur, cadence call (generic, no team words)"}])

# ---------- S3 run (8-15)
s3 = S("S3", "The run: linebackers fill the gap", 8.0, 15.0, {**CAM, "movement": "follow ball, 0.2 s lag"}, st0(),
 line_play(8.5, False) + [
  ev(8.8, "mesh", "RB", (20, 44), (21, 48), 0.4, notes="RB to the mesh point."),
  ev(9.2, "handoff", "QB", (20.6, 50), (21, 48), 0.1, target="RB", notes="Real handoff. New ball holder: RB."),
  ev(9.3, "inside_run", "RB", (21, 48), (33, 46), 1.5, notes="Inside run between C and LG."),
  ev(9.1, "fill_gap", "M", (40, 46), (34, 46), 1.0, notes="Downhill: fills the A-gap."),
  ev(9.1, "fill_gap", "W", (40, 56), (35, 50), 1.0, notes="Fills behind the DT."),
  ev(9.3, "step_up_support", "SS", (54, 62), (50, 58), 1.2), ev(9.3, "step_up_support", "FS", (54, 40), (50, 44), 1.2),
  ev(10.8, "freeze_frame", None, dur=4.2, notes="Freeze at first contact (10.8 s). No tackle animation."),
 ],
 [ov1(9.2, 15.0, "label_chip_white", "RUN", "RB"), ov1(10.8, 15.0, "label_chip_green_check", "GAP FILLED", "M")],
 "On the run, they step up and fill the gap. Good defense.",
 [cue(8.6, 11.0, "On the run, they step up and fill the gap."), cue(11.0, 12.6, "Good defense.")],
 transition="rewind_effect", sfx=[{"time_sec": 8.5, "desc": "snap thud + pads"}, {"time_sec": 10.8, "desc": "freeze click"}])

s4 = S("S4", "Rewind: same snap", 15.0, 17.5, {**CAM, "movement": "static"}, mk_state(end_positions(s3), "RB", (31.5, 46.2)),
 [ev(15.0, "rewind", None, dur=2.5, notes="Reverse S3 to master 8.0 s. Ends EXACTLY at restore_state_at_end.")],
 [ov1(15.0, 17.5, "rewind_chevrons_center", "SAME SNAP", "screen")],
 "Same snap.", [cue(15.2, 16.8, "Same snap.")],
 restore_state_at_end=st0(restored_from_time_sec=8.0), sfx=[{"time_sec": 15.0, "desc": "rewind whoosh"}])

# ---------- S5 play-action up to the prediction pause (17.5-21)
s5 = S("S5", "Same handoff look - pause and predict", 17.5, 21.0, {**CAM, "movement": "static"}, st0(),
 line_play(18.0, True) + [
  ev(18.3, "mesh_fake", "RB", (20, 44), (21, 48), 0.4, notes="Same path as the real handoff."),
  ev(18.3, "ride_fake", "QB", (20.6, 50), (20.3, 49.5), 0.5, notes="QB extends the ball to the RB's belly and pulls it back at 18.8 s. QB KEEPS the ball."),
  ev(18.8, "fake_run", "RB", (21, 48), (29, 46), 1.0, notes="RB carries out the fake with empty hands, then stays in to block."),
  ev(18.4, "bite", "M", (40, 46), (36, 46.5), 0.8, notes="Reads run: two steps downhill."),
  ev(18.4, "bite", "W", (40, 56), (36.5, 53), 0.8, notes="Same."),
  ev(18.8, "drop_after_fake", "QB", (20.3, 49.5), (17, 51), 0.6, notes="Turns his back to the defense after the fake, then sets."),
  ev(18.0, "stem", "Z", (28, 84), (36, 80), 1.4, notes="Vertical stem, sells a go route."),
  ev(18.0, "backpedal", "CB2", (37, 84), (37, 80), 1.4), ev(18.0, "hold_depth", "SS", (54, 62), (57, 62), 1.4, notes="Safeties stay deep."),
  ev(18.0, "hold_depth", "FS", (54, 40), (57, 40), 1.4),
  ev(19.4, "freeze_frame", None, dur=1.6, notes="PREDICTION PAUSE 19.4-21.0 s. Full freeze; question chip."),
 ],
 [ov1(19.4, 21.0, "question_card_center", "RUN OR PASS?", "screen"), ov1(19.4, 21.0, "pause_icon", "", "screen")],
 "Same snap, same handoff look. Run or pass? Decide now.",
 [cue(17.6, 19.4, "Same snap, same handoff look."), cue(19.4, 20.9, "Run or pass? Decide now.")],
 transition="unfreeze", sfx=[{"time_sec": 18.0, "desc": "snap thud"}, {"time_sec": 19.4, "desc": "pause tick"}])

# ---------- S6 reveal (21-29)
P5 = end_positions(s5)
s6 = S("S6", "Reveal: the window behind the linebackers", 21.0, 29.0, {**CAM, "movement": "follow ball, 0.2 s lag; ease to frame Z by 22.4 s"},
 mk_state(P5, "QB", (17.3, 51)),
 [ev(21.0, "cross", "Z", (36, 80), (48, 45), 2.6, notes="Deep crossing route right-to-left, BEHIND the linebackers and IN FRONT of the safeties."),
  ev(21.0, "trail", "CB2", (37, 80), (46, 49), 2.6, notes="Trails Z by ~1.5 yd."),
  ev(21.4, "recover_depth", "M", (36, 46.5), (41, 46), 1.2, notes="Realises it is a pass and turns back. Late."),
  ev(21.4, "recover_depth", "W", (36.5, 53), (41, 54), 1.2),
  ev(21.8, "throw", "QB", (17.3, 51), (43.4, 58.5), 0.8, target="Z", notes="Feet set, throws over the linebackers into the window. Arrives 22.6 s."),
  ev(22.6, "catch", "Z", (43.4, 58.5), (43.4, 58.5), 0.0, notes="Catch between linebacker level (x~41) and safety level (x~57). New ball holder: Z. Z keeps running on the cross path."),
  ev(23.6, "freeze_frame", None, dur=5.4, notes="Freeze 23.6-29.0 s. No touchdown, no tackle shown."),
 ],
 [ov1(21.0, 29.0, "ground_zone_green_translucent", "THE WINDOW", "polygon:(41,30)(55,30)(55,70)(41,70)"),
  ov1(21.8, 22.6, "pass_line_solid_green", "", "QB->Z"), ov1(21.0, 29.0, "run_line_dashed_green", "", "Z path"),
  ov1(23.6, 29.0, "label_chip_green_check", "PLAY-ACTION", "Z")],
 "It's play-action. The QB kept the ball. The linebackers stepped forward, and the window behind them opened.",
 [cue(21.1, 22.6, "It's play-action."), cue(22.6, 24.0, "The QB kept the ball."), cue(24.0, 26.0, "The linebackers stepped forward,"), cue(26.0, 28.4, "and the window behind them opened.")],
 transition="dark_dissolve_0.4s", sfx=[{"time_sec": 21.8, "desc": "throw"}, {"time_sec": 22.6, "desc": "catch pop"}, {"time_sec": 23.6, "desc": "freeze click"}])

# ---------- S7 why + limit (29-35): freeze at 22.0 (ball in the air)
FZ = {pid: pos_at(s6, pid, 22.0) for pid in ORDER}
s7 = S("S7", "Why it works, and when it doesn't", 29.0, 35.0, {**CAM, "movement": "slow 8-degree orbit"},
 mk_state(FZ, None, (25.8, 53.4), freeze_of_master_time_sec=22.0, note="Ball in the air between QB and Z."),
 [ev(29.2, "highlight", "M", dur=2.8, notes="Footprint trail: M's two steps forward (x 40 -> 36) glow orange; same for W."),
  ev(32.0, "highlight", "Z", dur=3.0, notes="Window polygon pulses; ruler shows its depth.")],
 [ov1(29.2, 35.0, "footprints_orange", "2 STEPS FORWARD", "M,W"), ov1(32.0, 35.0, "ground_zone_green_translucent", "SPACE BEHIND", "polygon:(41,30)(55,30)(55,70)(41,70)")],
 "The fake only works if the run looks real. A disciplined linebacker who reads his key may not bite.",
 [cue(29.2, 31.2, "The fake only works"), cue(31.2, 32.6, "if the run looks real."), cue(32.6, 34.9, "A disciplined linebacker may not bite.")],
 transition="dark_dissolve_0.4s", sfx=[{"time_sec": 29.0, "desc": "ambience ducks -12 dB"}])
# keep captions == VO
s7["voiceover_en"] = "The fake only works if the run looks real. A disciplined linebacker may not bite."

s8 = S("S8", "Rule card + CTA", 35.0, 42.0, {**CAM, "movement": "static; frozen field blurred behind 80% overlay"},
 mk_state(FZ, None, (25.8, 53.4), freeze_of_master_time_sec=22.0), [],
 [ov1(35.1, 42.0, "title_card", "PLAY-ACTION", "screen"),
  ov1(35.6, 42.0, "rule_line_1", "The fake may move a defender", "screen"),
  ov1(36.2, 42.0, "rule_line_2", "The QB still reads the coverage", "screen"),
  ov1(36.8, 42.0, "rule_line_3", "…and protects the ball", "screen"),
  ov1(39.4, 42.0, "cta_chip", "Would you bite on the run fake?", "screen")],
 "One fake can move a defender. The quarterback still has to read the coverage. Would you bite on the run fake?",
 [cue(35.2, 37.0, "One fake can move a defender."), cue(37.0, 38.0, "The quarterback still"), cue(38.0, 39.4, "has to read the coverage."), cue(39.4, 41.6, "Would you bite on the run fake?")],
 transition="end", sfx=[{"time_sec": 35.6, "desc": "soft UI tick per rule line"}])

scenes = [None, s2, s3, s4, s5, s6, s7, s8]
HK = {pid: pos_at(s5, pid, 19.0) for pid in ORDER}
s1 = S("S1", "Hook: linebacker forward, ball backward", 0.0, 3.0, {**CAM, "movement": "slow push-in 5% on M and W"},
 mk_state(HK, "QB", (18.5, 50.6), freeze_of_master_time_sec=19.0, note="Preview: exact state of S5 at 19.0 s (fake done, QB dropping, linebackers stepping up)."),
 [ev(0.3, "highlight", "M", dur=2.7, notes="Orange arrow on M/W pointing forward (+x... toward the offense, i.e. -x on screen); blue arrow on the ball pointing back.")],
 [ov1(0.0, 3.0, "brand_chip_top_left", "SPORT IQ · PLAY-ACTION", "screen"),
  ov1(0.3, 3.0, "arrow_orange", "FORWARD", "M,W"), ov1(0.9, 3.0, "arrow_blue", "BACKWARD", "ball")],
 "Why did the linebacker step forward when the ball went backward?",
 [cue(0.1, 1.6, "Why did the linebacker step forward"), cue(1.6, 2.95, "when the ball went backward?")],
 sfx=[{"time_sec": 0.0, "desc": "crowd murmur"}, {"time_sec": 2.7, "desc": "short riser"}])
scenes[0] = s1

SECTION = {"S1": "THE QUESTION", "S2": "PRE-SNAP", "S3": "THE RUN", "S4": "REWIND", "S5": "PAUSE & PREDICT", "S6": "THE REVEAL", "S7": "WHY", "S8": "KEY PRINCIPLE"}
for sc in scenes:
    sc["overlays"].append(ov1(sc["start_sec"], sc["end_sec"], "section_chip_top_left_2", SECTION[sc["id"]], "screen"))
    if sc["id"] != "S1": sc["overlays"].append(ov1(sc["start_sec"], sc["end_sec"], "brand_chip_top_left", "SPORT IQ · PLAY-ACTION", "screen"))

prod = {"episode_id": "EP005", "title_en": "Play-Action: One Step That Opens a Window", "status": "SCRIPT_READY", "version": "v01",
 "sport": "american_football", "visual_format": "run vs play-action from identical pre-snap, with prediction pause", "duration_sec": 42.0, "fps": 30, "width": 1080, "height": 1920,
 "coordinate_system": {"units": "normalized 0-100 over a 50-yard window of the field", "x": "0 = 15 yd behind the line of scrimmage, 100 = 35 yd beyond it; the offense attacks +x; LOS at x = 30; 1 yd = 2 x-units",
   "y": "0 = left sideline, 100 = right sideline, as seen by the offense (field width 53.33 yd; 1 yd = 1.875 y-units)", "size_m": {"x": 45.72, "y": 48.77},
   "landmarks": "LOS x=30; hash marks drawn per level chosen by the adapter (NFL hashes y~45.3/54.7); yard lines every 5 yd (10 x-units)",
   "z": "ball height not specified except the throw (spiral arc, apex ~4 m)"},
 "teams": teams, "players": players, "scenes": scenes,
 "audio": {"voiceover": {"en": {"style": "calm analyst, curious; ~150 wpm; real pause at the prediction card", "accent": "American or international English", "source_status": "PENDING: licensed TTS or human VO"},
                         "pronunciation": [{"term": "play-action", "note": "PLAY-AK-shun"}], "word_count": {"en": None}},
           "music": {"suggestion": "drum-led pulse, drops to silence for the 1.6 s prediction pause", "status": "PENDING: original or licensed"},
           "sfx_status": "PENDING: original or licensed", "mix_target": "-14 LUFS integrated, true peak <= -1.5 dBTP"},
 "assets": {"required": [{"name": "gridiron adapter (turf, yard lines every 5 yd, hashes, LOS line) built from coordinate_system", "status": "to be built in engine/ (original)"},
                         {"name": "player rig with helmets/pads in generic team colours: stance, snap, block, handoff/fake, drop, throw, catch, backpedal", "status": "to be built (original)"},
                         {"name": "font", "status": "PENDING: open licence (OFL)"}],
            "do_not_use": ["NFL/NCAA/team logos, uniforms or names", "real player likenesses", "broadcast footage", "real team playbook diagrams", "third-party music"]},
 "qa_checks": ["JSON validates against docs/PRODUCTION_CONTRACT.md v3 (EN only, multisport-en)",
   "S3 and S5 start from IDENTICAL pre-snap state; snap, OL first step and RB path identical until 18.8 s (fake)",
   "QB never releases the ball in S5; handoff in S3 is real (holder RB), fake in S5 (holder QB)",
   "Offensive linemen never more than 1 yd (2 x-units) beyond the LOS on the pass play",
   "Z catches between linebacker depth and safety depth; no touchdown, no tackle, no injury shown",
   "Prediction pause 19.4-21.0 s is a full freeze with the question card",
   "Generic uniforms; no league or team marks; simulated play, not a real playbook",
   "English only; captions <= 42 chars per cue, safe area y 250-1500 px"]}
prod = to_v3(prod, football=False, initial_state={"ball_holder": "C", "ball_position": {"x": BALL0[0], "y": BALL0[1], "z_m": 0.1}, "positions": "players[].initial_position", "down_distance": "illustrative 1st & 10, not shown on screen"})
finish(prod, PIDS, OUT, REPO, continuity_skip=("S2",))
