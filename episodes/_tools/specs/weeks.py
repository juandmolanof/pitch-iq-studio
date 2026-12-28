"""Week configuration for the two-month batch prepared by Claude at Juan's request (2026-12-15)."""
COMMON_BLOCKERS = ["NO_DATA: no published channel performance supplied yet.",
                   "Voice, music, SFX and font licences are still PENDING for every episode.",
                   "Planned by Claude because no Codex calendar existed for this week; Codex editorial review pending.",
                   "Dates are editorial targets; nothing is published without Juan's approval."]
WEEKS = {}
WEEKS["2026-W52"] = dict(start="2026-12-21", episodes=["EP007", "EP008", "EP009", "EP010", "EP011", "EP012"],
  summary="Semana de navidad. Fútbol: tres ideas de movimiento sin balón y presión que continúan la serie de W51 (desmarque al lado ciego, recibir perfilado como paso siguiente al escaneo de EP003, y presionar con una señal). SPORT IQ: rotación defensiva en baloncesto (sigue a EP004), primer episodio de tenis (cruzado) y el pase pantalla en fútbol americano (sigue a EP005).",
  backups=[{"channel_id": "football", "title_en": "Switch of Play: Overload to Isolate", "title_es": "Cambio de frente: cargar para aislar", "note": "Reserve; scheduled for W53 if not used. No ID."},
           {"channel_id": "multisport-en", "sport": "american_football", "title_en": "The Blitz: Throw Hot", "note": "Reserve; scheduled for 2026-W53 if not used. No ID."}],
  candidates=[{"idea": "Blind-side run", "sport": "football", "weighted_score": 4.4, "decision": "selected"},
              {"idea": "Receive on the half-turn", "sport": "football", "weighted_score": 4.3, "decision": "selected"},
              {"idea": "Pressing trigger: back pass", "sport": "football", "weighted_score": 4.35, "decision": "selected"},
              {"idea": "Help the helper", "sport": "basketball", "weighted_score": 4.4, "decision": "selected"},
              {"idea": "Cross-court buys time", "sport": "tennis", "weighted_score": 4.2, "decision": "selected"},
              {"idea": "Screen pass", "sport": "american_football", "weighted_score": 4.3, "decision": "selected"},
              {"idea": "Switch of play", "sport": "football", "weighted_score": 4.2, "decision": "reserve"},
              {"idea": "Hot route vs blitz", "sport": "american_football", "weighted_score": 4.3, "decision": "reserve"}],
  experiment="One variable per concept: vision-cone graphic (EP007), series follow-up (EP008), out-of-possession topic (EP009), defensive rotation follow-up (EP010), first tennis/geometry (EP011), pause-and-predict format (EP012). Review 24 h and 7 d by channel, language and platform.",
  blockers=COMMON_BLOCKERS + ["Holiday week: 24, 25 and 26 Dec publication slots may underperform or be moved by Juan; dates kept on the usual Mon-Sat pattern."])

WEEKS["2026-W53"] = dict(start="2026-12-28", episodes=["EP013", "EP014", "EP015", "EP016", "EP017", "EP018"],
  summary="Semana de fin de año. Fútbol: cambio de frente (carga para aislar), defensa del uno contra uno y presión tras pérdida. SPORT IQ (prioridad de Juan: fútbol americano, básquet y tenis): la hot route contra el blitz, dónde recuperarse en tenis (la bisectriz) y el corte por la puerta de atrás en baloncesto.",
  backups=[{"channel_id": "football", "title_en": "The Wall Pass (One-Two)", "title_es": "La pared", "note": "Reserve; scheduled for 2027-W01. No ID."},
           {"channel_id": "multisport-en", "sport": "tennis", "title_en": "Tennis: The Split Step", "note": "Reserve; scheduled for 2027-W01. No ID."}],
  experiment="One variable per concept: wide camera (EP013), 'don't do this' hook (EP014), showing a regain (EP015), blitz/hot-route NFL concept (EP016), contrarian 'not the centre' hook in tennis (EP017), offensive answer to denial (EP018).",
  blockers=COMMON_BLOCKERS + ["Holiday week: 31 Dec, 1 Jan and 2 Jan slots may underperform or be moved by Juan."])

WEEKS["2027-W01"] = dict(start="2027-01-04", episodes=["EP019", "EP020", "EP021", "EP022", "EP023", "EP024"],
  summary="Primera semana del año. Fútbol: recibir entre líneas, el 1 contra 1 «¿encima o lejos?» (leer al defensor antes de recibir) y la pared. SPORT IQ: la defensa en transición en básquet (aro, balón, tu hombre), la RPO y la pantalla al centro en fútbol americano.",
  backups=[{"channel_id": "football", "title_en": "Timing the Run: Stay Onside", "title_es": "El tiempo del desmarque: no quedes en fuera de juego", "note": "Reserve; scheduled for 2027-W02. No ID."},
           {"channel_id": "multisport-en", "sport": "basketball", "title_en": "Basketball: The Closeout", "note": "Reserve; scheduled for 2027-W02. No ID."}],
  experiment="One variable per concept: drawn horizontal lines (EP019), first offensive 1v1 in second person (EP020), beginner combination (EP021), numbered priority rule in basketball defense (EP022), read-one-defender explainer (EP023), contrarian 'let them in' hook (EP024).",
  blockers=COMMON_BLOCKERS)

