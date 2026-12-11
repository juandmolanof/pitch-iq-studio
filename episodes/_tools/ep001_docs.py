import json, sys
D = sys.argv[1]
P = json.load(open(f"{D}/production.json"))
S = P["scenes"]

def ts(t): return f"{t:05.2f}"

def overlay_text(o, lang):
    t = o[f"text_{lang}"]
    return f"{o['type']} → **{t}** ({o['target']}, {ts(o['start_sec'])}–{ts(o['end_sec'])})" if t else f"{o['type']} ({o['target']}, {ts(o['start_sec'])}–{ts(o['end_sec'])})"

HDR = {
 "en": dict(title="EP001 — The Third-Man Run · script_EN.md", lang="English (international). First mention: 'football'.",
            hook="That pass looks open. It isn't.", cta="Follow for more (on-screen); no spoken CTA beyond the rule.",
            notes=["Tone: calm, confident coach talking to an amateur player. Not hype, not shouty.",
                   "Pace: ~150 wpm, breathe at full stops. Leave the S3 'Let's rewind.' isolated.",
                   "Pronunciation: 'layoff' = LAY-off. 'centre-back' British spelling in captions; VO may say it naturally.",
                   "Avoid 'one-two' / 'wall pass' (that is A→B→A, not a third-man run)."]),
 "es": dict(title="EP001 — El tercer hombre · script_ES.md", lang="Español latinoamericano neutro (tuteo, sin voseo; 'arco', 'balón').",
            hook="Ese pase parece libre. No lo está.", cta="Síguenos para más (en pantalla); sin CTA hablado aparte de la regla.",
            notes=["Tono: entrenador tranquilo y seguro que le habla a un jugador amateur. Sin gritar.",
                   "Ritmo: ~150 palabras por minuto, pausa en cada punto. 'Retrocedamos.' aislado.",
                   "Pronunciación: 'descarga' = des-CAR-ga. Evitar regionalismos: no 'volante' (usar 'mediocampista'), no 'portería' (usar 'arco').",
                   "No decir 'pared' (pared = A→B→A). Aquí es una descarga para un tercero."]),
}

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
L = ["# EP001 — Third-Man Run / El tercer hombre · storyboard.md", "",
     f"Línea temporal maestra única para EN y ES. Fuente de verdad: `production.json` (este documento se genera a partir de él). Coordenadas normalizadas 0–100: x longitudinal (0 = arco propio de A, 100 = arco rival), y transversal (0 = banda izquierda, 100 = banda derecha mirando hacia donde ataca A). Cancha de 105×68 m: x_m = x·1.05, y_m = y·0.68.", "",
     "## Equipos y jugadores (posición inicial)", "", "| ID | Equipo | Rol EN | Rol ES | x | y |", "|---|---|---|---|---|---|"]
for p in P["players"]:
    L.append(f"| {p['id']} | {p['team']} | {p['role_en']} | {p['role_es']} | {p['initial_position']['x']} | {p['initial_position']['y']} |")
L += ["", f"Colores: A {P['teams'][0]['kit_primary']} (azul), D {P['teams'][1]['kit_primary']} (naranja). Balón inicial: {P['initial_ball_state']}", ""]
key = ["A4", "A8", "A9", "D5", "D6", "D3", "D1"]
for s in S:
    st = s["initial_state"]
    L += [f"## {s['id']} · {s['name']} · {ts(s['start_sec'])}–{ts(s['end_sec'])} s", "",
          f"**Objetivo:** {s['name']}.  **Cámara:** {s['camera']['type']}, objetivo ({s['camera']['target']['x']},{s['camera']['target']['y']}), FOV {s['camera']['fov_deg_vertical']}°, {s['camera']['movement']}.", "",
          f"**Estado inicial (clave):** poseedor {st['ball_holder']}; " + "; ".join(f"{k} ({st['positions'][k]['x']},{st['positions'][k]['y']})" for k in key) + (f"; balón {st['ball_position']}" if 'ball_position' in st else "") + (f". Freeze del tiempo maestro {st['freeze_of_master_time_sec']} s." if 'freeze_of_master_time_sec' in st else ""), ""]
    if "restore_state_at_end" in s:
        L += [f"**Restauración al final del rewind:** idéntico al estado inicial de S2 (tiempo maestro {s['restore_state_at_end']['restored_from_time_sec']} s).", ""]
    if s["events"]:
        L += ["| t (s) | Evento | Actor | Destino | Desde → Hasta | Dur (s) | Notas |", "|---|---|---|---|---|---|---|"]
        for e in sorted(s["events"], key=lambda e: e["time_sec"]):
            ft = f"({e['from']['x']},{e['from']['y']}) → ({e['to']['x']},{e['to']['y']})" if "from" in e else "—"
            L.append(f"| {ts(e['time_sec'])} | {e['type']} | {e['actor_id']} | {e.get('target_id','—')} | {ft} | {e.get('duration_sec','—')} | {e['notes']} |")
        L.append("")
    L += ["**Marcas visuales / overlays:**", *[f"- {overlay_text(o,'en')} · ES: **{o['text_es'] or '—'}**" for o in s["overlays"]], "",
          f"**VO EN:** {s['voiceover_en']}  ", f"**VO ES:** {s['voiceover_es']}", "",
          f"**Transición:** {s['transition']}.  **Audio/SFX:** " + ("; ".join(f"{x['time_sec']} s {x['desc']}" for x in s['sfx']) or "—"), ""]
risks = {
 "S1": "Que el chip '¿LIBRE?' tape a A8: colócalo 40 px por encima de la cabeza.",
 "S2": "Que la intercepción parezca 'teletransporte': D6 debe moverse antes de que llegue el balón (arranca en 4.0 s). La rampa 0.5x es solo visual.",
 "S3": "El rewind debe terminar en el estado exacto. Cualquier deriva de posición rompe la comparación A/B.",
 "S4": "Que no se vea el hueco: la zona verde debe quedar entre D4 y D3, detrás de D5.",
 "S5": "Eventos muy seguidos (15.5–17.6 s): verificar que A8 nunca pase por delante de D6 (curva por detrás, vía (55,60.5)). Fuera de juego: A8 a la altura o detrás del balón en 16.65 s.",
 "S6": "No sugerir un gol garantizado: la narración no menciona el gol.",
 "S7": "El freeze debe ser del instante 16.65 s (descarga), no del gol.",
 "S8": "Textos sin mezcla de idiomas; la tarjeta ES es más larga, así que revisar el ajuste de línea.",
}
L += ["## Riesgos por escena", "", *[f"- **{k}:** {v}" for k, v in risks.items()]]
open(f"{D}/storyboard.md", "w").write("\n".join(L) + "\n")
print("ok")
