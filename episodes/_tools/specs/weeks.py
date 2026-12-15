"""Week configuration for the two-month batch prepared by Claude at Juan's request (2026-12-15)."""
COMMON_BLOCKERS = ["NO_DATA: no published channel performance supplied yet.",
                   "Voice, music, SFX and font licences are still PENDING for every episode.",
                   "Planned by Claude because no Codex calendar existed for this week; Codex editorial review pending.",
                   "Dates are editorial targets; nothing is published without Juan's approval."]
WEEKS = {}
WEEKS["2026-W52"] = dict(start="2026-12-21", episodes=["EP007", "EP008", "EP009", "EP010", "EP011", "EP012"],
  summary="Semana de navidad. Fútbol: tres ideas de movimiento sin balón y presión que continúan la serie de W51 (desmarque al lado ciego, recibir perfilado como paso siguiente al escaneo de EP003, y presionar con una señal). SPORT IQ: rotación defensiva en baloncesto (sigue a EP004), primer episodio de tenis (cruzado) y el pase pantalla en fútbol americano (sigue a EP005).",
  backups=[{"channel_id": "football", "title_en": "Switch of Play: Overload to Isolate", "title_es": "Cambio de frente: cargar para aislar", "note": "Reserve; scheduled for W53 if not used. No ID."},
           {"channel_id": "multisport-en", "sport": "rugby_union", "title_en": "Rugby: Draw and Pass (2v1)", "note": "Reserve; scheduled for 2027-W01 if not used. No ID."}],
  candidates=[{"idea": "Blind-side run", "sport": "football", "weighted_score": 4.4, "decision": "selected"},
              {"idea": "Receive on the half-turn", "sport": "football", "weighted_score": 4.3, "decision": "selected"},
              {"idea": "Pressing trigger: back pass", "sport": "football", "weighted_score": 4.35, "decision": "selected"},
              {"idea": "Help the helper", "sport": "basketball", "weighted_score": 4.4, "decision": "selected"},
              {"idea": "Cross-court buys time", "sport": "tennis", "weighted_score": 4.2, "decision": "selected"},
              {"idea": "Screen pass", "sport": "american_football", "weighted_score": 4.3, "decision": "selected"},
              {"idea": "Switch of play", "sport": "football", "weighted_score": 4.2, "decision": "reserve"},
              {"idea": "Draw and pass 2v1", "sport": "rugby_union", "weighted_score": 4.1, "decision": "reserve"}],
  experiment="One variable per concept: vision-cone graphic (EP007), series follow-up (EP008), out-of-possession topic (EP009), defensive rotation follow-up (EP010), first tennis/geometry (EP011), pause-and-predict format (EP012). Review 24 h and 7 d by channel, language and platform.",
  blockers=COMMON_BLOCKERS + ["Holiday week: 24, 25 and 26 Dec publication slots may underperform or be moved by Juan; dates kept on the usual Mon-Sat pattern."])
