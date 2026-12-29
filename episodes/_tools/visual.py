"""Visual technique (docs/TECNICA_VISUAL.md, Juan 2026-12-27) applied to Claude's episode packages from EP013 on.

Used by epkit for growth episodes only (EP001-EP012 and approved scripts are never rebuilt with it):
- path lines (passes, runs, arrows) enter at the freeze/contact, never with the movement (rule 9);
- a fixed ground reference ("the ladder") stays in frame from the setup to the explanation (rule 3);
- A/B comparisons change one variable: other actors must behave identically until it diverges (rule 7);
- storyboard.md opens with the three panels and gets per-shot notes (rules 6 and 10);
- handoff.md carries the 4-second rehearsal of the hardest shot at 30 fps (rule 8 / Antigravity step 3).
"""
import json

FPS = 30
PATH_KEYS = ("pass_line", "pass_arc", "run_line", "run_trail", "run_arrow", "arrow_blue", "touch_arrow", "shot_line", "shot_arc", "lob_arc",
             "momentum_arrow", "direction_arrow", "arrow_orange", "press_arrows", "split_arrows", "flow_arrows", "body_shape_arrow")
OPTION_KEYS = ("pass_option", "option_dashed")
IGNORE_EVENTS = ("highlight", "freeze_frame")


def is_path(t): return any(k in t for k in PATH_KEYS)


def retime_paths(spec_overlays, events, dur):
    """Rule 9: in a scene with movement and a freeze, a path line appears at the freeze (after the contact) and stays until the cut."""
    fz = [e["t"] for e in events if e.get("type") == "freeze_frame"]
    moving = any(e.get("k") in ("mv", "ball") for e in events)
    out = []
    for ov in spec_overlays:
        t0, t1, typ, en, es, tgt = ov
        if moving and fz and is_path(typ) and t0 < fz[0]:
            ov = (fz[0], dur, typ, en, es, tgt)
        elif any(k in typ for k in OPTION_KEYS) and not en.strip():
            ov = (t0, t1, typ, "OPTION", "OPCIÓN" if es is not None else "", tgt)
        out.append(ov)
    return out


def ab_scenes(scenes):
    ia = next((i for i, s in enumerate(scenes) if s["transition"] == "rewind_effect"), None)
    if ia is None or ia + 2 >= len(scenes): return None, None
    return scenes[ia], scenes[ia + 2]


def _sig(e, a):
    return (round(e["time_sec"] - a, 2), e["type"], str(e.get("actor_id")), json.dumps(e.get("to")), str(e.get("target_id")), round(e.get("duration_sec", 0), 2))


def variable_check(E, scenes):
    """Rule 7. Returns (variable actors, divergence time in s from scene start, list of violations)."""
    A, B = ab_scenes(scenes)
    if not A: return [], None, []
    var = E.meta.get("variable", {}).get("actors") or E.meta.get("key", [None])[:1]
    ea = {_sig(e, A["start_sec"]) for e in A["events"] if e["type"] not in IGNORE_EVENTS}
    eb = {_sig(e, B["start_sec"]) for e in B["events"] if e["type"] not in IGNORE_EVENTS}
    diff = sorted((ea - eb) | (eb - ea))
    tv = min([d[0] for d in diff if d[2] in var] or [99.0])
    bad = sorted({f"{d[2]} {d[1]} at +{d[0]} s" for d in diff if d[2] not in var and d[0] < tv})
    return var, (tv if tv < 99 else None), bad


def _role(E, pid, lang="en"):
    p = next((p for p in E.players if p["id"] == pid), None)
    if not p: return pid
    return p.get("role_es" if lang == "es" and E.football else "role_en", pid)


def _end_positions(E, scene):
    pos = {k: (v["x"], v["y"]) for k, v in (scene.get("initial_state") or {}).get("positions", {}).items()}
    for e in sorted(scene["events"], key=lambda e: e["time_sec"]):
        if e.get("actor_id") and e.get("to") and e["type"] not in E_BALL(E):
            pos[e["actor_id"]] = (e["to"]["x"], e["to"]["y"])
    return pos


def E_BALL(E):
    import pitchlib
    return pitchlib.BALL_EVENTS


def reference(E, scenes):
    m = E.meta
    if m.get("reference"): return m["reference"]
    k = m.get("key", [E.players[0]["id"]])[0]
    p = next(p for p in E.players if p["id"] == k)
    x, y = p["initial_position"]["x"], p["initial_position"]["y"]
    lines = "pitch lines and mowing stripes" if E.football else "court/field lines"
    return (f"White ground mark at {k}'s starting spot ({x:g},{y:g}) plus the {lines}; anchored to the ground, never moves with a player or the camera, "
            "in frame from the setup through the explanation", (x, y))


