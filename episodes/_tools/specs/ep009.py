"""EP009 · football · Pressing Trigger: the Back Pass (W52). Our team (blue) presses; x points to THEIR goal."""
from epkit import *
TEAMS = [{"id": "A", "name_en": "Our team (pressing, out of possession)", "name_es": "Nuestro equipo (presionando, sin balón)", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "B", "name_en": "Opponent (in possession, building up)", "name_es": "Rival (con balón, saliendo desde atrás)", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]

def build():
    E = Ep("EP009", "football", "2026-W52", "2026-12-25", teams=TEAMS,
      title=("Pressing Triggers: the Back Pass", "Señales de presión: el pase atrás"),
      brand=("PITCH IQ · PRESSING TRIGGER", "PITCH IQ · SEÑAL DE PRESIÓN"),
      hook=("He runs the most. Why does he win nothing?", "Es el que más corre. ¿Por qué no recupera nada?"),
      cta=("What's your team's pressing trigger?", "¿Cuál es la señal de presión de tu equipo?"),
      objective=("Press on a trigger (the back pass) instead of chasing, and curve the run to block the keeper's easy pass out", "Presionar con una señal (el pase atrás) en vez de perseguir, y curvar la carrera para cortar el pase de vuelta"),
      problem="The striker sprints at a centre-back who has time and a free teammate; one square pass beats him and the press is broken.",
      solution="Wait in a covering position; when the ball is played back to the goalkeeper, sprint while the ball travels and curve the run to cut off the return pass.",
      takeaway="Wait for the trigger; sprint while the ball travels.",
      fmt="error / rewind / solution", category="pressing / out of possession", difficulty="intermediate", score=4.35,
      hypothesis="Defensive topic test: does an out-of-possession episode get comparable saves to the attacking ones?",
      risk_notes="Do not claim the press always wins the ball: freeze before the goalkeeper's decision. Publishing on 25 Dec: Juan may prefer to move it.",
      key=["A9", "B4", "B5", "B1", "A7"],
      research=[
        "Una señal de presión (pressing trigger) es un momento que hace más probable que el rival pierda el balón: mal control, pase hacia atrás, pase hacia la banda o jugador que recibe de espaldas (fuentes 1, 2 y 3).",
        "The Coaching Manual (fuente 1) insiste en enseñar la señal en lugar de solo gritar 'presión'. Sportplan (fuente 2) explica que el segundo extra que necesita el rival es la ventana para presionar.",
        "El pase atrás al arquero es una señal clara para un video: el tiempo que viaja el balón es tiempo para correr, y la carrera curva (cover shadow) bloquea el pase del arquero al otro central (B5).",
        "Versión A: presionar sin señal a un central con tiempo y compañero libre permite que lo supere con un pase lateral. Se congela antes de cualquier desenlace en ambas versiones.",
        "Revisión Codex 2026-12-17 (verificada 2026-12-18): la FA (fuente 4) cita el pase atrás como señal y describe al delantero como quien inicia una cadena de presión coordinada. Por eso A11 también salta hacia B4 en S5: si A9 tapa la salida a B5, el arquero no tiene el pase fácil a ninguno de los dos centrales. La pausa de predicción (S4) es la variable que Codex quiere medir.",
      ],
      sources=[("The Coaching Manual — How to coach pressing without just shouting 'press'", "https://www.thecoachingmanual.com/blog/how-to-coach-pressing-without-just-shouting-press", "Definition of a pressing trigger (poor touch, pass toward the touchline, etc.)."),
               ("Sportplan — Pressing triggers: winning the ball back higher up", "https://www.sportplan.net/drills/Football/trends/pressing-triggers-winning-ball-back-2025-01.jsp", "A poor touch or back pass buys the presser a second."),
               ("Sport Session Planner — Pressing triggers & possession", "https://www.sportsessionplanner.com/s/iZDOh/Pressing-Triggers-&-Possession..html?interface=en", "Academy session listing triggers: poor touch, sideline, back pass."),
               ("The FA — Out of possession core skills: pressing and challenging (James Cook, 16 Jan 2026)", "https://community.thefa.com/coaching/b/insights-analysis-blogs/posts/out-of-possession-core-skills-pressing-and-challenging", "Centre forwards often start pressing chains; triggers include a backwards pass or a bad touch; angle and timing of the run (Codex review, read 2026-12-18)."),
               ("UEFA — Champions League performance insights (6 Nov 2026)", "https://www.uefa.com/uefachampionsleague/news/02ab-220189bca3ab-3e4f8ea9d65d-1000--champions-league-performance-insights-bayern-s-dual-defendin/", "Topical context on high pressing (Codex review; context only, no claim used in the video).")],
      assumptions=["Nuestro equipo (azul) presiona; el eje x apunta al arco rival (100). Se muestran 11 jugadores del sector.", "La carrera curva es una simplificación del 'cover shadow'; no se muestra el resultado de la presión."],
      glossary=[("pressing trigger", "señal de presión / disparador de presión"), ("cover shadow", "sombra de cobertura"), ("back pass", "pase atrás"), ("curved run", "carrera curva / en arco")],
      pron=[("trigger", "TRI-ger")],
      vo_notes_en=["S3 slightly frustrated; S5 calm and sharp on 'trigger'."], vo_notes_es=["S3 algo frustrado; S5 tranquilo y firme en 'señal'."],
      handoff=["**Colores:** aquí NUESTRO equipo (azul, A) es el que presiona y el rival (naranja, B) tiene el balón. El eje x apunta al arco rival (B1 en x 96).",
               "S5: la carrera de A9 es CURVA (por fuera de la línea B1→B4), no recta al arquero. Dibujar la sombra de cobertura (triángulo gris detrás de A9).",
               "Congelar antes de que el arquero decida. No mostrar robo ni gol."],
      qa=["S3: A9 presses B4 with no trigger and B4 passes square to B5", "S5: A9 starts his sprint exactly when B4 plays back to B1 (master 17.5 s)", "A9's run curves to block the B1->B5 lane; A11 steps toward B4 (pressing chain)", "S4 shows the prediction card WHEN WOULD YOU PRESS? on the reset frame", "No recovery or goal shown"],
      pub={"en": dict(titles=["Pressing triggers: why he runs the most and wins nothing", "Don't press on hope: press on the back pass"],
                      desc="Your striker sprints at the centre-back, one square pass beats him and the press is broken. Wait for the trigger instead: the pass back to the keeper. Sprint while the ball travels and curve your run to block the keeper's easy pass out.",
                      cover="RUN LESS, / *press better*", tags=["#football", "#soccer", "#footballtactics", "#pressing", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Señales de presión: por qué corre más y no recupera nada", "No presiones por ilusión: presiona con el pase atrás"],
                      desc="Tu delantero corre al central, un pase lateral lo supera y la presión se rompe. Mejor espera la señal: el pase atrás al arquero. Corre mientras viaja el balón y curva tu carrera para taparle la salida fácil al arquero.",
                      cover="CORRE MENOS, / *presiona mejor*", tags=["#fútbol", "#tácticadefútbol", "#presión", "#pressing", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="He runs the most. Why does he win nothing? 🏃\n\n🔴 Pressing with no trigger → one square pass and the press is broken\n🟢 Wait for the back pass to the keeper → sprint while the ball travels → curve your run to block the keeper's easy pass out\n\nThe ball's travel time is your sprint time.",
                         tt="Run less, press better ⏱️ The back pass is your trigger.", yt="Pressing triggers: run less, press better ⚽",
                         pin="What's the trigger your coach uses to press? 👇"),
              "es": dict(ig="Es el que más corre. ¿Por qué no recupera nada? 🏃\n\n🔴 Presionar sin señal → un pase lateral y la presión se rompe\n🟢 Espera el pase atrás al arquero → corre mientras viaja el balón → curva la carrera para taparle la salida fácil\n\nEl tiempo que viaja el balón es tu tiempo para correr.",
                         tt="Corre menos, presiona mejor ⏱️ El pase atrás es tu señal.", yt="Señales de presión: corre menos, presiona mejor ⚽",
                         pin="¿Cuál es la señal que usa tu entrenador para presionar? 👇")})
    p = E.p
    p("A9", "A", "Our striker (THE PRESSER)", "Nuestro delantero (EL QUE PRESIONA)", 76, 48)
    p("A10", "A", "Our attacking midfielder", "Nuestro mediapunta", 70, 54)
    p("A7", "A", "Our right winger", "Nuestro extremo derecho", 72, 80)
    p("A11", "A", "Our left winger", "Nuestro extremo izquierdo", 72, 20)
    p("B1", "B", "Their goalkeeper", "Su arquero", 96, 50)
    p("B4", "B", "Their centre-back (ON THE BALL)", "Su central (CON BALÓN)", 86, 38)
    p("B5", "B", "Their other centre-back", "Su otro central", 86, 62)
    p("B6", "B", "Their holding midfielder", "Su volante de contención", 74, 50)
    p("B2", "B", "Their full-back", "Su lateral", 78, 12)
    p("B3", "B", "Their full-back", "Su lateral", 78, 88)
    E.setup(holder="B4", ball=(85.4, 38), cam_target=(82, 50), fov=56,
            cam_desc="Behind and above OUR striker, ~24 m behind target, 22 m high, looking toward +x (their goal); frame x 66-100")
    E.scene("Hook: the hardest worker", 3.5, ("WHY NOTHING?", "¿POR QUÉ NADA?"),
            ("He runs the most. Why does he win nothing?", "Es el que más corre. ¿Por qué no recupera nada?"),
            [hl(0.2, "A9", 3.3, "Sweat/energy icon over A9 (stylised).")], [o(0.6, 3.5, "label_chip_question", "ALL THAT RUNNING?", "¿TANTO CORRER?", "A9")],
            move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: they build from the back", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"),
            ("They're building from the back. Your striker has to press.", "Salen jugando desde atrás. Tu delantero tiene que presionar."),
            [hl(0.3, "B4", 3.5, "Orange ring under B4 (ball).")],
            [o(0.0, 4.0, "label_chip_white", "YOUR STRIKER", "TU DELANTERO", "A9"), o(0.6, 4.0, "label_chip_orange_ring", "BALL", "BALÓN", "B4")])
    E.scene("A · Presses with no trigger", 7.0, ("A · NO TRIGGER", "A · SIN SEÑAL"),
            ("He presses with no trigger. The centre-back just passes around him. The press is broken.",
             "Presiona sin señal. El central lo supera con un pase. La presión ya se rompió."),
            [mv(0.3, "A9", (83.5, 40.5), 1.1, "sprint_press", "Straight sprint at B4, who has time and a free teammate."),
             ball(0.9, "B4", "pass_ground", "B5", 0.9, notes="Calm square pass to B5."),
             mv(1.9, "B5", (80, 64), 1.0, "carry", "B5 steps in with the ball, unpressed."), freeze_at(3.0, 4.0)],
            [o(0.3, 7.0, "run_line_dashed_red", "", "", "A9 path"), o(0.9, 1.8, "pass_line_solid_white", "", "", "B4->B5"),
             o(3.0, 7.0, "red_x_icon_and_ring", "BEATEN BY ONE PASS", "SUPERADO CON UN PASE", "A9")],
            transition="rewind_effect", sfx=[(0.9, "pass kick"), (3.0, "freeze click + short negative tone")],
            risk="A9's sprint is straight (no curve) so the square lane stays open.")
    E.rewind(risk="Must end in the exact S2 state. Prediction pause: the card asks the viewer before the answer.")
    E.specs[-1]["overlays"].append(o(0.5, 2.0, "prediction_card_lower_third", "WHEN WOULD YOU PRESS?", "¿CUÁNDO PRESIONARÍAS?", "screen"))
    E.scene("B · Waits for the back pass", 8.5, ("B · TRIGGER", "B · LA SEÑAL"),
            ("Now he waits. Back pass to the keeper: that's the trigger. He sprints while the ball travels and curves his run.",
             "Ahora espera. Pase atrás al arquero: esa es la señal. Sale mientras viaja el balón y curva su carrera."),
            [mv(0.2, "A9", (78, 50), 0.6, "hold_cover_position", "A9 holds between B4 and B5, ready."),
             ball(1.0, "B4", "pass_ground", "B1", 1.2, notes="Back pass to the goalkeeper: THE TRIGGER."),
             mv(1.0, "A9", (91, 56), 1.6, "curved_press", "Sprint starts with the pass; curved path (via 86,55) that shadows B5."),
             mv(1.1, "A7", (80, 66), 1.6, "jump_to_fullback_lane", "A7 pushes up toward B5 and B3."),
             mv(1.1, "A10", (75, 51), 1.0, "mark_pivot", "A10 steps onto B6."),
             mv(1.1, "A11", (80, 30), 1.6, "jump_to_cb_lane", "A11 steps up toward B4 so the keeper's pass back to B4 is covered too (pressing chain)."),
             freeze_at(2.8, 5.7, "Freeze as the keeper takes his first touch with A9 arriving. No outcome.")],
            [o(1.0, 2.2, "pass_line_solid_white", "", "", "B4->B1"), o(1.0, 1.9, "trigger_flash_chip", "TRIGGER!", "¡SEÑAL!", "B1"),
             o(1.0, 8.5, "run_line_dashed_green", "", "", "A9 curved path"), o(2.0, 8.5, "cover_shadow_grey", "", "", "behind A9 toward B5"),
             o(2.8, 8.5, "label_chip_green_check", "PRESS ON", "PRESIÓN", "A9")],
            transition="flash_to_freeze", sfx=[(1.0, "pass kick + short alert tick"), (2.8, "freeze click")],
            risk="A9 must start exactly with the pass, not before. Curve visible.")
    E.still("Why: travel time = sprint time", 6.0, ("WHY", "POR QUÉ"),
            ("The ball's travel time is your sprint time. The curve blocks the easy pass out.", "El tiempo que viaja el balón es tu tiempo para correr. La curva le tapa la salida fácil."),
            of=5, at=2.2, events=[hl(0.2, "A9", 5.5, "Stopwatch icon between B4 and B1; grey shadow covers the B1->B5 lane.")],
            overlays=[o(0.2, 6.0, "stopwatch_icon", "BALL TRAVELS = YOU RUN", "VIAJA EL BALÓN = CORRES", "B4->B1"), o(1.2, 6.0, "cover_shadow_grey", "", "", "A9->B5 lane"),
                      o(2.4, 6.0, "label_chip_orange", "LANE BLOCKED", "LÍNEA TAPADA", "B5")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.5, ("Don't press on hope. Press on a trigger. What's your team's trigger?", "No presiones por ilusión. Presiona con una señal. ¿Cuál es la de tu equipo?"),
           ("PRESSING TRIGGER", "SEÑAL DE PRESIÓN"), [("Wait for the trigger", "Espera la señal"), ("Sprint while the ball travels", "Corre mientras viaja el balón")],
           ("What's your team's pressing trigger?", "¿Cuál es la señal de presión de tu equipo?"))
    return E
