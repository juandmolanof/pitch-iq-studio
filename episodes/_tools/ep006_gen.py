"""EP006 · formula_1 · The Undercut: Pass Without Overtaking on Track · multisport-en (EN only).
F1 is not a ball sport: actors are two cars, there is no ball and no possession."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pitchlib
from pitchlib import *
OUT, REPO = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
pitchlib.PITCH_M = (1.0, 1.0)      # schematic map, not to scale: speed checks are meaningless here
pitchlib.PLAYER_LIMIT = 1e9

teams = [{"id": "TA", "name_en": "Car A team (generic)", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF"},
         {"id": "TB", "name_en": "Car B team (generic)", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A"}]
players = [{"id": "CA", "team": "TA", "role_en": "Car A: the chasing car (undercuts)", "initial_position": {"x": 52, "y": 80}},
           {"id": "CB", "team": "TB", "role_en": "Car B: the leading car", "initial_position": {"x": 60, "y": 80}}]
ORDER = ["CA", "CB"]; PIDS = set(ORDER)
INIT = {"CA": (52, 80), "CB": (60, 80)}
CAM = {"type": "top_down_map", "position_desc": "Orthographic top-down of the schematic circuit in the TOP 55% of the frame; the bottom 45% holds the timing panel (two stacked time bars).",
       "target": {"x": 50, "y": 55}, "fov_deg_vertical": 0, "movement": "static"}
def S(id, name, a, b, init, events, overlays, vo, cues, transition="cut", sfx=(), cam=CAM, **kw):
    d = {"id": id, "name": name, "start_sec": a, "end_sec": b, "camera": cam, "initial_state": init, "events": events, "overlays": overlays,
         "voiceover_en": vo, "caption_cues_en": cues, "transition": transition, "sfx": list(sfx)}
    d.update(kw); return d
def cs(pos, **kw):
    return {"positions": {k: {"x": v[0], "y": v[1]} for k, v in pos.items()}, **kw}
def drive(t, car, a, b, dur, note): return ev(t, "drive", car, a, b, dur, notes=note)
def pit_sequence(t, car, tyre_note):
    return [ev(t, "pit_entry", car, (22, 80), (25, 90), 0.8, notes="Leaves the racing line into the pit lane (pit-lane speed limit applies)."),
            ev(t + 0.8, "pit_lane", car, (25, 90), (50, 90), 1.4, notes="Pit lane at the limited speed."),
            ev(t + 2.2, "pit_stop", car, (50, 90), (50, 90), 1.0, notes=f"Stationary tyre change. {tyre_note}"),
            ev(t + 3.2, "pit_lane", car, (50, 90), (75, 90), 1.4, notes="Pit lane at the limited speed."),
            ev(t + 4.6, "pit_exit", car, (75, 90), (84, 80), 0.8, notes="Rejoins the track at the end of the main straight.")]

s1 = S("S1", "Hook: both pit, the one behind ends up ahead", 0.0, 3.5, cs(INIT, tyres={"CA": "worn", "CB": "worn"}),
 [drive(0.0, "CB", (60, 80), (80, 80), 3.5, "Main straight, worn tyres."), drive(0.0, "CA", (52, 80), (72, 80), 3.5, "Right behind CB, cannot get alongside.")],
 [ov1(0.0, 3.5, "brand_chip_top_left", "SPORT IQ · F1 UNDERCUT", "screen"), ov1(0.3, 3.5, "gap_chip", "GAP 1.5 s", "CA-CB"),
  ov1(1.6, 3.5, "question_card_center", "BEHIND → AHEAD?", "screen")],
 "Both cars pit. The one behind comes out ahead. How?",
 [cue(0.2, 1.4, "Both cars pit."), cue(1.4, 2.6, "The one behind comes out ahead."), cue(2.6, 3.4, "How?")],
 sfx=[{"time_sec": 0.0, "desc": "engine pass-by (synthesised, generic; no real car sound)"}, {"time_sec": 3.2, "desc": "short riser"}])

s2 = S("S2", "Problem: stuck behind in dirty air", 3.5, 9.0, cs(end_positions(s1), tyres={"CA": "worn", "CB": "worn"}),
 [drive(3.5, "CB", (80, 80), (30, 80), 5.5, "Around the loop via the track polyline (right curve, top straight, hairpin, left curve)."),
  drive(3.5, "CA", (72, 80), (22, 80), 5.5, "Follows CB around the loop."),
  ev(6.0, "pass_attempt_fails", "CA", dur=0.8, notes="At the top-left hairpin (~(18,28)) CA pulls out, cannot get alongside, tucks back in. Turbulent-air ripples drawn behind CB."),
 ],
 [ov1(3.6, 9.0, "dirty_air_ripples", "DIRTY AIR", "behind CB"), ov1(6.0, 7.0, "red_x_icon", "NO WAY PAST", "CA"), ov1(3.6, 9.0, "gap_chip", "GAP 1.5 s", "CA-CB")],
 "Car A is quicker, but it's stuck behind. Passing on track isn't working.",
 [cue(3.6, 5.8, "Car A is quicker, but it's stuck behind."), cue(5.8, 8.4, "Passing on track isn't working.")],
 sfx=[{"time_sec": 6.0, "desc": "engine note lifts then backs off"}])

s3 = S("S3", "Undercut: Car A pits first", 9.0, 15.0, cs(end_positions(s2), tyres={"CA": "worn", "CB": "worn"}),
 pit_sequence(9.0, "CA", "CA gets NEW tyres.") + [
  drive(14.4, "CA", (84, 80), (88, 72), 0.6, "Out-lap begins on new tyres."),
  drive(9.0, "CB", (30, 80), (50, 20), 6.0, "CB stays out on worn tyres; now well ahead on the map because CA lost the pit time."),
 ],
 [ov1(9.0, 15.0, "time_bar_A", "CAR A · PIT LOSS", "panel top bar"), ov1(11.2, 12.2, "tyre_icon_new", "NEW TYRES", "CA"),
  ov1(9.0, 15.0, "time_bar_B", "CAR B · STAYS OUT", "panel bottom bar")],
 "So the team pits Car A first. It loses time in the pit lane.",
 [cue(9.1, 11.6, "So the team pits Car A first."), cue(11.6, 14.4, "It loses time in the pit lane.")],
 sfx=[{"time_sec": 11.2, "desc": "wheel-gun burst (synthesised)"}])

s4 = S("S4", "Fresh tyres vs worn tyres", 15.0, 23.0, cs(end_positions(s3), tyres={"CA": "new", "CB": "worn"}),
 [drive(15.0, "CA", (88, 72), (50, 20), 8.0, "Flying lap on new tyres (map speed schematic; the timing panel carries the gain)."),
  drive(15.0, "CB", (50, 20), (22, 80), 8.0, "Last lap on worn tyres before its own stop.")],
 [ov1(15.2, 23.0, "lap_compare_card", "SAME LAP · NEW TYRES vs WORN", "panel"),
  ov1(17.0, 23.0, "time_gain_counter", "CAR A GAINS 2.0 s", "panel top bar"),
  ov1(15.2, 23.0, "illustrative_tag", "ILLUSTRATIVE NUMBERS", "panel corner")],
 "But on new tyres, Car A laps much faster than Car B on worn ones.",
 [cue(15.2, 17.8, "But on new tyres,"), cue(17.8, 20.2, "Car A laps much faster"), cue(20.2, 22.6, "than Car B on worn ones.")],
 sfx=[{"time_sec": 17.0, "desc": "soft counter ticks"}])

s5 = S("S5", "Car B pits a lap later and comes out behind", 23.0, 30.0, cs(end_positions(s4), tyres={"CA": "new", "CB": "worn"}),
 pit_sequence(23.0, "CB", "CB gets new tyres.") + [
  drive(23.0, "CA", (50, 20), (90, 66), 5.4, "Keeps lapping. Passes the pit exit just before CB rejoins."),
  drive(28.4, "CA", (90, 66), (85, 40), 1.6, "Ahead."), drive(28.4, "CB", (84, 80), (90, 62), 1.6, "Rejoins right behind CA."),
 ],
 [ov1(23.0, 30.0, "time_bar_B", "CAR B · SAME PIT LOSS", "panel bottom bar"), ov1(28.4, 30.0, "position_swap_chip", "CAR A AHEAD · 0.5 s", "CA")],
 "Car B pits one lap later, loses the same time, and comes out behind.",
 [cue(23.1, 25.2, "Car B pits one lap later,"), cue(25.2, 27.0, "loses the same time,"), cue(27.0, 29.4, "and comes out behind.")],
 transition="flash_to_freeze", sfx=[{"time_sec": 25.2, "desc": "wheel-gun burst"}, {"time_sec": 28.4, "desc": "position-change chime"}])

FZ = end_positions(s5)
s6 = S("S6", "Why: the gain has to beat the gap", 30.0, 37.0, cs(FZ, tyres={"CA": "new", "CB": "new"}, freeze_of_master_time_sec=30.0),
 [ev(30.2, "highlight", None, dur=6.8, notes="Timing panel becomes an equation: GAP 1.5 s (orange bar) vs FRESH-TYRE GAIN 2.0 s (blue bar) -> CAR A AHEAD 0.5 s. Pit losses shown as two equal grey bars that cancel out.")],
 [ov1(30.2, 37.0, "equation_bars", "GAIN 2.0 s  >  GAP 1.5 s", "panel"), ov1(31.0, 37.0, "equal_bars_cancel", "PIT LOSS = PIT LOSS", "panel"),
  ov1(33.6, 37.0, "condition_chip", "+ CLEAN AIR ON REJOIN", "panel"), ov1(35.0, 37.0, "condition_chip", "LEADER CAN PIT NEXT LAP TO COVER", "panel"),
  ov1(30.2, 37.0, "illustrative_tag", "ILLUSTRATIVE NUMBERS", "panel corner")],
 "It only works if the fresh-tyre gain beats the gap, and Car A rejoins in clean air.",
 [cue(30.2, 32.8, "It only works if the fresh-tyre gain"), cue(32.8, 34.2, "beats the gap,"), cue(34.2, 36.6, "and Car A rejoins in clean air.")],
 transition="dark_dissolve_0.4s", sfx=[{"time_sec": 30.0, "desc": "freeze click"}])

s7 = S("S7", "Rule card + CTA", 37.0, 42.0, cs(FZ, freeze_of_master_time_sec=30.0), [],
 [ov1(37.1, 42.0, "title_card", "THE UNDERCUT", "screen"),
  ov1(37.5, 42.0, "rule_line_1", "Pit first · gain on new tyres", "screen"),
  ov1(38.0, 42.0, "rule_line_2", "Depends on pace, pit loss, traffic", "screen"),
  ov1(39.6, 42.0, "cta_chip", "When would you cover the undercut?", "screen")],
 "An undercut is a chance, not a guarantee. When would you cover it?",
 [cue(37.1, 39.4, "An undercut is a chance, not a guarantee."), cue(39.4, 41.6, "When would you cover it?")],
 transition="end", sfx=[{"time_sec": 37.5, "desc": "soft UI tick per rule line"}], cam={**CAM, "movement": "static; map dimmed 80%"})

scenes = [s1, s2, s3, s4, s5, s6, s7]
SECTION = {"S1": "THE QUESTION", "S2": "THE PROBLEM", "S3": "PIT FIRST", "S4": "NEW vs WORN", "S5": "THE SWAP", "S6": "WHY", "S7": "KEY PRINCIPLE"}
for sc in scenes:
    sc["overlays"].append(ov1(sc["start_sec"], sc["end_sec"], "section_chip_top_left_2", SECTION[sc["id"]], "screen"))
    if sc["id"] != "S1": sc["overlays"].append(ov1(sc["start_sec"], sc["end_sec"], "brand_chip_top_left", "SPORT IQ · F1 UNDERCUT", "screen"))

TRACK = [[15, 80], [85, 80], [92, 70], [92, 30], [85, 20], [25, 20], [15, 28], [12, 60], [15, 80]]
prod = {"episode_id": "EP006", "title_en": "The Undercut: Pass Without Overtaking on Track", "status": "SCRIPT_READY", "version": "v01",
 "sport": "formula_1", "visual_format": "schematic track map + stacked time bars", "duration_sec": 42.0, "fps": 30, "width": 1080, "height": 1920,
 "coordinate_system": {"units": "normalized 0-100 on a SCHEMATIC circuit map (not to scale, not a real circuit)",
   "x": "0 = left edge of the map, 100 = right edge", "y": "0 = top edge of the map, 100 = bottom edge (map occupies the top 55% of the frame)",
   "track_polyline_clockwise_on_screen": TRACK, "direction": "cars run left-to-right along the bottom (main) straight y=80, up the right side, right-to-left along the top straight, down the left side",
   "pit_lane": "parallel to the main straight at y=90: entry (22,80)->(25,90), pit box (50,90), exit (75,90)->(84,80)",
   "timing": "map speeds are schematic and compressed; time gaps are carried ONLY by the timing panel (illustrative seconds)"},
 "teams": teams, "players": players, "scenes": scenes,
 "audio": {"voiceover": {"en": {"style": "calm strategist; ~150 wpm", "accent": "international English", "source_status": "PENDING: licensed TTS or human VO"},
                         "pronunciation": [{"term": "undercut", "note": "UN-der-cut"}], "word_count": {"en": None}},
           "music": {"suggestion": "minimal electronic pulse; ticking clock motif under the timing panel", "status": "PENDING: original or licensed"},
           "sfx_status": "PENDING: synthesised engine and wheel-gun sounds; no real car or broadcast audio", "mix_target": "-14 LUFS integrated, true peak <= -1.5 dBTP"},
 "assets": {"required": [{"name": "F1 schematic adapter: track polyline, pit lane, two generic open-wheel cars (top-down), tyre state icons", "status": "to be built in engine/ (original)"},
                         {"name": "timing panel: two stacked time bars, gap chip, equation view", "status": "to be built (original)"},
                         {"name": "font", "status": "PENDING: open licence (OFL)"}],
            "do_not_use": ["F1/FIA/team logos or liveries", "real driver names or helmets", "real circuit layouts", "broadcast graphics or footage", "real race timing data"]},
 "qa_checks": ["JSON validates against docs/PRODUCTION_CONTRACT.md v3 (EN only, multisport-en); no ball, no possession",
   "Every number on screen carries the ILLUSTRATIVE NUMBERS tag; no real race, driver, team or circuit is named or implied",
   "Both pit losses are drawn as equal bars (they cancel out); the 2.0 s gain > 1.5 s gap gives the 0.5 s result",
   "Cars stay on the polyline or pit lane at all times; the pit sequence order is entry -> lane -> stop -> lane -> exit",
   "Car A is ahead when Car B rejoins (28.4 s)",
   "Captions <= 42 chars per cue, safe area; English only"]}
prod = to_v3(prod, football=False, initial_state={"cars": {"CA": {"x": 52, "y": 80, "tyres": "worn"}, "CB": {"x": 60, "y": 80, "tyres": "worn"}}, "gap_sec_illustrative": 1.5, "ball": None})
finish(prod, PIDS, OUT, REPO, continuity_skip=())
