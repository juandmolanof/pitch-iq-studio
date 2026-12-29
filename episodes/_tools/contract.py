"""Adapt a generated production dict to docs/PRODUCTION_CONTRACT.md v1 and run the repo validator."""
import copy, importlib.util, sys

def normalize(prod):
    p = copy.deepcopy(prod)
    cs = p["coordinate_system"]
    if isinstance(cs, dict):
        p["coordinate_system_detail"] = cs
        p["coordinate_system"] = ("normalized 0-100; " + "; ".join(f"{k}: {v}" for k, v in cs.items() if isinstance(v, str)))
    if isinstance(p.get("assets"), dict):
        a = p["assets"]
        p["assets"] = [dict(x) for x in a.get("required", [])] + [{"name": n, "status": "DO_NOT_USE"} for n in a.get("do_not_use", [])]
    scenes = p["scenes"]
    for s in scenes:
        for e in s["events"]:
            if e.get("actor_id") in ("ALL", "SYSTEM"): e["actor_id"] = None
            e.setdefault("duration_sec", 0.0)
            for k in ("from", "to"):
                if k in e:
                    for ax in ("x", "y"):
                        v = e[k][ax]
                        if v < 0 or v > 100:
                            e[k][ax] = max(0, min(100, v)); e["notes"] += f" [{k}.{ax} clamped to field bounds; visual may extend past the line]"
    # split overlays that span several scenes (contract: overlays lie inside their scene)
    carry = []
    for s in scenes:
        a, b = s["start_sec"], s["end_sec"]
        pool = carry + s["overlays"]
        s["overlays"] = [dict(o, start_sec=max(o["start_sec"], a), end_sec=min(o["end_sec"], b)) for o in pool if min(o["end_sec"], b) > max(o["start_sec"], a)]
        carry = [o for o in pool if o["end_sec"] > b + 1e-9]
    return p

def repo_validate(prod, repo):
    spec = importlib.util.spec_from_file_location("pipeline", f"{repo}/scripts/pipeline.py")
    m = importlib.util.module_from_spec(spec); sys.argv = ["pipeline.py", "noop"]
    try: spec.loader.exec_module(m)
    except SystemExit: pass
    m.validate_production(prod, prod["episode_id"])
    return "REPO CONTRACT: validate_production PASS"