def variable_text(E, scenes):
    var, tv, _ = variable_check(E, scenes)
    m = E.meta.get("variable", {})
    if m.get("en"): return m["en"], m.get("es", "")
    if not var: return "NONE (no A/B comparison)", "NINGUNA (sin comparación A/B)"
    who_en = ", ".join(f"{_role(E, v)} ({v})" for v in var); who_es = ", ".join(f"{_role(E, v, 'es')} ({v})" for v in var)
    t = f"+{tv:g} s" if tv is not None else "the freeze"
    return (f"Only what {who_en} does changes; camera, scale, start, every other actor's path and speed are identical until {t} into the play",
            f"Solo cambia lo que hace {who_es}; cámara, escala, inicio y el recorrido y la velocidad de los demás son idénticos hasta {t} de la jugada")


def three_panels_md(E, P):
    S = P["scenes"]; m = E.meta; loc = E.loc
    A, B = ab_scenes(S)
    ref, _ = reference(E, S)
    ven, ves = variable_text(E, S)
    key = m.get("key", [])[:3]

    def where(sc):
        if not sc: return ""
        pos = _end_positions(E, sc)
        return "; ".join(f"{k} ({_role(E, k)}) at ({pos[k][0]:g},{pos[k][1]:g})" for k in key if k in pos)

    def moves(sc):
        if not sc: return ""
        mv = [f"{e['actor_id']} {e['type'].replace('_', ' ')} → ({e['to']['x']:g},{e['to']['y']:g})" for e in sc["events"]
              if e.get("actor_id") and e.get("to") and e["type"] not in IGNORE_EVENTS][:4]
        return "; ".join(mv)

    s1 = S[0]
    rows = [("1. The question", f"Start state. {where(s1)}. Headline on screen from frame 0.", s1),
            ("2. The obstacle (same side, same framing)", f"A, frozen on the error: {where(A)}. Movement: {moves(A)}.", A),
            ("3. The proof", f"B, frozen on the answer: {where(B)}. Movement: {moves(B)}.", B)]
    head = "| Panel | Drawing (positions, direction of movement) | " + " | ".join(f"VO {l.upper()}" for l in loc) + " |"
    L = ["## Three panels (docs/TECNICA_VISUAL.md)", "",
         "Designed from panel 3 backwards. Panel 3 must answer panel 1: on the last image the viewer can point at the answer. Juan's script approval covers these panels; no production without it.", "",
         f"- **Drawable answer:** {m.get('drawable', m.get('solution', ''))}",
         f"- **Fixed reference (the ladder):** {ref}.",
         f"- **Single variable:** {ven}." + (f"  \n  ES: {ves}." if E.football and ves else ""),
         f"- **Visible stake (the larva):** the question in the headline stays open until the B freeze.", "",
         head, "|---|---|" + "---|" * len(loc)]
    for name, drawing, sc in rows:
        rows_vo = [(sc or {}).get(f"voiceover_{l}", "") or "(silence)" for l in loc]
        rows_vo = [v.replace("|", "/") for v in rows_vo]
        L.append(f"| {name} | {drawing} | " + " | ".join(rows_vo) + " |")
    L += ["", "**Sources:** " + "; ".join(f"[{t}]({u})" for t, u, _ in m.get("sources", [])),
          f"  \n**Simplifications:** {m.get('risk_notes', '')}",
          f"  \n**Hardest shot:** {B['id'] + ' ' + B['name'] if B else '—'}: the contact frame and the plant foot (no gap between foot and ball, no sliding). See the 4-second rehearsal in `handoff.md`.", ""]
    return "\n".join(L)


CUT = {"S1": "The question is on screen; cut to the setup so the viewer sees what is at stake.",
       "S2": "The setup is known; cut to option A to show the obstacle."}


def _cut_reason(sc, i, S, A, B):
    if sc["id"] in CUT: return CUT[sc["id"]]
    if A and sc["id"] == A["id"]: return "A ends frozen on the error; the open question is 'what if...?', so rewind."
    if any(e["type"] == "rewind" for e in sc["events"]): return "Back on the identical start, so only the variable can explain the difference."
    if B and sc["id"] == B["id"]: return "B ends frozen on the answer; cut to explain why while the image stays."
    if i == len(S) - 1: return "End: rule + follow card."
    return "The 'why' is answered; cut to the rule."


