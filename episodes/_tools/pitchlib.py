"""Shared helpers to author PITCH IQ football production.json files (normalized 0-100 pitch).
x: 0 = team A own goal line -> 100 = opponent goal line. y: 0 = left touchline -> 100 = right touchline (A facing +x).
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from contract import normalize, repo_validate

PITCH_M = (105.0, 68.0)
BALL_EVENTS = {"receive_open_body", "pass_ground", "through_pass", "cross_ground", "cutback", "shot_ground", "layoff_one_touch", "first_touch", "touch_turn"}
MOVE_EXEMPT = BALL_EVENTS | {"tackle", "interception", "receive", "goal", "highlight", "rewind", "freeze_frame", "scan_head_turn", "idle"}

def dist_m(a, b):
    return math.hypot((a[0]-b[0])*PITCH_M[0]/100, (a[1]-b[1])*PITCH_M[1]/100)

def P(id, team, en, es, x, y):
    return {"id": id, "team": team, "role_en": en, "role_es": es, "initial_position": {"x": x, "y": y}}

def ev(t, type, actor, frm=None, to=None, dur=0.0, target=None, notes=""):
    e = {"time_sec": round(t, 2), "type": type, "actor_id": actor}
    if target: e["target_id"] = target
    if frm is not None: e["from"] = {"x": round(frm[0], 2), "y": round(frm[1], 2)}
    if to is not None: e["to"] = {"x": round(to[0], 2), "y": round(to[1], 2)}
    e["duration_sec"] = dur
    e["notes"] = notes
    return e

def ov(s, e, type, en, es, target):
    return {"start_sec": s, "end_sec": e, "type": type, "text_en": en, "text_es": es, "target": target}

def cue(s, e, t): return {"start_sec": s, "end_sec": e, "text": t}

def mk_state(positions, holder, ball, **extra):
    st = {"positions": {k: {"x": round(v[0], 2), "y": round(v[1], 2)} for k, v in positions.items()}, "ball_holder": holder,
          "ball_position": {"x": round(ball[0], 2), "y": round(ball[1], 2), "z_m": 0.11}}
    st.update(extra); return st

def positions_of(state): return {k: (v["x"], v["y"]) for k, v in state["positions"].items()}

def end_positions(scene):
    pos = positions_of(scene["initial_state"])
    for e in sorted(scene["events"], key=lambda e: e["time_sec"]):
        if e["actor_id"] and "to" in e and e["type"] not in MOVE_EXEMPT:
            pos[e["actor_id"]] = (e["to"]["x"], e["to"]["y"])
    return pos

def pos_at(scene, actor, t):
    p = positions_of(scene["initial_state"])[actor]
    for e in sorted(scene["events"], key=lambda e: e["time_sec"]):
        if e["actor_id"] == actor and "to" in e and e["type"] not in MOVE_EXEMPT:
            if t >= e["time_sec"] + e["duration_sec"]: p = (e["to"]["x"], e["to"]["y"])
            elif t > e["time_sec"]:
                f = (t - e["time_sec"]) / e["duration_sec"]
                p = (e["from"]["x"] + (e["to"]["x"] - e["from"]["x"]) * f, e["from"]["y"] + (e["to"]["y"] - e["from"]["y"]) * f)
    return p

def check(prod, pids, continuity_skip=(), speed_report=True):
    errs = []; scenes = prod["scenes"]; prev = 0.0
    for s in scenes:
        if abs(s["start_sec"] - prev) > 1e-6: errs.append(f"{s['id']} not contiguous")
        prev = s["end_sec"]
        for e in s["events"]:
            if not (s["start_sec"] <= e["time_sec"] and e["time_sec"] + e["duration_sec"] <= s["end_sec"] + 1e-6): errs.append(f"{s['id']} {e['type']} {e['actor_id']} outside scene")
            if e["actor_id"] is not None and e["actor_id"] not in pids: errs.append(f"bad actor {e['actor_id']}")
            if e.get("target_id") and e["target_id"] not in pids: errs.append(f"bad target {e['target_id']}")
            # movement must start where the actor is
            if e["actor_id"] and "from" in e and e["type"] not in MOVE_EXEMPT:
                here = pos_at(s, e["actor_id"], e["time_sec"] - 1e-6)
                if dist_m(here, (e["from"]["x"], e["from"]["y"])) > 0.8: errs.append(f"{s['id']} {e['actor_id']} {e['type']} starts at {e['from']} but actor is at {tuple(round(v,1) for v in here)}")
            for k in ("from", "to"):
                if k in e and not (0 <= e[k]["x"] <= 100 and 0 <= e[k]["y"] <= 100): errs.append(f"{s['id']} {k} out of range")
            if speed_report and "from" in e and "to" in e and e["duration_sec"] > 0:
                d = dist_m((e["from"]["x"], e["from"]["y"]), (e["to"]["x"], e["to"]["y"])); v = d / e["duration_sec"]
                lim = 35 if e["type"] in BALL_EVENTS else 9.5
                flag = "  <-- TOO FAST" if v > lim else ""
                if flag: errs.append(f"{s['id']} {e['type']} {e['actor_id']} {v:.1f} m/s too fast")
                print(f"  {s['id']} {e['type']:18s} {e['actor_id']:4s} {d:5.1f} m in {e['duration_sec']:.1f} s = {v:4.1f} m/s{flag}")
        for lang in ("en", "es"):
            cues = s[f"caption_cues_{lang}"]
            for c in cues:
                if not (s["start_sec"] <= c["start_sec"] < c["end_sec"] <= s["end_sec"]): errs.append(f"{s['id']} cue out of scene {c['text']}")
                if len(c["text"]) > 42: errs.append(f"{s['id']} cue >42 chars ({lang}): {c['text']}")
            for a, b in zip(cues, cues[1:]):
                if b["start_sec"] < a["end_sec"]: errs.append(f"{s['id']} cue overlap {lang}")
            if s[f"voiceover_{lang}"].strip() and " ".join(c["text"] for c in cues).replace("  ", " ") != s[f"voiceover_{lang}"]:
                errs.append(f"{s['id']} captions != voiceover ({lang})")
    if abs(prev - prod["duration_sec"]) > 1e-6: errs.append("duration mismatch")
    for a, b in zip(scenes, scenes[1:]):
        if b["id"] in continuity_skip or a.get("restore_state_at_end") or "freeze_of_master_time_sec" in b["initial_state"]: continue
        ea = end_positions(a); nb = positions_of(b["initial_state"])
        for pid in ea:
            if dist_m(ea[pid], nb[pid]) > 0.5: errs.append(f"continuity {a['id']}->{b['id']} {pid}: {ea[pid]} vs {nb[pid]}")
    return errs

def finish(prod, pids, out, repo=None, continuity_skip=()):
    for lang in ("en", "es"):
        prod["audio"]["voiceover"]["word_count"][lang] = sum(len(s[f"voiceover_{lang}"].split()) for s in prod["scenes"])
    errs = check(prod, pids, continuity_skip)
    p = normalize(prod)
    json.dump(p, open(out, "w"), ensure_ascii=False, indent=2)
    print("word counts", prod["audio"]["voiceover"]["word_count"])
    if repo: print(repo_validate(p, repo))
    print("ERRORS:" if errs else "VALID: no errors", *errs, sep="\n  ")
    return errs
