import json, sys

def ts(t): return f"{t:05.2f}"

def overlay_text(o, lang):
    t = o[f"text_{lang}"]
    return f"{o['type']} → **{t}** ({o['target']}, {ts(o['start_sec'])}–{ts(o['end_sec'])})" if t else f"{o['type']} ({o['target']}, {ts(o['start_sec'])}–{ts(o['end_sec'])})"

def build_docs(D, HDR, risks, key, TITLE):
    P = json.load(open(f"{D}/production.json"))
    S = P["scenes"]
    for lang in ("en", "es"):
        h = HDR[lang]; L = []
        wc = P["audio"]["voiceover"]["word_count"][lang]
        L += [f"# {h['title']}", "", f"Estado / Status: **{P['status']}** · {P['version']} · Duración {P['duration_sec']} s · {P['width']}×{P['height']} @ {P['fps']} fps",
              f"Idioma / Language: {h['lang']}", f"Palabras de narración / VO word count: **{wc}** (~{wc/2.5:.0f} s hablados a 150 wpm; el resto son pausas y freezes).", "",
              f"**Hook (0–3 s):** {h['hook']}", "", f"**CTA:** {h['cta']}", "", "## Notas de locución / VO notes", *[f"- {n}" for n in h["notes"]], "",
              "## Narración completa / Full read (para locutor / for the voice talent)", ""]
        L += [" ".join(s[f"voiceover_{lang}"] for s in S), "", "## Por escena / Per scene", "",
              "| Escena | Tiempo | Narración (literal) | Rótulos en pantalla | Subtítulos (provisionales) |", "|---|---|---|---|---|"]
        for s in S:
            ovs = "<br>".join(f"**{o[f'text_{lang}']}** ({o['target']})" for o in s["overlays"] if o[f"text_{lang}"] and o["type"] not in ("brand_chip_top_left", "section_chip_top_left_2")) or "—"
            cues = "<br>".join(f"{ts(c['start_sec'])}–{ts(c['end_sec'])} {c['text']}" for c in s[f"caption_cues_{lang}"])
            L.append(f"| {s['id']} {s['name']} | {ts(s['start_sec'])}–{ts(s['end_sec'])} | {s[f'voiceover_{lang}']} | {ovs} | {cues} |")
        brand = next(o for o in S[0]["overlays"] if o["type"] == "brand_chip_top_left")[f"text_{lang}"]
        secs = " → ".join(dict.fromkeys(next(o for o in s["overlays"] if o["type"] == "section_chip_top_left_2")[f"text_{lang}"] for s in S))
        L += ["", f"Chip de marca (toda la pieza): **{brand}**  ", f"Chip de sección: {secs}", "",
              "Los subtítulos son provisionales: se re-alinean con la forma de onda de la voz real antes del render. Si una frase no cabe en su escena, se reescribe la frase; no se mueve la jugada."]
        open(f"{D}/script_{lang.upper()}.md", "w").write("\n".join(L) + "\n")

    # storyboard
    L = [f"{TITLE} · storyboard.md", "",
         f"Línea temporal maestra única para EN y ES. Fuente de verdad: `production.json` (este documento se genera a partir de él). Coordenadas normalizadas 0–100: x longitudinal (0 = arco propio de A, 100 = arco rival), y transversal (0 = banda izquierda, 100 = banda derecha mirando hacia donde ataca A). Cancha de 105×68 m: x_m = x·1.05, y_m = y·0.68.", "",
         "## Equipos y jugadores (posición inicial)", "", "| ID | Equipo | Rol EN | Rol ES | x | y |", "|---|---|---|---|---|---|"]
    for p in P["players"]:
        L.append(f"| {p['id']} | {p['team']} | {p['role_en']} | {p['role_es']} | {p['initial_position']['x']} | {p['initial_position']['y']} |")
    L += ["", f"Colores: A {P['teams'][0]['kit_primary']} (azul), D {P['teams'][1]['kit_primary']} (naranja). Balón inicial: {P['initial_ball_state']}", ""]
    for s in S:
        st = s["initial_state"]
        L += [f"## {s['id']} · {s['name']} · {ts(s['start_sec'])}–{ts(s['end_sec'])} s", "",
              f"**Objetivo:** {s['name']}.  **Cámara:** {s['camera']['type']}, objetivo ({s['camera']['target']['x']},{s['camera']['target']['y']}), FOV {s['camera']['fov_deg_vertical']}°, {s['camera']['movement']}.", "",
              f"**Estado inicial (clave):** poseedor {st['ball_holder']}; " + "; ".join(f"{k} ({st['positions'][k]['x']},{st['positions'][k]['y']})" for k in key) + (f"; balón {st['ball_position']}" if 'ball_position' in st else "") + (f". Freeze del tiempo maestro {st['freeze_of_master_time_sec']} s." if 'freeze_of_master_time_sec' in st else ""), ""]
        if "restore_state_at_end" in s:
            L += [f"**Restauración al final del rewind:** el estado vuelve exactamente al de `restore_state_at_end` (tiempo maestro {s['restore_state_at_end']['restored_from_time_sec']} s).", ""]
        if s["events"]:
            L += ["| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |", "|---|---|---|---|---|---|---|"]
            for e in sorted(s["events"], key=lambda e: e["time_sec"]):
                ft = f"({e['from']['x']},{e['from']['y']}) → ({e['to']['x']},{e['to']['y']})" if "from" in e else "—"
                L.append(f"| {ts(e['time_sec'])} | {e['type']} | {e['actor_id']} | {e.get('target_id','—')} | {ft} | {e.get('duration_sec','—')} | {e['notes']} |")
            L.append("")
        L += ["**Marcas visuales / overlays:**", *[f"- {overlay_text(o,'en')} · ES: **{o['text_es'] or '—'}**" for o in s["overlays"]], "",
              f"**VO EN:** {s['voiceover_en']}  ", f"**VO ES:** {s['voiceover_es']}", "",
              f"**Transición:** {s['transition']}.  **Audio/SFX:** " + ("; ".join(f"{x['time_sec']} s {x['desc']}" for x in s['sfx']) or "—"), ""]
    L += ["## Riesgos por escena", "", *[f"- **{k}:** {v}" for k, v in risks.items()]]
    open(f"{D}/storyboard.md", "w").write("\n".join(L) + "\n")


    return 'ok'

if __name__ == '__main__':
    pass