WEEKS["2027-W02"] = dict(start="2027-01-11", episodes=["EP025", "EP026", "EP027", "EP028", "EP029", "EP030"],
  summary="Fútbol: desmarque en curva para no quedar en fuera de juego (Regla 11), soltar a tu marca con un doble movimiento y la amplitud del extremo. SPORT IQ: closeout en básquet, la zona exterior con corte hacia atrás en fútbol americano y atacar el closeout en básquet.",
  backups=[{"channel_id": "football", "title_en": "The False Nine Drop", "title_es": "El falso nueve", "note": "Reserve; scheduled for 2027-W03. No ID."},
           {"channel_id": "multisport-en", "sport": "basketball", "title_en": "Basketball: Beat the 2-3 Zone", "note": "Reserve; scheduled for 2027-W03. No ID."}],
  experiment="One variable per concept: rule graphic (offside line, EP025), offensive 1v1 off the ball in second person (EP026), off-the-ball value hook (EP027), pure technique (EP028), first run-game episode (EP029), attack side of Tuesday's closeout (EP030).",
  blockers=COMMON_BLOCKERS)

WEEKS["2027-W03"] = dict(start="2027-01-18", episodes=["EP031", "EP032", "EP033", "EP034", "EP035", "EP036"],
  summary="Fútbol: el falso nueve, el 1 contra 1 por la banda (toma lo que te da) y la cobertura del segundo defensor. SPORT IQ: aproximación paralela en tenis, atacar la zona 2-3 por el poste alto en básquet y cómo atacar la Cover 2.",
  backups=[{"channel_id": "football", "title_en": "The Cutback Zone", "title_es": "La zona del pase atrás", "note": "Reserve; scheduled for 2027-W04. No ID."},
           {"channel_id": "multisport-en", "sport": "american_football", "title_en": "The Mesh vs Man Coverage", "note": "Reserve; scheduled for 2027-W04. No ID."}],
  experiment="One variable per concept: famous-concept title (EP031), wide 1v1 debate CTA (EP032), two-defender rule (EP033), lane graphics in tennis (EP034), zone-buster for amateur coaches (EP035), zone shading (EP036).",
  blockers=COMMON_BLOCKERS)

WEEKS["2027-W04"] = dict(start="2027-01-25", episodes=["EP037", "EP038", "EP039", "EP040", "EP041", "EP042"],
  summary="Fútbol: el pase atrás desde la línea de fondo, atacar el pase en vez de esperarlo y el repliegue hacia el propio arco. SPORT IQ: penetrar y doblar en básquet, el mesh contra marca personal en fútbol americano y el 'por el medio' en dobles de tenis.",
  backups=[{"channel_id": "football", "title_en": "Counterattack: Run Wide", "title_es": "Contraataque: abre la carrera", "note": "Reserve; scheduled for 2027-W05. No ID."},
           {"channel_id": "multisport-en", "sport": "basketball", "title_en": "Basketball: Box Out", "note": "Reserve; scheduled for 2027-W05. No ID."}],
  experiment="One variable per concept: 'why not just cross?' debate hook (EP037), one-habit 1v1 fix (EP038), effort-is-not-enough angle (EP039), single-player spacing (EP040), 'near collision' curiosity hook (EP041), first doubles episode (EP042).",
  blockers=COMMON_BLOCKERS)

WEEKS["2027-W05"] = dict(start="2027-02-01", episodes=["EP043", "EP044", "EP045", "EP046", "EP047", "EP048"],
  summary="Fútbol: abrir la carrera en el contraataque, el control orientado para superar al defensor y el lateral que se mete al medio. SPORT IQ: box out en básquet, cuatro verticales contra Cover 3 en fútbol americano y el globo contra el que sube a la red en tenis.",
  backups=[{"channel_id": "football", "title_en": "Low Block: Shift as One", "title_es": "Bloque bajo: muévanse juntos", "note": "Reserve; scheduled for 2027-W06. No ID."},
           {"channel_id": "multisport-en", "sport": "tennis", "title_en": "Tennis: Serve +1", "note": "Reserve; scheduled for 2027-W06. No ID."}],
  experiment="One variable per concept: paradox numbers hook (EP043), technique 1v1 'one touch' payoff (EP044), modern-role 'or is he?' hook (EP045), fundamentals paradox hook (EP046), 'do the math' numbers hook (EP047), satisfying-shot payoff (EP048).",
  blockers=COMMON_BLOCKERS)

WEEKS["2027-W06"] = dict(start="2027-02-08", episodes=["EP049", "EP050", "EP051", "EP052", "EP053", "EP054"],
  summary="Fútbol: el bloque bajo que bascula junto, la carrera a la espalda del defensor y el arquero adelantado detrás de una línea alta. SPORT IQ: llenar los carriles en el contraataque de básquet, la contención contra el bootleg y el patrón saque +1 en tenis.",
  backups=[{"channel_id": "football", "title_en": "Third-Man Run, Part 2: The Lay-off", "title_es": "Tercer hombre, parte 2: la descarga", "note": "Idea only; needs Juan's OK because EP001 is his finished episode. No ID."},
           {"channel_id": "multisport-en", "sport": "american_football", "title_en": "Two-Minute Drill: Use the Sideline", "note": "Reserve idea for 2027-W07; needs a rulebook source before scripting. No ID."}],
  experiment="One variable per concept: block-wide shift graphic (EP049), off-the-ball 1v1 with vision cone (EP050), goalkeeper-only topic (EP051), full-court adapter (EP052), single-assignment defensive lesson (EP053), two-shot pattern (EP054).",
  blockers=COMMON_BLOCKERS)
