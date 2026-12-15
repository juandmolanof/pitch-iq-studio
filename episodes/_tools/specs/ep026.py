"""EP026 · football · Open Ball? Drop. (2027-W02). Lesson for the defending team (orange)."""
from epkit import *

def build():
    E = Ep("EP026", "football", "2027-W02", "2027-01-13",
      title=("Open Ball? Drop.", "¿Balón descubierto? Retrocede."),
      brand=("PITCH IQ · BACK LINE", "PITCH IQ · LÍNEA DEFENSIVA"),
      hook=("Your back line steps up. One pass, and they're all beaten. Why?", "Tu defensa sube. Un pase y quedan todos superados. ¿Por qué?"),
      cta=("Open ball or closed ball: what's your call?", "¿Balón descubierto o tapado: qué haces?"),
      objective=("Read the ball: drop when the passer has time and space, step up when he is under pressure", "Leer el balón: retroceder cuando el pasador tiene tiempo y espacio, subir cuando está presionado"),
      problem="The back line steps up while the midfielder on the ball has his head up and no pressure; one ball over the top beats them.",
      solution="When the ball is 'open' (no pressure, head up), the line drops a few metres to protect the space behind; it steps up only when the ball is 'closed'.",
      takeaway="Open ball: drop. Closed ball: step up.",
      fmt="error / rewind / solution", category="defending / back line", difficulty="intermediate", score=4.3,
      hypothesis="Defending episode with a two-word rule: do 'open/closed ball' cues get saved more than longer rules?",
      risk_notes="'Open/closed ball' are common coaching terms, not rules of the game. The video shows one clear case; no goal shown.",
      key=["A8", "A9", "D4", "D5"],
      research=[
        "Sport Session Planner (fuente 1) trabaja la línea defensiva que sube en fases y la coordinación de la línea según la situación del balón.",
        "Modern Soccer Coach, 'Dropping versus stepping' (fuente 2): cuándo la línea retrocede y cuándo sube, según la presión sobre el balón.",
        "Términos de entrenamiento: balón descubierto (el poseedor tiene tiempo, cabeza arriba) y balón tapado (está presionado). Son convenciones de entrenadores, no reglamento.",
      ],
      sources=[("Sport Session Planner — 3 phase push up defensive line", "https://www.sportsessionplanner.com/s/EQF8h/3-phase-push-up-defensive-line.html?interface=en", "Coordinated push-up and positioning of the back line."),
               ("Modern Soccer Coach — Dropping versus stepping: how to coach defensive positioning (video)", "https://www.youtube.com/watch?v=rUi4MeIvauk", "When the line drops and when it steps.")],
      assumptions=["El 'tú' del video es la línea defensiva naranja."],
      glossary=[("open ball", "balón descubierto"), ("closed ball", "balón tapado"), ("step up", "subir / adelantar la línea"), ("drop", "retroceder / bajar la línea"), ("over the top", "balón a la espalda")],
      vo_notes_en=["The rule in S6 is a two-beat chant: 'Open ball: drop. Closed ball: step up.'"], vo_notes_es=["S6 en dos golpes: 'Descubierto: atrás. Tapado: arriba.'"],
      handoff=["Este episodio habla a la defensa (naranja). Anillo azul sobre A8 con chip 'HEAD UP / CABEZA ARRIBA' en S2.",
               "S3: la línea sube de x 74 a x 72; A9 está en línea al salir el pase (habilitado). Congelar con A9 por delante de D4.",
               "S5: la línea baja a x 80 en cuanto A8 levanta la cabeza; D4 corta el balón a la espalda."],
      qa=["S3: A9 onside at the pass (level or behind the line)", "S5: D4 reaches the ball before A9", "No goal shown"],
      pub={"en": dict(titles=["Open ball? Drop: when your back line should step up", "One pass and the whole back line is beaten. Why?"],
                      desc="If the player on the ball has time and his head up, stepping up invites the ball over the top. Read the ball: open ball, drop a few metres; closed ball, step up.",
                      cover="OPEN BALL? / *drop*", tags=["#football", "#soccer", "#footballtactics", "#defending", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["¿Balón descubierto? Retrocede: cuándo subir la línea", "Un pase y toda la defensa superada. ¿Por qué?"],
                      desc="Si el rival con balón tiene tiempo y la cabeza arriba, subir la línea es invitar al balón a la espalda. Lee el balón: descubierto, retrocede unos metros; tapado, sube.",
                      cover="¿DESCUBIERTO? / *atrás*", tags=["#fútbol", "#tácticadefútbol", "#defensa", "#líneadefensiva", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="Your back line steps up. One pass, and they're all beaten. Why? 🧱\n\n🔴 Step up while the passer has time → ball over the top\n🟢 Open ball (no pressure, head up) → drop a few metres\n🟢 Closed ball (under pressure) → step up\n\nRead the ball, not the striker.",
                         tt="Open ball? Drop. 🧱 Closed ball? Step up.", yt="Open ball? Drop: when your back line should step up ⚽",
                         pin="Defenders: who calls the line on your team? 👇"),
              "es": dict(ig="Tu defensa sube. Un pase y quedan todos superados. ¿Por qué? 🧱\n\n🔴 Subir mientras el pasador tiene tiempo → balón a la espalda\n🟢 Balón descubierto (sin presión, cabeza arriba) → retroceder unos metros\n🟢 Balón tapado (presionado) → subir\n\nLee el balón, no al delantero.",
                         tt="¿Descubierto? Atrás. 🧱 ¿Tapado? Arriba.", yt="¿Balón descubierto? Retrocede: cuándo subir la línea ⚽",
                         pin="Defensores: ¿quién ordena la línea en tu equipo? 👇")})
    p = E.p
    p("A8", "A", "Their midfielder (ON THE BALL, head up)", "Su volante (CON BALÓN, cabeza arriba)", 55, 50); p("A9", "A", "Their striker", "Su delantero", 71, 45)
    p("A11", "A", "Their winger", "Su extremo", 70, 22); p("D4", "D", "Our centre-back", "Nuestro central", 74, 42); p("D5", "D", "Our centre-back", "Nuestro central", 74, 58)
    p("D2", "D", "Our right-back", "Nuestro lateral derecho", 74, 80); p("D3", "D", "Our left-back", "Nuestro lateral izquierdo", 74, 20); p("D6", "D", "Our midfielder (too far to press)", "Nuestro volante (lejos para presionar)", 64, 58)
    E.setup(holder="A8", ball=(55.6, 50), cam_target=(72, 50), fov=58, cam_desc="High behind the attacking team, ~28 m behind target, 26 m high, looking toward +x; the back line reads horizontally")
    E.scene("Hook: all beaten", 3.5, ("WHY?", "¿POR QUÉ?"), ("Your back line steps up. One pass, and they're all beaten.", "Tu defensa sube. Un pase y quedan todos superados."),
            [hl(0.2, "D4", 3.3)], [o(0.6, 3.5, "line_band_orange", "YOUR LINE", "TU LÍNEA", "D3-D4-D5-D2")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: open ball", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Their midfielder has time and his head up. That's an open ball.", "Su volante tiene tiempo y la cabeza arriba. Balón descubierto."),
            [hl(0.3, "A8", 3.5)], [o(0.3, 4.0, "label_chip_white", "HEAD UP", "CABEZA ARRIBA", "A8"), o(1.0, 4.0, "label_chip_orange", "NO PRESSURE", "SIN PRESIÓN", "D6")])
    E.scene("A · Step up anyway", 7.0, ("A · STEP UP", "A · SUBIR"), ("Your line steps up anyway. One ball over the top, and the striker is through.", "Tu línea sube igual. Un balón a la espalda y el delantero se va solo."),
            [mv(0.0, "D4", (72, 42), 0.8, "step_up"), mv(0.0, "D5", (72, 58), 0.8, "step_up"), mv(0.0, "D2", (72, 80), 0.8, "step_up"), mv(0.0, "D3", (72, 20), 0.8, "step_up"),
             ball(0.8, "A8", "through_pass", None, 1.2, to=(88, 44)), mv(0.8, "A9", (86, 44), 1.8, "run_in_behind", "Level at the pass: onside."),
             mv(1.0, "D4", (81, 43), 1.6, "turn_and_chase"), freeze_at(2.6, 4.4, "Freeze with A9 ahead of D4, no shot.")],
            [o(0.8, 2.0, "pass_arc_white", "", "", "A8->(88,44)"), o(2.6, 7.0, "red_x_icon_and_ring", "BALL IN BEHIND", "BALÓN A LA ESPALDA", "D4")],
            transition="rewind_effect", sfx=[(0.8, "long pass"), (2.6, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Drop", 7.5, ("B · DROP", "B · RETROCEDER"), ("Now the line drops a few metres as soon as his head comes up. The space behind is gone.", "Ahora la línea retrocede unos metros en cuanto levanta la cabeza. El espacio a la espalda desaparece."),
            [mv(0.0, "D4", (80, 42), 1.2, "drop"), mv(0.0, "D5", (80, 58), 1.2, "drop"), mv(0.0, "D2", (80, 80), 1.2, "drop"), mv(0.0, "D3", (80, 20), 1.2, "drop"),
             mv(0.2, "A9", (76, 45), 1.0, "hold_on_line"), ball(1.4, "A8", "through_pass", "D4", 1.2, notes="Ball over the top, cut out by D4."),
             mv(1.6, "D4", (84, 44), 1.0, "collect"), mv(1.4, "A9", (81, 46), 1.2, "chase"), freeze_at(2.7, 4.8, "Freeze as D4 collects first.")],
            [o(0.0, 7.5, "ground_zone_red_shrinking", "SPACE BEHIND", "ESPACIO A LA ESPALDA", "x 80-95"), o(2.7, 7.5, "label_chip_green_check", "FIRST TO IT", "LLEGA PRIMERO", "D4")],
            transition="flash_to_freeze", sfx=[(1.4, "long pass"), (2.7, "freeze click")])
    E.still("Why: read the ball", 6.0, ("THE RULE", "LA REGLA"), ("Open ball: drop. Closed ball: step up. Read the ball, not the striker.", "Balón descubierto: atrás. Balón tapado: arriba. Lee el balón, no al delantero."),
            of=5, at=1.2, events=[hl(0.2, "A8", 5.5)],
            overlays=[o(0.2, 6.0, "two_rule_panel", "OPEN → DROP · CLOSED → STEP UP", "DESCUBIERTO → ATRÁS · TAPADO → ARRIBA", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Open ball, drop. Closed ball, step up. What's your call?", "Descubierto, atrás. Tapado, arriba. ¿Qué haces tú?"),
           ("READ THE BALL", "LEE EL BALÓN"), [("Open ball: drop", "Descubierto: atrás"), ("Closed ball: step up", "Tapado: arriba")],
           ("Open ball or closed ball: what's your call?", "¿Balón descubierto o tapado: qué haces?"))
    return E