def shot_notes_md(E, P):
    S = P["scenes"]; A, B = ab_scenes(S)
    L = ["## Per-shot notes (gaze, motion, sound, cut)", "",
         "| Shot | Dur | Framing | Gaze starts → ends | What moves | What stays fixed | Sound | Why we cut |", "|---|---|---|---|---|---|---|---|"]
    for i, sc in enumerate(S):
        cam = sc["camera"]; ev = [e for e in sc["events"] if e.get("actor_id")]
        hl = [e["actor_id"] for e in sc["events"] if e["type"] == "highlight"]
        st = (sc.get("initial_state") or {}).get("ball_holder")
        g0 = hl[0] if hl else (ev[0]["actor_id"] if ev else (st or "centre"))
        last = [e for e in ev if e["type"] not in IGNORE_EVENTS]
        g1 = (last[-1].get("target_id") or last[-1]["actor_id"]) if last else g0
        mv = sorted({e["actor_id"] for e in ev if e.get("to") and e["type"] not in IGNORE_EVENTS})
        snd = "; ".join(x["desc"] for x in sc.get("sfx", [])) or "VO + ambience"
        fixed = "ground mark + lines" + ("; whole frame (still)" if not mv else ("; freeze at the end" if any(e["type"] == "freeze_frame" for e in sc["events"]) else ""))
        L.append(f"| {sc['id']} | {sc['end_sec'] - sc['start_sec']:.1f} s | {cam.get('type', '')}, {cam.get('movement', '')[:70]} | {g0} → {g1} | "
                 f"{', '.join(mv) or 'nothing (still)'} | {fixed} | {snd} | {_cut_reason(sc, i, S, A, B)} |")
    L += ["", "Cuts: overlap the last frame of a shot with the first of the next and match the centre and size of the focus (rule 10). In a zoom the focus does not move on screen.", ""]
    return "\n".join(L)


def rehearsal_md(E, P):
    S = P["scenes"]; _, B = ab_scenes(S)
    if not B: return ""
    a = B["start_sec"]
    rows = []
    contact = None
    for e in sorted(B["events"], key=lambda e: e["time_sec"]):
        f0 = round((e["time_sec"] - a) * FPS); d = e.get("duration_sec", 0) or 0; f1 = round((e["time_sec"] + d - a) * FPS)
        if f0 > 4 * FPS: continue
        if e["type"] == "freeze_frame":
            rows.append((f0, min(f1, 119), "Freeze. Path lines are drawn now over the route just seen; VO explains")); continue
        what = f"{e.get('actor_id')} {e['type'].replace('_', ' ')}" + (f" → {e['target_id']}" if e.get("target_id") else "")
        rows.append((f0, f1, what))
        if contact is None and e.get("target_id"): contact = (f1, f"{e['target_id']} receives ({e['type'].replace('_', ' ')})")
    L = ["## Ensayo de 4 segundos (plano más difícil, 30 fps)", "",
         f"Plano: **{B['id']} {B['name']}**. Fotograma 0 = {a:g} s de la línea maestra. Renderizar estos 120 fotogramas a resolución final antes del resto.", "",
         "| Fotogramas | Qué pasa |", "|---|---|", *[f"| {f0}–{f1} | {w} |" for f0, f1, w in rows]]
    if contact:
        L += ["", f"**Contacto: fotograma {contact[0]}** ({contact[1]}). El golpe de sonido cae en ese fotograma exacto y se deja extinguir; sin voz encima."]
    L += ["Revisar en gris: sin hueco entre pie y balón, el pie de apoyo no patina, la referencia fija no se mueve.", ""]
    return "\n".join(L)


def qa_lines(E, P):
    S = P["scenes"]; ref, _ = reference(E, S); ven, _ = variable_text(E, S)
    q = E.meta["hook"][0]
    return [f"Fixed reference in frame and anchored to the ground during the action: {ref}",
            f"Single variable between A and B: {ven}",
            "Path lines (passes, runs, arrows) appear only at the contact/freeze, drawn over the route just seen, and leave when play resumes",
            "Nothing covers the action: captions 1-2 lines; the whole trajectory stays clear of text and of phone UI",
            f"Comprehension test without sound, done by a person: '{q}' → expected: '{E.meta.get('takeaway', '')}'. If nobody watched it: PENDIENTE: Juan in qa_report.md"]
