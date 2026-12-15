"""Build script_<LANG>.md and storyboard.md from an episode's production.json.
Works for football (EN+ES) and multisport (EN only): the locales come from production.json `required_locales`."""
import json

def ts(t): return f"{t:05.2f}"

def _txt(o, lang): return o.get(f"text_{lang}", "")

def overlay_line(o, locales):
    base = f"{o['type']} ({o['target']}, {ts(o['start_sec'])}–{ts(o['end_sec'])})"
    texts = " · ".join(f"{l.upper()}: **{_txt(o, l)}**" for l in locales if _txt(o, l))
    return f"{base} → {texts}" if texts else base

CHROME = ("brand_chip_top_left", "section_chip_top_left_2")

def build_docs(D, HDR, risks, key, TITLE, coord_note=None):
    P = json.load(open(f"{D}/production.json"))
    S = P["scenes"]
    locales = [l.lower() for l in P.get("required_locales", ["EN", "ES"])]
    for lang in locales:
        h = HDR[lang]; L = []
        wc = P["audio"]["voiceover"]["word_count"][lang]
        L += [f"# {h['title']}", "",
              f"Status: **{P['status']}** · {P['version']} · {P['duration_sec']} s · {P['width']}×{P['height']} @ {P['fps']} fps"
              + (f" · channels: {', '.join(P['channel_targets'])}" if "channel_targets" in P else ""),
              f"Language: {h['lang']}", f"VO word count: **{wc}** (~{wc/2.5:.0f} s spoken at 150 wpm; the rest is pauses and freezes).", "",
              f"**Hook:** {h['hook']}", "", f"**CTA:** {h['cta']}", "", "## VO notes", *[f"- {n}" for n in h["notes"]], "",
              "## Full read (for the voice talent)", ""]
        L += [" ".join(s[f"voiceover_{lang}"] for s in S if s[f"voiceover_{lang}"]), "", "## Per scene", "",
              "| Scene | Time | Narration (literal) | On-screen text | Captions (provisional) |", "|---|---|---|---|---|"]
        for s in S:
            ovs = "<br>".join(f"**{_txt(o, lang)}** ({o['target']})" for o in s["overlays"] if _txt(o, lang) and o["type"] not in CHROME) or "—"
            cues = "<br>".join(f"{ts(c['start_sec'])}–{ts(c['end_sec'])} {c['text']}" for c in s[f"caption_cues_{lang}"]) or "—"
            L.append(f"| {s['id']} {s['name']} | {ts(s['start_sec'])}–{ts(s['end_sec'])} | {s[f'voiceover_{lang}'] or '(silence)'} | {ovs} | {cues} |")
        brand = next((_txt(o, lang) for s in S for o in s["overlays"] if o["type"] == "brand_chip_top_left"), "")
        secs = " → ".join(dict.fromkeys(_txt(o, lang) for s in S for o in s["overlays"] if o["type"] == "section_chip_top_left_2"))
        L += ["", f"Brand chip (whole piece): **{brand}**  ", f"Section chips: {secs}", "",
              "Captions are provisional: re-align them to the real VO waveform before render. If a line does not fit its scene, rewrite the line; never move the sporting action."]
        open(f"{D}/script_{lang.upper()}.md", "w").write("\n".join(L) + "\n")

    # storyboard
    detail = P.get("coordinate_system_detail", {})
    L = [f"{TITLE} · storyboard.md", "",
         f"One master timeline{' for EN and ES' if len(locales) == 2 else ' (EN only)'}. Source of truth: `production.json` (this file is generated from it).", "",
         f"**Coordinates:** {coord_note or P['coordinate_system']}", ""]
    if detail:
        L += ["```json", json.dumps(detail, ensure_ascii=False, indent=1), "```", ""]
    roles = [f"role_{l}" for l in locales]
    L += ["## Teams and actors (initial position)", "", "| ID | Team | " + " | ".join(r.replace("role_", "Role ").upper() for r in roles) + " | x | y |",
          "|" + "---|" * (4 + len(roles))]
    for p in P["players"]:
        L.append(f"| {p['id']} | {p['team']} | " + " | ".join(p[r] for r in roles) + f" | {p['initial_position']['x']} | {p['initial_position']['y']} |")
    L += ["", "Teams: " + "; ".join(f"{t['id']} = {t.get('name_en', t['id'])} ({t.get('kit_primary', '')})" for t in P["teams"]),
          f"Initial state: {json.dumps(P.get('initial_state', P.get('initial_ball_state')), ensure_ascii=False)}", ""]
    for s in S:
        st = s["initial_state"]
        holder = st.get("ball_holder")
        L += [f"## {s['id']} · {s['name']} · {ts(s['start_sec'])}–{ts(s['end_sec'])} s", "",
              f"**Camera:** {s['camera']['type']}, target ({s['camera']['target']['x']},{s['camera']['target']['y']}), FOV {s['camera'].get('fov_deg_vertical', '—')}°, {s['camera']['movement']}.", "",
              "**Initial state (key actors):** " + (f"ball holder {holder}; " if "ball_holder" in st else "")
              + "; ".join(f"{k} ({st['positions'][k]['x']},{st['positions'][k]['y']})" for k in key if k in st.get("positions", {}))
              + (f"; ball {st['ball_position']}" if 'ball_position' in st else "")
              + (f". Freeze of master time {st['freeze_of_master_time_sec']} s." if 'freeze_of_master_time_sec' in st else "")
              + (f" {st['note']}" if 'note' in st else ""), ""]
        if "restore_state_at_end" in s:
            L += [f"**Rewind restore:** ends exactly on `restore_state_at_end` (master time {s['restore_state_at_end']['restored_from_time_sec']} s).", ""]
        if s["events"]:
            L += ["| t (s) | Event | Actor | Target | From → To | Dur (s) | Notes |", "|---|---|---|---|---|---|---|"]
            for e in sorted(s["events"], key=lambda e: e["time_sec"]):
                ft = f"({e['from']['x']},{e['from']['y']}) → ({e['to']['x']},{e['to']['y']})" if "from" in e else "—"
                L.append(f"| {ts(e['time_sec'])} | {e['type']} | {e['actor_id']} | {e.get('target_id', '—')} | {ft} | {e.get('duration_sec', '—')} | {e['notes']} |")
            L.append("")
        L += ["**Overlays:**", *[f"- {overlay_line(o, locales)}" for o in s["overlays"]], ""]
        L += [f"**VO {l.upper()}:** {s[f'voiceover_{l}'] or '(silence)'}  " for l in locales]
        L += ["", f"**Transition:** {s['transition']}.  **Audio/SFX:** " + ("; ".join(f"{x['time_sec']} s {x['desc']}" for x in s['sfx']) or "—"), ""]
    L += ["## Risks per scene", "", *[f"- **{k}:** {v}" for k, v in risks.items()]]
    open(f"{D}/storyboard.md", "w").write("\n".join(L) + "\n")
    return "ok"
