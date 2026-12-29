"""epkit: compact authoring of PITCH IQ / SPORT IQ episodes (from W52).

One spec file per episode (episodes/_tools/specs/epNNN.py) describes the play, the narration and the copy.
`build_week.py` turns the specs of a week into: production.json, script_EN.md (+ script_ES.md for football),
storyboard.md, research.md, publishing.md, handoff.md, social_copy.md, the week's calendar and registry rows.

Authoring rules the kit enforces for you:
- scene times come from durations (contiguous timeline);
- every movement starts where the actor really is (from = tracked position) and the ball follows its holder;
- a pass lands where the receiver is at arrival time unless `to` is given;
- captions are split from the narration (<= 42 chars, identical text) and are provisional;
- the brand chip and the section chip are added to every scene;
- pitchlib.check (continuity, speeds, cues) and the repo validator run on the result.
"""
import copy, datetime as dt, json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pitchlib
from pitchlib import check, to_v3
from contract import normalize, repo_validate
import docslib
import visual

# extra event vocab -------------------------------------------------------------------------------
BALL_TYPES = {"pass_ground", "pass_lofted", "switch_pass", "through_pass", "cross_ground", "cross_lofted", "cutback", "shot_ground", "shot",
              "layoff_one_touch", "wall_pass_return", "clearance", "goal_kick", "header", "throw_in", "short_corner",
              "chest_pass", "bounce_pass", "skip_pass", "outlet_pass", "jump_shot", "layup", "lob_pass", "handoff", "pocket_pass",
              "snap", "throw", "pitch", "screen_pass", "punt",
              "serve", "groundstroke", "approach_shot", "volley", "passing_shot", "return",
              "bump_pass", "set", "spike", "tip", "dig", "free_ball",
              "spin_pass", "offload", "grubber_kick", "chip_kick", "box_kick", "lob", "dispossessed", "deflection_ball", "rim_miss"}
pitchlib.BALL_EVENTS |= BALL_TYPES
pitchlib.MOVE_EXEMPT |= BALL_TYPES | {"interception", "tackle", "block_contact", "catch", "pit_stop", "tyre_change", "scan_head_turn",
                                      "split_step", "contest", "box_out_contact", "dummy_pass", "sell_fake", "point_spot"}
STILL = pitchlib.MOVE_EXEMPT

