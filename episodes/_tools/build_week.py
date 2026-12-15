"""Build every episode of one or more weeks from episodes/_tools/specs/ (epkit).

    python3 episodes/_tools/build_week.py 2026-W52            # packages + calendar + registry rows + combined social copy
    python3 episodes/_tools/build_week.py 2026-W52 --only EP007

Writes episodes/EPxxx/*, editorial/weekly/<week>/calendar.{json,md}, updates editorial/episode_registry.csv rows for the
week's episodes (status SCRIPT_READY) and writes episodes/_social/copies-redes_<week>.md.
"""
import csv, datetime as dt, importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "specs"))
import epkit
from weeks import WEEKS

def load(eid):
    mod = importlib.import_module(eid.lower()); return mod.build()

def build_week(week, only=None):
    W = WEEKS[week]; eps = []; bad = False
    Es = [load(eid) for eid in W["episodes"] if not only or eid in only]
    write_registry(week, [(E, None) for E in Es])
    for E in Es:
        eid = E.id; errs, warn, _ = E.write(REPO)
        P = json.load(open(f"{REPO}/episodes/{eid}/production.json"))
        wc = P["audio"]["voiceover"]["word_count"]
        print(f"{eid} {E.sport:18s} {P['duration_sec']:5.1f}s words {wc}  " + ("OK" if not errs else "ERRORS"))
        for x in errs: print("   ERR", x); bad = True
        for x in warn: print("   warn", x)
        eps.append((E, P))
    if only: return bad
    write_calendar(week, W, eps); write_social(week, eps)
    return bad

def write_calendar(week, W, eps):
    start = dt.date.fromisoformat(W["start"]); end = start + dt.timedelta(days=6)
    cal = {"week_id": week, "timezone": "America/Bogota", "start_date": str(start), "end_date": str(end), "data_status": "NO_DATA",
           "planning_status": "REVIEWED", "planned_by": "Claude (creative) at Juan's request on 2026-12-15, because no Codex calendar existed for this week. Codex editorial review: PENDING.",
           "schema_version": 3, "channel_config_version": "3.0",
           "episodes": [E.calendar_entry(P) for E, P in eps], "backup_ideas": W["backups"], "candidates": W.get("candidates", []),
           "weekly_experiment": W["experiment"], "blockers": W["blockers"]}
    D = f"{REPO}/editorial/weekly/{week}"; os.makedirs(D, exist_ok=True)
    json.dump(cal, open(f"{D}/calendar.json", "w"), ensure_ascii=False, indent=2)
    L = [f"# Calendario {week} ({start} → {end}, America/Bogota)", "",
         "## Resumen ejecutivo", "", W["summary"], "",
         "Planificado por **Claude a pedido de Juan (2026-12-15)**: Codex no había preparado esta semana. Las fuentes están verificadas en cada `research.md`; la puntuación es criterio editorial, no probabilidad de viralidad. Revisión de Codex pendiente. Sin datos de rendimiento (NO_DATA).", "",
         "| Fecha | EP | Canal | Deporte | Título EN | Título ES | Formato | Dur. |", "|---|---|---|---|---|---|---|---|"]
    for E, P in eps:
        e = E.calendar_entry(P)
        L.append(f"| {e['proposed_publish_date']} | {e['episode_id']} | {e['channel_id']} | {e['sport']} | {e['title_en']} | {e.get('title_es', '—')} | {e['visual_format']} | {e['target_duration_sec']} s |")
    L += [""]
    for E, P in eps:
        e = E.calendar_entry(P)
        L += [f"## {e['episode_id']} · {e['title_en']}" + (f" / {e['title_es']}" if 'title_es' in e else ""), "",
              f"- Hook EN: {e['hook_en']}" + (f"  \n- Hook ES: {e['hook_es']}" if 'hook_es' in e else ""),
              f"- Objetivo: {e['learning_objective_en']}", f"- Problema → solución: {e['problem']} → {e['solution']}",
              f"- Regla: {e['key_takeaway']}", f"- CTA: {e['cta_en']}" + (f" / {e['cta_es']}" if 'cta_es' in e else ""),
              f"- Hipótesis: {e['performance_hypothesis']}", f"- Riesgos: {e['risk_notes']}", f"- Puntuación editorial: {e['score']}",
              "- Fuentes: " + "; ".join(f"[{s['title']}]({s['url']})" for s in e["sources"]), ""]
    L += ["## Reservas (sin ID)", "", *[f"- [{b['channel_id']}] {b['title_en']}" + (f" / {b['title_es']}" if b.get('title_es') else "") + f": {b['note']}" for b in W["backups"]], "",
          "## Experimento de la semana", "", W["experiment"], "", "## Bloqueos", "", *[f"- {b}" for b in W["blockers"]], ""]
    open(f"{D}/calendar.md", "w").write("\n".join(L))

def write_registry(week, eps):
    path = f"{REPO}/editorial/episode_registry.csv"
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8"))); fields = list(rows[0].keys())
    have = {r["episode_id"]: r for r in rows}
    for E, P in eps:
        r = {"episode_id": E.id, "sport": E.sport, "title_en": E.meta["title"][0], "title_es": E.meta["title"][1] if E.football else "",
             "week_id": week, "status": "SCRIPT_READY", "qa_en": "PENDING", "qa_es": "PENDING" if E.football else "", "published_en": "", "published_es": "",
             "updated_at": "2026-12-15T12:00:00-05:00", "notes": "Claude package ready (" + week + ", planned by Claude at Juan's request); awaits Juan approval",
             "channel_id": "football-en" if E.football else "multisport-en", "required_locales": "EN,ES" if E.football else "EN"}
        if E.id in have:
            if have[E.id]["status"] not in ("PLANNED", "SCRIPT_READY", "IDEA"): raise SystemExit(f"{E.id} is {have[E.id]['status']}: not touching it")
            have[E.id].update(r)
        else: rows.append(r)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

def write_social(week, eps):
    D = f"{REPO}/episodes/_social"; os.makedirs(D, exist_ok=True)
    L = [f"# Copies para redes · {week}", "", "Instagram Reels, TikTok y YouTube Shorts por episodio. Borradores: no publicar sin el visto bueno de Juan.", ""]
    for E, P in sorted(eps, key=lambda x: x[0].date):
        body = open(f"{REPO}/episodes/{E.id}/social_copy.md").read().split("\n", 1)[1]
        L += [f"# {E.id} · {E._title()}", body, "---", ""]
    open(f"{D}/copies-redes_{week}.md", "w").write("\n".join(L))

if __name__ == "__main__":
    weeks = [a for a in sys.argv[1:] if not a.startswith("--") and not a.startswith("EP")]
    only = [a for a in sys.argv[1:] if a.startswith("EP")] or None
    bad = False
    for w in weeks: bad |= bool(build_week(w, only))
    sys.exit(1 if bad else 0)
