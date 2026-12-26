"""EP014 · football · Defending 1v1: Don't Dive In (W53). Our team (blue) defends; x points to THEIR goal."""
from epkit import *
TEAMS = [{"id": "A", "name_en": "Our team (defending)", "name_es": "Nuestro equipo (defendiendo)", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "B", "name_en": "Opponent (attacking our goal at x = 0)", "name_es": "Rival (ataca nuestro arco en x = 0)", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]

def build():
    E = Ep("EP014", "football", "2026-W53", "2026-12-30", teams=TEAMS,
      title=("Defending 1v1: Don't Dive In", "Defender el uno contra uno: no te lances"),
      brand=("PITCH IQ · 1v1 DEFENDING", "PITCH IQ · DEFENDER 1v1"),
      hook=("Want to lose a one-on-one? Dive in.", "¿Quieres perder el uno contra uno? Lánzate."),
      cta=("Do you dive in or wait?", "¿Te lanzas o esperas?"),
      objective=("Close the attacker quickly, slow down, defend side-on and show him away from goal", "Cerrar rápido al atacante, frenar, defender de perfil y llevarlo lejos del arco"),
      problem="The defender sprints in and lunges; one touch past him and the attacker is through on goal.",
      solution="Close fast, then slow down at about two metres, get side-on and show the attacker toward the touchline while cover arrives.",
      takeaway="Close fast, then slow down; side-on, show him away from goal.",
      fmt="error / rewind / solution", category="defending", difficulty="beginner", score=4.4,
      hypothesis="Beginner defending topic: does a 'don't do this' hook increase comments?",
      risk_notes="'Show outside' is a common default, not a universal rule (some teams show inside toward cover). Say 'away from goal'. No tackle injury or foul shown.",
      key=["A2", "B7", "A5"],
      research=[
        "Defensa 1v1: acercarse rápido, frenar al llegar, ponerse de perfil (side-on), con los ojos en el balón y sin lanzarse (fuentes 1 y 2).",
        "La progresión de Dick Bate citada por Lexington United (fuente 2) pide reducir velocidad y ponerse de perfil al acercarse; Sport Session Planner (fuente 1) usa el 'jockey' con postura de perfil.",
        "Llevar al atacante hacia la banda (lejos del arco) gana tiempo para que llegue la cobertura. Algunos equipos orientan hacia adentro, hacia la ayuda: el video dice 'lejos del arco' y lo presenta como una opción común.",
        "No se muestran entradas peligrosas, faltas ni lesiones.",
        "Revisión Codex 2026-12-24 (verificada 2026-12-25): FIFA (fuentes nuevas) pide perfil lateral y temporizar para orientar al atacante lejos del arco; en su ejercicio se le lleva hacia fuera. Coincide con la escena. La tarjeta final dice 'lejos del arco' porque el lado depende de la zona que se protege. Se añade la vista del defensor en S5, la variable de Codex.",
      ],
      sources=[("Sport Session Planner — 1v1 Defending: applying pressure", "https://www.sportsessionplanner.com/s/Lu2ab/1v1-Defending---Applying-Pressure.html?interface=en", "Jockeying with a side-on stance."),
               ("Lexington United — Teaching 1 vs. 1 defending (Dick Bate progression)", "https://lexingtonunited.org/teaching-1-vs-1-defending/", "Slow down and get side-on as you approach the attacker."),
               ("FIFA Training Centre — Defending in 1v1: orientating attackers away from goal", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/deny-and-protect/defending-in-1v1-orientating-attackers-away-from-goal.php", "Side-on body shape and timing to force the attacker wide, away from goal (Codex review, read 2026-12-25)."),
               ("FIFA Training Centre — Zonal defending 1", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/zonal-defending/zonal-defending-1.php", "Approach, slow down and delay depending on the zone being protected (Codex review).")],
      assumptions=["Nuestro equipo (azul) defiende el arco en x = 0; el rival (naranja) ataca hacia -x.", "Se muestran 6 jugadores del sector."],
      glossary=[("jockey", "temporizar / acompañar de perfil"), ("side-on", "de perfil"), ("dive in", "lanzarse / tirarse"), ("cover", "cobertura")],
      vo_notes_en=["S3 'dives in' with a quick, sharp read; S5 calmer, patient."], vo_notes_es=["S3 rápido; S5 paciente. 'Temporizar' no se usa en la voz para no complicar."],
      handoff=["**Colores:** nuestro equipo (azul) DEFIENDE; arco propio en x = 0. El atacante B7 corre hacia -x.",
               "S3: A2 se lanza (pierna estirada) y queda desequilibrado; B7 lo supera hacia adentro. Sin contacto, sin falta.",
               "S5: A2 cierra rápido, frena a ~2 m, perfil con el pie derecho adelantado, cuerpo bloqueando el camino hacia adentro. B7 termina cerca de la banda.",
               "Congelar antes de cualquier robo o regate final."],
      qa=["S3: B7 goes past A2 on the inside (toward goal)", "S5: A2 stays goal-side and inside of B7; B7 pushed toward the touchline", "No foul or injury shown", "Defender POV inset in S5 (0.4-2.8 s of the scene); rule card says away from goal (the side depends on the zone protected)"],
      pub={"en": dict(titles=["Defending 1v1: don't dive in", "The fastest way to lose a 1v1"],
                      desc="Sprint in and lunge, and one touch takes the attacker past you and toward goal. Instead: close fast, slow down, get side-on and show him toward the touchline. Every second you delay him, your team gets back.",
                      cover="DON'T DIVE IN / *be patient*", tags=["#football", "#soccer", "#defending", "#footballtactics", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Defender el 1v1: no te lances", "La forma más rápida de perder un uno contra uno"],
                      desc="Si llegas corriendo y te lanzas, un toque basta para que el atacante te supere rumbo al arco. Mejor: cierra rápido, frena, ponte de perfil y llévalo hacia la banda. Cada segundo que lo frenas, tu equipo vuelve.",
                      cover="NO TE LANCES / *ten paciencia*", tags=["#fútbol", "#tácticadefútbol", "#defensa", "#unocontrauno", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="Want to lose a one-on-one? Dive in. 🛑\n\n🔴 Sprint in and lunge → one touch and he's through\n🟢 Close fast → slow down → side-on → show him the touchline → help arrives\n\nPatience wins the 1v1.",
                         tt="Don't dive in 🛑 Close fast, slow down, side-on.", yt="Defending 1v1: don't dive in ⚽",
                         pin="Defenders: what's the hardest attacker type to face 1v1? 👇"),
              "es": dict(ig="¿Quieres perder el uno contra uno? Lánzate. 🛑\n\n🔴 Llegar corriendo y lanzarse → un toque y te supera\n🟢 Cierra rápido → frena → de perfil → muéstrale la banda → llega la ayuda\n\nLa paciencia gana el uno contra uno.",
                         tt="No te lances 🛑 Cierra rápido, frena, de perfil.", yt="Defender el 1v1: no te lances ⚽",
                         pin="Defensores: ¿qué tipo de atacante les cuesta más en el uno contra uno? 👇")})
    p = E.p
    p("A2", "A", "Our right-back (THE DEFENDER)", "Nuestro lateral derecho (EL QUE DEFIENDE)", 20, 70)
    p("A5", "A", "Our centre-back (COVER)", "Nuestro central (COBERTURA)", 14, 52)
    p("A4", "A", "Our other centre-back", "Nuestro otro central", 14, 38)
    p("A1", "A", "Our goalkeeper", "Nuestro arquero", 3, 50)
    p("B7", "B", "Their winger (ON THE BALL)", "Su extremo (CON BALÓN)", 30, 75)
    p("B9", "B", "Their striker", "Su delantero", 22, 46)
    E.setup(holder="B7", ball=(29.4, 75), cam_target=(22, 66), fov=52,
            cam_desc="Behind and above OUR goal line, ~20 m behind target, 18 m high, looking toward +x (from our goal outward); frame x 0-40")
    E.scene("Hook: the 1v1", 3.5, ("1 v 1", "1 v 1"), ("Want to lose a one-on-one? Dive in.", "¿Quieres perder el uno contra uno? Lánzate."),
            [hl(0.2, "A2", 3.3)], [o(0.6, 3.5, "label_chip_question", "DIVE IN?", "¿TE LANZAS?", "A2")], move="slow push-in 5%",
            sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: winger runs at your full-back", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"),
            ("Their winger runs at your full-back. Your goal is behind him.", "Su extremo encara a tu lateral. Tu arco está detrás."),
            [hl(0.3, "B7", 3.5)], [o(0.0, 4.0, "label_chip_white", "YOUR FULL-BACK", "TU LATERAL", "A2"), o(0.6, 4.0, "label_chip_orange_ring", "ATTACKER", "ATACANTE", "B7")])
    E.scene("A · Dives in", 7.0, ("A · DIVES IN", "A · SE LANZA"),
            ("He dives in. One touch, and the attacker is past him, heading for goal.", "Se lanza. Un toque y el atacante lo deja atrás, rumbo al arco."),
            [mv(0.0, "A2", (27, 74), 0.9, "close_and_lunge", "Full sprint, then a lunge with the leg stretched."),
             act(0.9, "tackle", "A2", 0.3, "Lunging tackle attempt: misses, off balance. No contact."),
             mv(1.0, "B7", (18, 64), 1.8, "knock_past_inside", "B7 touches past A2's planted leg, inside toward goal."),
             mv(1.6, "A5", (17, 58), 1.2, "cover_late", "A5 too far to help."), freeze_at(3.0, 4.0)],
            [o(0.0, 0.9, "run_line_dashed_red", "", "", "A2 path"), o(3.0, 7.0, "red_x_icon_and_ring", "BEATEN", "SUPERADO", "A2")],
            transition="rewind_effect", sfx=[(0.9, "boot scrape"), (3.0, "freeze click + short negative tone")],
            risk="No contact or foul; A2 simply misses and is off balance.")
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Close, slow, side-on", 8.0, ("B · PATIENCE", "B · PACIENCIA"),
            ("Now: close fast, then slow down. Side-on, and show him the touchline. Help is coming.", "Ahora: cierra rápido y frena. De perfil, y muéstrale la banda. La ayuda ya llega."),
            [mv(0.0, "A2", (25.5, 72), 0.7, "close_fast", "Fast approach..."), mv(0.7, "A2", (23, 82), 1.4, "jockey_side_on", "...slows at ~2 m, side-on, right foot forward, blocking the inside."),
             mv(1.0, "B7", (24, 86), 1.6, "carry_forced_wide", "B7 is pushed toward the touchline."),
             mv(0.8, "A5", (17, 62), 1.4, "cover_arrives", "A5 arrives as cover."), freeze_at(2.8, 5.2, "Freeze: B7 wide, A2 goal-side and inside, cover in place. No tackle shown.")],
            [o(0.7, 8.0, "body_shape_arrow_green", "SIDE-ON", "DE PERFIL", "A2"), o(1.0, 8.0, "direction_arrow_green", "", "", "B7 -> touchline"),
             o(2.8, 8.0, "label_chip_green_check", "AWAY FROM GOAL", "LEJOS DEL ARCO", "B7"), o(0.4, 2.8, "pov_inset_top_right", "DEFENDER'S VIEW", "LO QUE VE EL DEFENSOR", "inset: A2 eye line on B7 and the ball")],
            transition="flash_to_freeze", sfx=[(2.8, "freeze click")])
    E.still("Why: time for help", 6.0, ("WHY", "POR QUÉ"),
            ("Patience wins the one-on-one. Every second you delay him, your team gets back.", "La paciencia gana el uno contra uno. Cada segundo que lo frenas, tu equipo vuelve."),
            of=5, at=2.8, events=[hl(0.2, "A5", 5.5, "Stopwatch icon; cover arrow A5.")],
            overlays=[o(0.2, 6.0, "stopwatch_icon", "TIME = HELP", "TIEMPO = AYUDA", "A2"), o(1.0, 6.0, "label_chip_green", "COVER", "COBERTURA", "A5")],
            ghosts=((3, 3.0), ["A2", "B7"]), transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Close fast, slow down, side-on. Do you dive in or wait?", "Cierra rápido, frena, de perfil. ¿Te lanzas o esperas?"),
           ("DEFENDING 1v1", "DEFENDER EL 1v1"), [("Close fast, then slow down", "Cierra rápido, luego frena"), ("Side-on: show him away from goal", "De perfil: lejos del arco")],
           ("Do you dive in or wait?", "¿Te lanzas o esperas?"))
    return E