# fields ------------------------------------------------------------------------------------------
FB_TEAMS = [{"id": "A", "name_en": "Attacking team (in possession)", "name_es": "Equipo atacante (con balón)", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
            {"id": "D", "name_en": "Defending team", "name_es": "Equipo defensor", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]
OX = [{"id": "O", "name_en": "Offense", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
      {"id": "X", "name_en": "Defense", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]
OD = [dict(OX[0]), dict(OX[1], id="D")]
AB = [{"id": "PA", "name_en": "Player A / our side (blue)", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF"},
      {"id": "PB", "name_en": "Player B / opponent (orange)", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A"}]
CARS = [{"id": "TA", "name_en": "Car A team (generic)", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF"},
        {"id": "TB", "name_en": "Car B team (generic)", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A"}]

FIELDS = {
 "football": dict(m=(105.0, 68.0), limit=9.5, ball=35.0, teams=FB_TEAMS, z=0.11, brand="PITCH IQ", cam="tactical_high",
   coord={"units": "normalized 0-100", "x": "longitudinal: 0 = team A own goal line, 100 = opponent goal line (A attacks +x)",
          "y": "transversal: 0 = left touchline, 100 = right touchline, as seen by team A facing +x", "origin": "corner of team A goal line and left touchline",
          "pitch_size_m": {"length": 105, "width": 68}, "conversion": "x_m = x*1.05, y_m = y*0.68",
          "penalty_area": "x >= 84.29 (own box x <= 15.71), y 20.35-79.65", "z": "ball height z_m; ground ball z_m = 0.11"},
   assets=["football engine pitch + player rig (same as EP001-EP003)"]),
 "basketball": dict(m=(14.33, 15.24), limit=8.0, ball=25.0, teams=OX, z=1.0, brand="SPORT IQ", cam="overhead_tilted",
   coord={"units": "normalized 0-100 over a HALF court", "x": "0 = half-court line, 100 = attacking baseline (offense attacks +x)",
          "y": "0 = left sideline, 100 = right sideline, as seen by the offense facing the basket", "size_m": {"x": 14.33, "y": 15.24},
          "landmarks": "rim centre (88.8, 50); three-point arc 7.24 m from rim (corners y 5.9 / 94.1); free-throw line x 60.0; lane y 37.5-62.5",
          "conversion": "x_m = x*0.1433, y_m = y*0.1524"},
   assets=["basketball half-court adapter (floor, lines, hoop) from EP004", "player rig: dribble, pass, catch, closeout, box-out stance"]),
 "basketball_full": dict(m=(28.65, 15.24), limit=8.5, ball=25.0, teams=OX, z=1.0, brand="SPORT IQ", cam="overhead_tilted", sport="basketball",
   coord={"units": "normalized 0-100 over the FULL court", "x": "0 = defensive baseline of the offense, 100 = attacking baseline (offense attacks +x)",
          "y": "0 = left sideline, 100 = right sideline, as seen by the offense", "size_m": {"x": 28.65, "y": 15.24},
          "landmarks": "half-court line x 50; attacking rim (94.4, 50); own rim (5.6, 50); attacking 3-pt arc 7.24 m from rim",
          "conversion": "x_m = x*0.2865, y_m = y*0.1524"},
   assets=["basketball FULL-court adapter (extend EP004 half court)", "player rig: sprint, dribble, outlet pass, layup"]),
 "american_football": dict(m=(45.72, 48.77), limit=9.5, ball=30.0, teams=OD, z=1.0, brand="SPORT IQ", cam="all22_high",
   coord={"units": "normalized 0-100 over a 50-yard window of the field", "x": "0 = 15 yd behind the line of scrimmage, 100 = 35 yd beyond it; the offense attacks +x; LOS at x = 30; 1 yd = 2 x-units",
          "y": "0 = left sideline, 100 = right sideline, as seen by the offense (field width 53.33 yd; 1 yd = 1.875 y-units)", "size_m": {"x": 45.72, "y": 48.77},
          "hashes": "college/NFL-style hashes drawn generically at y 43.3 / 56.7 (NFL hash width 18.5 ft)"},
   assets=["gridiron adapter from EP005 (turf, yard lines, hashes, LOS line)", "player rig with helmets/pads in generic colours"]),
 "tennis": dict(m=(30.77, 14.97), limit=8.0, ball=70.0, teams=AB, z=1.0, brand="SPORT IQ", cam="behind_baseline_high",
   coord={"units": "normalized 0-100 over a window around a full tennis court", "x": "0 = 3.5 m behind player A's baseline, 100 = 3.5 m behind player B's baseline. A's baseline x 11.37, net x 50, B's baseline x 88.63; service lines x 32.6 / 67.4",
          "y": "0 = 2 m outside A's left doubles sideline, 100 = 2 m outside the right one (as seen by A). Singles sidelines y 22.5 / 77.5, centre line y 50",
          "size_m": {"x": 30.77, "y": 14.97}, "court": "singles 23.77 x 8.23 m (ITF)"},
   assets=["tennis court adapter (hard court, singles lines emphasised, net)", "player rig: split step, forehand, backhand, serve, volley, recovery shuffle"]),
 "volleyball": dict(m=(22.0, 13.0), limit=7.0, ball=35.0, teams=AB, z=2.0, brand="SPORT IQ", cam="behind_endline_high",
   coord={"units": "normalized 0-100 over a window around an 18 x 9 m indoor court", "x": "0 = 2 m behind our end line, 100 = 2 m behind the opponent end line. Our end line x 9.09, net x 50, opponent end line x 90.91; attack lines x 36.4 / 63.6",
          "y": "0 = 2 m outside our left sideline, 100 = 2 m outside our right sideline (as seen by our team facing the net). Sidelines y 15.4 / 84.6",
          "size_m": {"x": 22.0, "y": 13.0}},
   assets=["indoor volleyball court adapter (net 2.43 m, antennae, attack lines)", "player rig: pass, set, approach, spike, block, tip, dig"]),
 "rugby_union": dict(m=(50.0, 70.0), limit=9.5, ball=30.0, teams=FB_TEAMS, z=1.0, brand="SPORT IQ", cam="tactical_high",
   coord={"units": "normalized 0-100 over a 50 m window of a rugby union pitch", "x": "0 = 50 m from the opponent try line, 100 = the opponent try line (attack +x); 22 m line at x 56",
          "y": "0 = left touchline, 100 = right touchline as seen by the attack (pitch width 70 m)", "size_m": {"x": 50, "y": 70}},
   assets=["rugby union pitch adapter (try line, 22, 10 m dashes, 5 m and 15 m dashes)", "player rig: carry in two hands, pass, dummy, tackle, kick"]),
 "formula_1": dict(m=(1.0, 1.0), limit=1e9, ball=1e9, teams=CARS, z=0.0, brand="SPORT IQ", cam="schematic_topdown", noball=True,
   coord={"units": "normalized 0-100 on a SCHEMATIC map (not to scale, not a real circuit)", "x": "0 = left edge of the map, 100 = right edge",
          "y": "0 = top edge of the map, 100 = bottom edge (map occupies the top 55% of the frame)"},
   assets=["F1 schematic adapter from EP006: track polyline, pit lane, two generic open-wheel cars (top-down)"]),
}

DO_NOT_USE = ["broadcast footage", "club, team or league crests and logos", "real player or driver likenesses or names", "third-party voices or music"]

# event helpers (times RELATIVE to the scene start) ----------------------------------------------
# Growth rules (Juan, 2026-12-27): from EP013 on, every unapproved episode opens with a big headline on frame 0,
# starts tight on the key duel, and ends with a spoken + on-screen "follow" line naming the publish days.
GROWTH_FROM = 13
FOLLOW_SEC = 3.5
FOLLOW = {True: (("Follow for a new play every Monday, Wednesday and Friday.", "FOLLOW · NEW PLAY MON · WED · FRI"),
                 ("Síguenos: una jugada nueva cada lunes, miércoles y viernes.", "SÍGUENOS · JUGADA NUEVA LUN · MIÉ · VIE")),
          False: (("Follow for a new play every Tuesday, Thursday and Saturday.", "FOLLOW · NEW PLAY TUE · THU · SAT"), ("", ""))}
GROWTH_QA = ["S1 frame 0 already shows the XL headline (hook_headline_xl, 2 lines, top centre, inside safe area) and the shot opens tight on the key duel: players at least ~35% of frame height, then pull out to the tactical view",
             "Final ends on the follow card: spoken + on-screen follow line with the publish days",
             "Final export carries NO 'BORRADOR', 'DRAFT', 'PREVIEW' or any work-in-progress label/watermark",
             "Each language version carries ONLY its own language: overlays, captions, headline, cover, title and the platform text (no English in the ES TikTok/Reel/Short)"]

def mv(t, actor, to, dur, type="run", notes=""): return {"k": "mv", "t": t, "actor": actor, "to": to, "dur": dur, "type": type, "notes": notes}
def ball(t, actor, type, target=None, dur=0.6, to=None, notes=""): return {"k": "ball", "t": t, "actor": actor, "type": type, "target": target, "dur": dur, "to": to, "notes": notes}
def hl(t, actor, dur, notes=""): return {"k": "act", "t": t, "actor": actor, "type": "highlight", "dur": dur, "notes": notes}
def act(t, type, actor, dur=0.0, notes="", target=None): return {"k": "act", "t": t, "actor": actor, "type": type, "dur": dur, "notes": notes, "target": target}
def sysev(t, type, dur, notes=""): return {"k": "act", "t": t, "actor": None, "type": type, "dur": dur, "notes": notes}
def freeze_at(t, dur, notes="Hold the frame. No outcome is shown."): return sysev(t, "freeze_frame", dur, notes)
def o(t0, t1, type, en, es="", target="screen"): return (t0, t1, type, en, es, target)

def _balance(words):
    txt = " ".join(words)
    if len(txt) <= 42 or len(words) < 2: return [txt]
    best = None
    for i in range(1, len(words)):
        l, r = " ".join(words[:i]), " ".join(words[i:])
        sc = max(len(l), len(r)) - (8 if l.endswith((",", ":", ";")) else 0) + (20 if len(r) < 10 or len(l) < 10 else 0)
        if best is None or sc < best[0]: best = (sc, i)
    i = best[1]
    return _balance(words[:i]) + _balance(words[i:])

def split_cues(text, a, b):
    import re as _re
    sents = [x for x in _re.split(r"(?<=[.?!:;])\s+", text) if x]
    out = []
    for snt in sents:
        for c in _balance(snt.split(" ")):
            if out and len(c) < 9 and len(out[-1]) + 1 + len(c) <= 42: out[-1] += " " + c
            else: out.append(c)
    assert " ".join(out) == text, (out, text)
    a0, b0 = a + 0.15, b - 0.15; total = sum(len(c) + 6 for c in out); t = a0; cues = []
    for i, c in enumerate(out):
        e = b0 if i == len(out) - 1 else t + (b0 - a0) * (len(c) + 6) / total
        cues.append({"start_sec": round(t, 2), "end_sec": round(e, 2), "text": c}); t = round(e, 2)
    return cues

class Ep:
    def __init__(s, id, sport, week, date, field=None, version="v01", **meta):
        s.id, s.sport, s.week, s.date, s.version = id, sport, week, date, version
        s.fkey = field or sport; s.F = FIELDS[s.fkey]
        s.football = sport == "football"
        s.loc = ["en", "es"] if s.football else ["en"]
        s.meta = meta; s.players = []; s.specs = []; s.saved = {}
        s.teams = meta.get("teams", s.F["teams"])
        s.cam = None; s.base_holder = None; s.base_ball = None
        s.growth = int(id[2:]) >= GROWTH_FROM

    # cast --------------------------------------------------------------------------------------
    def p(s, id, team, en, es_or_x, *rest):
        if s.football:
            es, x, y = es_or_x, rest[0], rest[1]
        else:
            es, x, y = None, es_or_x, rest[0]
        d = {"id": id, "team": team, "role_en": en}
        if s.football: d["role_es"] = es
        d["initial_position"] = {"x": x, "y": y}; s.players.append(d)
    def setup(s, holder=None, ball=None, cam_target=(50, 50), cam_desc="", fov=54, cam_type=None):
        s.base_holder, s.base_ball = holder, ball
        s.cam = {"type": cam_type or s.F["cam"], "position_desc": cam_desc, "target": {"x": cam_target[0], "y": cam_target[1]}, "fov_deg_vertical": fov, "movement": "static"}

    # scenes ------------------------------------------------------------------------------------
    def scene(s, name, dur, section, vo, events=(), overlays=(), move="static", cam=None, transition="cut", sfx=(), save=None, risk=None, note=None):
        s.specs.append(dict(kind="play", name=name, dur=dur, section=section, vo=vo, events=list(events), overlays=list(overlays), move=move, cam=cam,
                            transition=transition, sfx=list(sfx), save=save, risk=risk, note=note))
    def rewind(s, dur=2.0, to="base", vo=("Same start.", "Mismo inicio."), section=("RESET", "MISMO INICIO"), label=("SAME START", "MISMO INICIO"), risk=None):
        s.specs.append(dict(kind="rewind", name="Reset: " + label[0].lower(), dur=dur, section=section, vo=vo, to=to, label=label, risk=risk,
                            events=[], overlays=[o(0, dur, "rewind_chevrons_center", label[0], label[1])], move="ease back to the setup framing",
                            cam=None, transition="cut", sfx=[(0.0, "rewind whoosh (original/licensed)")]))
    def still(s, name, dur, section, vo, of, at, events=(), overlays=(), move="slow 6-degree orbit", cam=None, transition="cut", sfx=(), ghosts=None, risk=None, note=None):
        """Freeze of master time: `of` = scene number (1-based) and `at` = time relative to that scene."""
        s.specs.append(dict(kind="still", name=name, dur=dur, section=section, vo=vo, of=of, at=at, events=list(events), overlays=list(overlays), move=move,
                            cam=cam, transition=transition, sfx=list(sfx), ghosts=ghosts, risk=risk, note=note))
    def rule(s, dur, vo, title, lines, cta, section=("KEY PRINCIPLE", "PRINCIPIO CLAVE"), risk=None):
        base = dur
        if s.growth:
            (fen, cen), (fes, ces) = FOLLOW[s.football]
            dur = round(base + FOLLOW_SEC, 2)
            vo = (vo[0] + " " + fen, vo[1] + " " + fes) if s.football else ((vo[0] if isinstance(vo, (tuple, list)) else vo) + " " + fen,)
        ovs = [o(0.1, dur, "title_card", *title)] + [o(0.5 + 0.8 * i, dur, f"rule_line_{i+1}", *ln) for i, ln in enumerate(lines)]
        ovs.append(o(max(0.6, base - 2.2), base, "cta_chip", *cta))
        if s.growth: ovs.append(o(base, dur, "follow_cta_card", cen, ces))
        s.specs.append(dict(kind="rule", name="Rule card + CTA", dur=dur, section=section, vo=vo, events=[], overlays=ovs,
                            move="static; frozen pitch blurred behind 80% dark overlay", cam=None, transition="end",
                            sfx=[(0.5, "soft UI tick per rule line")], risk=risk, note=None, lines=lines, title=title, cta=cta))

    # build -------------------------------------------------------------------------------------
    def _txt(s, pair):
        if isinstance(pair, str): pair = (pair, "")
        return pair
    def _ov(s, a, b, spec):
        t0, t1, type, en, es, target = spec
        d = {"start_sec": round(a + t0, 2), "end_sec": round(min(a + t1, b), 2), "type": type, "text_en": en, "target": target}
        if s.football:
            d["text_es"] = es
            if bool(en.strip()) != bool(es.strip()): raise ValueError(f"{s.id} overlay parity {type} {en!r}/{es!r}")
        return d

    def _state(s, pos, holder, ballp, **kw):
        st = {"positions": {k: {"x": round(v[0], 2), "y": round(v[1], 2)} for k, v in pos.items()}}
        if not s.F.get("noball"):
            st["ball_holder"] = holder
            st["ball_position"] = {"x": round(ballp[0], 2), "y": round(ballp[1], 2), "z_m": s.F["z"] if holder else 0.11}
        st.update(kw); return st

    def build(s):
        pitchlib.PITCH_M = s.F["m"]; pitchlib.PLAYER_LIMIT = s.F["limit"]; pitchlib.BALL_LIMIT = s.F["ball"]
        pos = {p["id"]: (p["initial_position"]["x"], p["initial_position"]["y"]) for p in s.players}
        cur = dict(pos=dict(pos), holder=s.base_holder, ball=s.base_ball or (50, 50), t=0.0)
        s.saved["base"] = copy.deepcopy(cur)
        scenes = []; tracks = []; t = 0.0; skip = []
        for i, sp in enumerate(s.specs):
            a, b = round(t, 2), round(t + sp["dur"], 2); t = b
            sid = f"S{i+1}"
            cam = dict(s.cam, **(sp["cam"] or {})); cam["movement"] = sp["move"]
            sc = {"id": sid, "name": sp["name"], "start_sec": a, "end_sec": b, "camera": cam}
            track = None
            if sp["kind"] in ("play", "rewind"):
                init = s._state(cur["pos"], cur["holder"], cur["ball"], **({"note": sp["note"]} if sp.get("note") else {}))
                events, track, end = s._events(sp["events"], cur, a, b) if sp["kind"] == "play" else ([], None, None)
                if sp["kind"] == "rewind":
                    tgt = s.saved[sp["to"]]
                    events = [{"time_sec": a, "type": "rewind", "actor_id": None, "duration_sec": sp["dur"],
                               "notes": f"Reverse the previous motion at ~4x with rewind treatment (desaturate 40%, chevrons) and end EXACTLY on restore_state_at_end (state at master time {tgt['t']} s)."}]
                    sc["restore_state_at_end"] = s._state(tgt["pos"], tgt["holder"], tgt["ball"], restored_from_time_sec=tgt["t"])
                    end = dict(copy.deepcopy(tgt))
                sc["initial_state"] = init; sc["events"] = events
                cur = dict(end, t=b) if sp["kind"] == "play" else dict(end)
                if sp.get("save"): s.saved[sp["save"]] = copy.deepcopy(dict(cur, t=b))
            else:
                sc["initial_state"] = None; sc["events"] = []; sc["_spec"] = sp
            if i == 0 and "base" in s.saved: s.saved["base"]["t"] = 0.0
            spov = sp["overlays"]
            if s.growth and sp["kind"] == "play": spov = visual.retime_paths(spov, sp["events"], sp["dur"])
            sc["overlays"] = [s._ov(a, b, ov) for ov in spov]
            if s.growth and i > 0 and sp["kind"] in ("play", "rewind", "still"):
                rx, ry = visual.reference(s, [])[1]
                sc["overlays"].append(s._ov(a, b, o(0, sp["dur"], "fixed_reference_ground_mark", "", "", f"({rx:g},{ry:g})")))
            if i == 0 and s.growth:
                hl_txt = [s.meta["pub"][l]["cover"].replace("*", "").replace(" / ", "\n").strip() for l in s.loc]
                sc["overlays"].insert(0, s._ov(a, b, o(0, min(2.5, sp["dur"]), "hook_headline_xl", hl_txt[0], hl_txt[1] if s.football else "")))
                cam["movement"] = ("OPEN TIGHT: frame 0-1.2 s close-up on the key duel (players fill ~35-40% of frame height, ball visible), "
                                   "then pull out to the tactical framing by 2.0 s; then " + cam["movement"])
            for lang, txt in zip(s.loc, sp["vo"] if isinstance(sp["vo"], (tuple, list)) else (sp["vo"],)):
                sc[f"voiceover_{lang}"] = txt
                sc[f"caption_cues_{lang}"] = split_cues(txt, a, b) if txt.strip() else []
            sc["transition"] = sp["transition"]
            sc["sfx"] = [{"time_sec": round(a + x[0], 2), "desc": x[1]} for x in sp["sfx"]]
            sec = sp["section"] if isinstance(sp["section"], (tuple, list)) else (sp["section"], "")
            sc["overlays"].append(s._ov(a, b, o(0, sp["dur"], "section_chip_top_left_2", sec[0], sec[1] if s.football else "")))
            br = s.meta["brand"]; br = br if isinstance(br, (tuple, list)) else (br, "")
            sc["overlays"].append(s._ov(a, b, o(0, sp["dur"], "brand_chip_top_left", br[0], br[1] if s.football else "")))
            if sp.get("risk"): s.meta.setdefault("risks", {})[sid] = sp["risk"]
            scenes.append(sc); tracks.append(track)
        # resolve stills / rule cards
        last_play = max(i for i, sp in enumerate(s.specs) if sp["kind"] == "play")
        for i, sc in enumerate(scenes):
            sp = sc.pop("_spec", None)
            if not sp: continue
            if sp["kind"] == "rule":
                ref, at = last_play, scenes[last_play]["end_sec"] - scenes[last_play]["start_sec"]
            else:
                ref, at = sp["of"] - 1, sp["at"]
            src = scenes[ref]; tm = round(src["start_sec"] + at, 2)
            p, h, bl = s._at(src, tracks[ref], tm)
            kw = {"freeze_of_master_time_sec": tm}
            if sp.get("ghosts"):
                gs, gat = sp["ghosts"]  # (scene no, rel time, [ids])
                g_sc = scenes[gs[0] - 1]; gt = round(g_sc["start_sec"] + gs[1], 2)
                gp, _, _ = s._at(g_sc, tracks[gs[0] - 1], gt)
                kw["ghost_of_master_time_sec"] = gt
                kw["ghost_positions"] = {k: {"x": round(gp[k][0], 2), "y": round(gp[k][1], 2)} for k in gat}
            if sp.get("note"): kw["note"] = sp["note"]
            sc["initial_state"] = s._state(p, h, bl, **kw)
            a, b = sc["start_sec"], sc["end_sec"]
            sc["events"] = [s._still_event(e, a, b) for e in sp["events"]]
            if i + 1 < len(scenes): skip.append(scenes[i + 1]["id"])
        s.scenes = scenes; s.skip = skip
        return scenes

    def _still_event(s, e, a, b):
        d = {"time_sec": round(a + e["t"], 2), "type": e["type"], "actor_id": e["actor"], "duration_sec": e["dur"], "notes": e["notes"]}
        if e.get("target"): d["target_id"] = e["target"]
        if e["k"] != "act": raise ValueError(f"{s.id}: only highlight/act events allowed in a still")
        return d

    def _events(s, evs, cur, a, b):
        pos = dict(cur["pos"]); holder = cur["holder"]; bpos = cur["ball"]
        moves = sorted([e for e in evs if e["k"] == "mv"], key=lambda e: e["t"])
        out = []; mlist = []
        last_end = {}
        for e in moves:
            t0 = round(a + e["t"], 2)
            if e["actor"] in last_end and t0 < last_end[e["actor"]] - 1e-6: raise ValueError(f"{s.id} overlapping moves for {e['actor']} at {t0}")
            if e["type"] in STILL: raise ValueError(f"{s.id} move type {e['type']} is reserved")
            frm = pos[e["actor"]]; to = e["to"]
            d = {"time_sec": t0, "type": e["type"], "actor_id": e["actor"], "from": {"x": round(frm[0], 2), "y": round(frm[1], 2)},
                 "to": {"x": round(to[0], 2), "y": round(to[1], 2)}, "duration_sec": e["dur"], "notes": e["notes"]}
            out.append(d); mlist.append(d); pos[e["actor"]] = (round(to[0], 2), round(to[1], 2)); last_end[e["actor"]] = t0 + e["dur"]
        def at(actor, tm):
            p = cur["pos"][actor]
            for d in mlist:
                if d["actor_id"] != actor: continue
                if tm >= d["time_sec"] + d["duration_sec"]: p = (d["to"]["x"], d["to"]["y"])
                elif tm > d["time_sec"]:
                    f = (tm - d["time_sec"]) / d["duration_sec"]
                    p = (d["from"]["x"] + (d["to"]["x"] - d["from"]["x"]) * f, d["from"]["y"] + (d["to"]["y"] - d["from"]["y"]) * f)
            return p
        track = [(a, holder, bpos)]
        for e in sorted([e for e in evs if e["k"] == "ball"], key=lambda e: e["t"]):
            t0 = round(a + e["t"], 2)
            h = track[-1][1]
            frm = at(h, t0) if h else track[-1][2]
            if h and h != e["actor"]: raise ValueError(f"{s.id} {e['type']} at {t0}: holder is {h}, not {e['actor']}")
            to = e["to"] or at(e["target"], t0 + e["dur"])
            d = {"time_sec": t0, "type": e["type"], "actor_id": e["actor"]}
            if e["target"]: d["target_id"] = e["target"]
            d.update({"from": {"x": round(frm[0], 2), "y": round(frm[1], 2)}, "to": {"x": round(to[0], 2), "y": round(to[1], 2)}, "duration_sec": e["dur"], "notes": e["notes"]})
            out.append(d)
            track.append((round(t0 + e["dur"], 2), e["target"], (round(to[0], 2), round(to[1], 2))))
        for e in [e for e in evs if e["k"] == "act"]:
            d = {"time_sec": round(a + e["t"], 2), "type": e["type"], "actor_id": e["actor"], "duration_sec": e["dur"], "notes": e["notes"]}
            if e.get("target"): d["target_id"] = e["target"]
            out.append(d)
        out.sort(key=lambda d: d["time_sec"])
        for d in out:
            if d["time_sec"] + d["duration_sec"] > b + 1e-6: raise ValueError(f"{s.id} event {d['type']} {d['actor_id']} ends after scene end {b}")
        s._at_cache = at
        hfin = track[-1][1]
        bfin = at(hfin, b) if hfin else track[-1][2]
        end = dict(pos=pos, holder=hfin, ball=(round(bfin[0], 2), round(bfin[1], 2)))
        return out, dict(track=track, moves=mlist, init=dict(cur["pos"])), end

    def _at(s, sc, track, tm):
        if track is None:
            st = sc["initial_state"]; p = {k: (v["x"], v["y"]) for k, v in st["positions"].items()}
            return p, st.get("ball_holder"), (st.get("ball_position", {}).get("x", 50), st.get("ball_position", {}).get("y", 50))
        def at(actor):
            p = track["init"][actor]
            for d in track["moves"]:
                if d["actor_id"] != actor: continue
                if tm >= d["time_sec"] + d["duration_sec"]: p = (d["to"]["x"], d["to"]["y"])
                elif tm > d["time_sec"]:
                    f = (tm - d["time_sec"]) / d["duration_sec"]
                    p = (d["from"]["x"] + (d["to"]["x"] - d["from"]["x"]) * f, d["from"]["y"] + (d["to"]["y"] - d["from"]["y"]) * f)
            return p
        pos = {k: at(k) for k in track["init"]}
        h, bp = track["track"][0][1], track["track"][0][2]; in_flight = None
        for i, (tt, hh, bb) in enumerate(track["track"][1:]):
            if tm >= tt: h, bp = hh, bb
        # ball in flight at tm?
        evs = [d for d in sc["events"] if d["type"] in BALL_TYPES or d["type"] in pitchlib.BALL_EVENTS]
        for d in evs:
            if "from" in d and d["time_sec"] <= tm < d["time_sec"] + d["duration_sec"]:
                f = (tm - d["time_sec"]) / d["duration_sec"]
                bp = (d["from"]["x"] + (d["to"]["x"] - d["from"]["x"]) * f, d["from"]["y"] + (d["to"]["y"] - d["from"]["y"]) * f); h = None
        if h: bp = pos[h]
        return pos, h, (round(bp[0], 2), round(bp[1], 2))

    # outputs -----------------------------------------------------------------------------------
    def production(s):
        m = s.meta
        prod = {"episode_id": s.id, "title_en": m["title"][0]}
        if s.football: prod["title_es"] = m["title"][1]
        prod.update({"status": "SCRIPT_READY", "version": s.version, "sport": s.sport, "visual_format": m["fmt"],
                     "duration_sec": s.scenes[-1]["end_sec"], "fps": 30, "width": 1080, "height": 1920, "coordinate_system": dict(s.F["coord"]),
                     "teams": s.teams, "players": s.players})
        if not s.F.get("noball"):
            prod["initial_ball_state"] = {"holder": s.base_holder, "position": {"x": s.base_ball[0], "y": s.base_ball[1], "z_m": s.F["z"] if s.base_holder else 0.11}}
        prod["scenes"] = s.scenes
        vo = {"en": {"style": m.get("vo_style_en", "calm, confident coach; ~150 wpm"), "accent": "international English",
                     "source_status": "PENDING: licensed TTS or human VO; record in licenses/"}}
        if s.football:
            vo["es"] = {"style": "mismo tono, cercano; ~150 ppm", "accent": "español latinoamericano neutro (tuteo; 'arco', 'balón', 'cancha')",
                        "source_status": "PENDING: misma condición de licencia"}
        vo["pronunciation"] = [{"term": a, "note": b} for a, b in m.get("pron", [])]
        vo["word_count"] = {l: None for l in s.loc}
        prod["audio"] = {"voiceover": vo, "music": {"suggestion": m.get("music", "light pulse loop; drops under the freeze/why scene"), "status": "PENDING: original or licensed; none selected"},
                         "sfx_status": "PENDING: original or licensed; list each file in licenses/", "mix_target": "-14 LUFS integrated, true peak <= -1.5 dBTP; VO ducks music 8-10 dB"}
        req = [{"name": n, "status": "to be built in engine/ (original)"} for n in s.F["assets"] + m.get("assets", [])]
        req.append({"name": "font", "status": "PENDING: open licence (OFL), record in licenses/"})
        prod["assets"] = {"required": req, "do_not_use": DO_NOT_USE}
        qa = ["JSON validates against docs/PRODUCTION_CONTRACT.md and config/production.schema.v3.json"] + m.get("qa", [])
        qa += ["Nothing teleports: every move starts where the actor is (checked by epkit/pitchlib); ball holder changes only by pass/receive",
               "Rewind scenes end exactly on restore_state_at_end; A/B versions start from the identical state" if any(sp["kind"] == "rewind" for sp in s.specs) else "Single continuous timeline; freeze scenes use the stated master time",
               "No outcome shown after the freeze unless the storyboard says so; simulated example, not a real match"]
        if s.football: qa.append("EN and ES share the same animation; only VO, captions and overlay text differ; no mixed language")
        else: qa.append("English only: no Spanish fields, captions or overlays in this multisport episode")
        qa += ["Captions max 2 lines, <= 42 chars per cue, inside safe area y 250-1500 px; re-align to real VO before render",
               "Blue/orange team pair; green/red meanings always also carried by icon and text"]
        if s.growth: qa += GROWTH_QA + visual.qa_lines(s, {"scenes": s.scenes})
        if m.get("illustrative"): qa.append("Every number on screen carries the visible ILLUSTRATIVE tag (Juan's rule for simulated data)")
        prod["qa_checks"] = qa
        football = s.football
        init = {"positions": "players[].initial_position"}
        if not s.F.get("noball"): init = {"ball_holder": s.base_holder, "ball_position": {"x": s.base_ball[0], "y": s.base_ball[1], "z_m": s.F["z"] if s.base_holder else 0.11}, "positions": "players[].initial_position"}
        return to_v3(prod, football=football, initial_state=init)

    def write(s, repo, quiet=True):
        D = f"{repo}/episodes/{s.id}"; os.makedirs(D, exist_ok=True)
        s.build(); prod = s.production()
        for lang in s.loc:
            prod["audio"]["voiceover"]["word_count"][lang] = sum(len(sc[f"voiceover_{lang}"].split()) for sc in prod["scenes"])
        pids = {p["id"] for p in s.players}
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            errs = check(prod, pids, continuity_skip=tuple(s.skip))
        if s.growth:
            var, tv, bad = visual.variable_check(s, prod["scenes"])
            errs = list(errs) + [f"rule 7 single variable ({'/'.join(var)} diverges at +{tv} s): {b} differs before it" for b in bad]
        warn = s.pacing(prod)
        p = normalize(prod)
        json.dump(p, open(f"{D}/production.json", "w"), ensure_ascii=False, indent=2)
        repo_validate(p, repo)
        s.docs(D, p)
        return errs, warn, buf.getvalue()

    def pacing(s, prod):
        w = []
        for sc in prod["scenes"]:
            for l in s.loc:
                n = len(sc[f"voiceover_{l}"].split()); d = sc["end_sec"] - sc["start_sec"]
                if n / d > 3.2: w.append(f"{sc['id']} {l}: {n} words in {d:.1f}s ({n/d:.1f} w/s) too fast")
        tot = prod["audio"]["voiceover"]["word_count"]
        for l in s.loc:
            if not 50 <= tot[l] <= 110: w.append(f"total words {l} = {tot[l]} (target 65-100)")
        return w

    # documents ---------------------------------------------------------------------------------
    def docs(s, D, P):
        m = s.meta
        HDR = {"en": dict(title=f"{s.id} — {m['title'][0]} · script_EN.md", lang=m.get("lang_en", "English (international)."),
                          hook=m["hook"][0], cta=f"Spoken + on-screen: '{m['cta'][0]}'", notes=m.get("vo_notes_en", []) + ["Pace ~150 wpm; let the freeze frames breathe."])}
        if s.football:
            HDR["es"] = dict(title=f"{s.id} — {m['title'][1]} · script_ES.md", lang=m.get("lang_es", "Español latinoamericano neutro (tuteo; 'arco', 'balón', 'cancha')."),
                             hook=m["hook"][1], cta=f"Hablado + en pantalla: '{m['cta'][1]}'", notes=m.get("vo_notes_es", []) + ["Ritmo ~150 ppm; dejar respirar los congelados."])
        title = f"# {s.id} — {m['title'][0]}" + (f" / {m['title'][1]}" if s.football else "")
        docslib.build_docs(D, HDR, m.get("risks", {}), m.get("key", [p["id"] for p in s.players][:6]), title)
        open(f"{D}/research.md", "w").write(s.research_md(P))
        open(f"{D}/publishing.md", "w").write(s.publishing_md(P))
        open(f"{D}/handoff.md", "w").write(s.handoff_md(P))
        if s.growth:
            sb = open(f"{D}/storyboard.md").read()
            head, rest = sb.split("\n\n", 1)
            open(f"{D}/storyboard.md", "w").write(head + "\n\n" + visual.three_panels_md(s, P) + "\n" + rest.rstrip("\n") + "\n\n" + visual.shot_notes_md(s, P))
            hd = open(f"{D}/handoff.md").read()
            hd = hd.replace("## Dependencias y licencias", visual.rehearsal_md(s, P) + "\n## Dependencias y licencias", 1)
            open(f"{D}/handoff.md", "w").write(hd)
        open(f"{D}/social_copy.md", "w").write(s.social_md(P))

    def _title(s):
        m = s.meta
        return f"{m['title'][0]} / {m['title'][1]}" if s.football else m["title"][0]
    def _chan(s):
        return "football-en + football-es (una animación maestra, EN y ES)" if s.football else "multisport-en (SPORT IQ, solo inglés)"

    def research_md(s, P):
        m = s.meta; L = [f"# {s.id} — {s._title()} · research.md", "",
             f"Estado: **SCRIPT_READY {s.version} (2026-12-15)**. Pendiente de la aprobación de Juan. Canales: {s._chan()}.",
             f"Planificación: concepto propuesto por **Claude a pedido de Juan (2026-12-15)** en `editorial/weekly/{s.week}/calendar.json`, porque Codex no había preparado esta semana. Revisión editorial de Codex: pendiente.", "",
             "## 1. Concepto", "",
             f"- **Objetivo de aprendizaje:** {m['objective'][0]}" + (f" / {m['objective'][1]}" if s.football else ""),
             f"- **Problema:** {m['problem']}", f"- **Solución:** {m['solution']}", f"- **Regla para recordar:** {m['takeaway']}",
             f"- **Formato:** {m['fmt']} · duración {P['duration_sec']} s · nivel {m.get('difficulty', 'beginner')}",
             f"- **Hook:** EN \"{m['hook'][0]}\"" + (f" / ES \"{m['hook'][1]}\"" if s.football else ""),
             f"- **CTA:** EN \"{m['cta'][0]}\"" + (f" / ES \"{m['cta'][1]}\"" if s.football else ""), "",
             "## 2. Verificación del concepto", "", *[f"- {x}" for x in m["research"]], "",
             "## 3. Fuentes (consultadas el 2026-12-15)", ""]
        for i, src in enumerate(m["sources"], 1):
            L.append(f"{i}. **{src[0]}** — {src[1]} — {src[2]}")
        L += ["", "## 4. Supuestos y límites", "", *[f"- {x}" for x in m.get("assumptions", [])],
              "- Ejemplo **simulado** con fines didácticos: no reproduce un partido, equipo ni jugador reales.",
              "- Las posiciones son ilustrativas y se eligieron para que la idea se lea en un celular; no son medidas de un caso real."]
        if m.get("illustrative"): L.append("- Toda cifra en pantalla lleva la etiqueta visible **ILLUSTRATIVE** (regla de Juan para datos simulados).")
        L += ["- No se vio ningún reel ajeno sobre este tema en esta sesión: no se afirma nada sobre cómo lo tratan otros perfiles.", "",
              "## 5. Derechos y licencias", "",
              "- Animación, gráficos y textos originales. Voz, música, SFX y tipografía: **PENDIENTES** de licencia (registrar en `licenses/`).",
              "- Prohibido: retransmisiones, escudos o logos, rostros o nombres reales, voces o música de terceros.", "",
              "## 6. Glosario" + (" EN / ES" if s.football else " (EN)"), ""]
        L += [f"- {g[0]} = {g[1]}" if s.football else f"- **{g[0]}**: {g[1]}" for g in m.get("glossary", [])]
        L += ["", "## 7. Hipótesis de la semana", "", f"- {m.get('hypothesis', '')} Medir a 24 h y 7 días por canal, idioma y plataforma; no cambiar otras variables.", ""]
        return "\n".join(L)

    def publishing_md(s, P):
        m = s.meta; pub = m["pub"]; L = [f"# {s.id} · publishing.md (NO PUBLICAR sin aprobación de Juan)", "",
             f"Estado: SCRIPT_READY {s.version}, pendiente de la aprobación de Juan. No se ha publicado ni programado nada. Fecha propuesta: **{s.date}** (calendario {s.week}).", ""]
        for lang in s.loc:
            pb = pub[lang]; head = "English" if lang == "en" else "Español (LatAm neutro)"
            L += [f"## {head}", "", "**Title options**" if lang == "en" else "**Opciones de título**", f"1. {pb['titles'][0]}", f"2. {pb['titles'][1]}", "",
                  "**Description**" if lang == "en" else "**Descripción**", pb["desc"], "", *[f"{ln[0 if lang == 'en' else 1]}" for ln in s._lines()], "",
                  "Simulated example for teaching purposes." if lang == "en" else "Ejemplo simulado con fines didácticos.", "",
                  f"**CTA:** {m['cta'][0 if lang == 'en' else 1]} " + (("Follow PITCH IQ for one tactical idea at a time." if s.football else "Follow SPORT IQ for one sports idea at a time.") if lang == "en" else "Sigue a PITCH IQ: una idea táctica a la vez."), "",
                  f"**Cover text (2 lines):** {pb['cover']}" if lang == "en" else f"**Texto de portada (2 líneas):** {pb['cover']}", "",
                  f"**Hashtags ({len(pb['tags'])}):** " + " ".join(pb["tags"]), ""]
        L += ["## Fuentes y atribución", "", "No hace falta atribución pública: simulación original sin material de terceros. Fuentes de verificación en `research.md` §3. Si la música o la voz exigen crédito, se añade aquí antes de publicar.", ""]
        return "\n".join(L)

    def _lines(s):
        sp = [x for x in s.specs if x["kind"] == "rule"][0]
        return [(a, b) for a, b in sp["lines"]]

    def handoff_md(s, P):
        m = s.meta; n = len(s.loc)
        files = ["`production.json`: **fuente de verdad** (posiciones, eventos, overlays, VO, cues, QA). Pasa `validate_production` del repo.",
                 "`storyboard.md`: el mismo contenido en tablas, generado desde el JSON.",
                 "`script_EN.md`" + (", `script_ES.md`" if s.football else "") + ": textos literales de locución.",
                 "`research.md`: verificación y fuentes. `publishing.md` y `social_copy.md`: textos de publicación (no publicar).",
                 f"`episodes/_tools/specs/{s.id.lower()}.py` + `build_week.py`: regeneran todo. Cambiar la jugada ahí, no a mano."]
        L = [f"# {s.id} · handoff.md — para Google Antigravity", "",
             f"**Episodio:** {s.id} · {s._title()} · {s.version}  ",
             f"**Canales:** {s._chan()}  ",
             "**Estado:** SCRIPT_READY, pendiente de la aprobación de Juan. **No producir el render final hasta SCRIPT_APPROVED.** Al aprobarse, seguir `03_ANTIGRAVITY_PRODUCTION.md`.", "",
             "## Archivos", "", *[f"- {f}" for f in files], "", "## Instrucciones de producción", "",
             f"1. Una animación maestra de {P['duration_sec']} s, 30 fps, 1080×1920." + (" EN y ES comparten la animación; cambian VO, subtítulos, rótulos, tarjeta y miniatura." if s.football else " Solo inglés (SPORT IQ)."),
             "2. Interpolar con easing suave; nada se teletransporta. El poseedor del balón solo cambia con pase o recepción.",
             "3. Subtítulos provisionales: re-alinear con la voz real. Máximo 2 líneas, ≤ 42 caracteres por cue, zona segura y 250–1500 px.",
             "4. Si una locución no cabe en su escena, avisar a Claude/Juan para reescribir la frase. No mover eventos."]
        extra = list(m.get("handoff", []))
        if s.growth:
            extra += ["**Primer segundo:** el titular XL (`hook_headline_xl`, 2 líneas, mismo texto que la portada) ya está en pantalla en el fotograma 0. La toma abre en primer plano del duelo clave (jugadores grandes) y se abre al plano táctico hacia los 2 s.",
                      "**Cierre:** la última tarjeta termina con la línea de seguir (`follow_cta_card`) hablada y en pantalla.",
                      "**Export final SIN la etiqueta BORRADOR / DRAFT / PREVIEW** ni marcas de agua de trabajo.",
                      "**Cada versión solo en su idioma:** " + ("la versión ES lleva rótulos, subtítulos, titular, portada y textos de plataforma solo en español (TikTok ES incluido); la EN, solo en inglés." if s.football else "todo en inglés.")]
        L += [f"{i+5}. {x}" for i, x in enumerate(extra)]
        L += ["", "## Dependencias y licencias (bloquean el render final)", "",
              "- Voz " + ("EN/ES" if s.football else "EN") + ", música, SFX y tipografía: **PENDIENTES**, documentar en `licenses/`.",
              *[f"- {a['name']}: {a['status']}" for a in P["assets"] if a.get("status") != "DO_NOT_USE"],
              "- Prohibido: " + ", ".join(DO_NOT_USE) + ".", "",
              "## Criterios de aceptación (QA)", "", *[f"- {q}" for q in P["qa_checks"]], "",
              "## Aprobación", "", "- Guion: pendiente de Juan (`pipeline.py approve " + s.id + " script --by Juan`, solo Juan).", "- Final: pendiente. No publicar.", ""]
        return "\n".join(L)

    def social_md(s, P):
        m = s.meta; pub = m["pub"]; soc = m["social"]
        d = dt.date.fromisoformat(s.date); DAYS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
        MES = ["", "ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
        L = [f"# {s.id} · {s._title()} · social_copy.md", "",
             f"Publicación propuesta (calendario {s.week}): **{DAYS[d.weekday()]} {d.day} {MES[d.month]} {d.year}**. Copies para Instagram Reels, TikTok y YouTube Shorts. No publicar sin el visto bueno de Juan.", ""]
        for lang in s.loc:
            i = 0 if lang == "en" else 1; pb = pub[lang]; sc = soc[lang]
            chan = ("PITCH IQ English" if lang == "en" else "PITCH IQ Español") if s.football else "SPORT IQ (EN only)"
            sim = "Simulated example for teaching purposes." if lang == "en" else "Ejemplo simulado con fines didácticos."
            tags = pb["tags"]
            fol = (FOLLOW[s.football][i][0] + " 🔔") if s.growth else ""
            L += [f"## {lang.upper()} · {chan}", "", f"**Texto de portada:** {pb['cover']}", "", "### Instagram Reels", "```",
                  sc["ig"].strip(), "", m["cta"][i] + " 👇", *([fol] if fol else []), "", " ".join(tags), "```", "", "### TikTok", "```", sc["tt"].strip() + (" " + fol if fol else "") + " " + " ".join(tags[:5]), "```", "",
                  "### YouTube Shorts", f"**Título:** `{sc.get('yt', pb['titles'][0])} #Shorts`", "", "**Descripción:**", "```", pb["desc"], "", m["cta"][i], *([fol] if fol else []), "", sim, " ".join(tags[:3]), "```", "",
                  "### Comentario fijado (todas las plataformas)", *(["Publicarlo y fijarlo en el mismo momento en que sale el video. Responder los comentarios el mismo día."] if s.growth else []), "```", sc["pin"], "```", ""]
        return "\n".join(L)

    def calendar_entry(s, P):
        m = s.meta
        e = {"episode_id": s.id, "channel_id": "football" if s.football else "multisport-en",
             "channel_targets": ["football-en", "football-es"] if s.football else ["multisport-en"],
             "required_locales": ["EN", "ES"] if s.football else ["EN"], "sport": s.sport,
             "category": m.get("category", "tactical decision"), "difficulty": m.get("difficulty", "beginner"), "proposed_publish_date": s.date,
             "title_en": m["title"][0], "hook_en": m["hook"][0], "learning_objective_en": m["objective"][0]}
        if s.football: e.update(title_es=m["title"][1], hook_es=m["hook"][1], learning_objective_es=m["objective"][1])
        e.update({"problem": m["problem"], "solution": m["solution"], "key_takeaway": m["takeaway"], "visual_format": m["fmt"],
                  "target_duration_sec": round(P["duration_sec"]), "cta_en": m["cta"][0]})
        if s.football: e["cta_es"] = m["cta"][1]
        e.update({"sources": [{"title": a, "url": b, "accessed_on": "2026-12-15", "note": c} for a, b, c in m["sources"]],
                  "score": m["score"], "performance_hypothesis": m.get("hypothesis", ""), "risk_notes": m.get("risk_notes", ""),
                  "production_notes": m.get("production_notes", "One master animation; see episodes/" + s.id + "/handoff.md."), "status": "PLANNED",
                  "planned_by": "Claude at Juan's request (2026-12-15); Codex review pending"})
        return e
