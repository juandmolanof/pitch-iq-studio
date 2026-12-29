"""EP015 · football · Counter-Press: the Seconds After Losing It (W53). Our team (blue) attacks +x and loses the ball."""
from epkit import *
TEAMS = [{"id": "A", "name_en": "Our team (just lost the ball)", "name_es": "Nuestro equipo (acaba de perder el balón)", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "B", "name_en": "Opponent (just won the ball)", "name_es": "Rival (acaba de recuperar)", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]

def build():
    E = Ep("EP015", "football", "2026-W53", "2027-01-01", teams=TEAMS,
      title=("Counter-Press: The Seconds After Losing It", "Presión tras pérdida"),
      brand=("PITCH IQ · COUNTER-PRESS", "PITCH IQ · PRESIÓN TRAS PÉRDIDA"),
      hook=("You lose the ball. The next seconds decide everything.", "Pierdes el balón. Los segundos siguientes lo deciden todo."),
      cta=("Does your team counter-press or drop?", "¿Tu equipo presiona tras pérdida o repliega?"),
      objective=("React to losing the ball by pressing immediately and closing the forward pass", "Reaccionar a la pérdida presionando de inmediato y cerrando el pase hacia adelante"),
      problem="After losing the ball, the nearest players turn and jog back; the opponent has time to turn and play forward into a counter-attack.",
      solution="The nearest players press at once, surround the ball and close the forward passing lane while the opponent is still disorganised.",
      takeaway="Lose it? Press at once and close the forward pass.",
      fmt="error / rewind / solution", category="transition", difficulty="intermediate", score=4.3,
      hypothesis="Transition topic: does showing a ball regain (instead of only a freeze) change completion?",
      risk_notes="Counter-pressing is a team choice with risks (can be bypassed). Present it as one option; CTA asks press or drop. Holiday publish date (1 Jan).",
      key=["A10", "A8", "A9", "B6", "B9"],
      research=[
        "Gegenpressing o presión tras pérdida: presionar inmediatamente después de perder el balón en lugar de replegarse, para recuperarlo en pocos segundos mientras el rival sigue desordenado por la transición (fuentes 1 y 2).",
        "The Bench View (fuente 1) lo sitúa en los primeros segundos tras la pérdida; Renderfoot (fuente 2) describe a los jugadores más cercanos presionando al nuevo poseedor mientras decide.",
        "Riesgo: si la presión llega tarde o descoordinada, un pase la supera. Por eso el CTA pregunta si el equipo presiona o repliega; no se presenta como regla universal.",
        "El video muestra una recuperación simulada (A8 corta el pase). No es un resultado garantizado.",
        "Revisión Codex 2026-12-24 (verificada 2026-12-25): FIFA (fuentes nuevas) describe la presión inmediata mientras el rival está desordenado. Codex pide no garantizar el robo: el chip de S5 dice 'pase cortado' y S6 aclara que, aunque no se recupere, se corta el pase adelante. Pausa en la pérdida en S4 ('¿presionar o replegar?'), la variable de Codex.",
      ],
      sources=[("The Bench View Soccer — Gegenpressing explained", "https://thebenchviewsoccer.com/guides/gegenpressing", "Pressing immediately after losing the ball, within a few seconds, while the opponent is disorganised."),
               ("Renderfoot — Gegenpressing explained", "https://www.renderfoot.com/blog/gegenpressing-explained", "Nearest players press the new ball-carrier within seconds."),
               ("FIFA Training Centre — Counter-pressing session (Noureddine Boubou)", "https://www.fifatrainingcentre.com/en/practice/elite-sessions/transition-to-defending/counter-pressing.php", "Quick pressure on the ball carrier while the opponent is disorganised; overloads and compactness (Codex review, read 2026-12-25)."),
               ("FIFA Training Centre — Reaccionar tras la pérdida de balón", "https://www.fifatrainingcentre.com/es/the-game/team-performance/transition-to-defending/reaccionar-tras-la-perdida-de-balon.php", "Spanish reference for the reaction after losing the ball (Codex review).")],
      assumptions=["Nuestro equipo (azul) ataca hacia +x y acaba de perder el balón. Se muestran 10 jugadores."],
      glossary=[("counter-press", "presión tras pérdida / contrapresión"), ("transition", "transición"), ("forward pass", "pase hacia adelante / pase vertical"), ("drop", "replegar")],
      vo_notes_en=["S3 deflated; S5 urgent but controlled."], vo_notes_es=["S3 desanimado; S5 urgente pero claro."],
      handoff=["El balón ya está perdido al inicio (B6 lo tiene). Nuestro equipo azul ataca hacia +x.",
               "S3: A10, A8 y A9 se giran y trotan hacia su campo; B6 gira y juega vertical a B9.",
               "S5: A10, A8 y A9 presionan de inmediato; A8 corta el pase de B6 a B8. Mostrar la recuperación y congelar ahí.",
               "Fecha propuesta 1 de enero: Juan decide si se mueve."],
      qa=["S3 and S5 start from the identical lost-ball state", "S5: A8 is on the B6->B8 lane when the pass is made", "Recovery shown as one simulated example (chip says PASS CUT OUT, not a guaranteed regain), then freeze", "S4 shows the pause card PRESS OR DROP? on the lost-ball frame"],
      pub={"en": dict(titles=["Counter-press: the seconds after losing it", "Lost the ball? Don't jog back (yet)"],
                      desc="You lose the ball. If the nearest players jog back, the opponent turns and plays forward. If they press at once, surround the ball and close the forward pass, the opponent is caught still disorganised.",
                      cover="LOST IT? / *press now*", tags=["#football", "#soccer", "#footballtactics", "#gegenpressing", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Presión tras pérdida: los segundos que lo deciden todo", "¿Perdiste el balón? No trotes hacia atrás (todavía)"],
                      desc="Pierdes el balón. Si los más cercanos trotan hacia atrás, el rival gira y juega vertical. Si presionan de inmediato, rodean el balón y cierran el pase adelante, al rival lo agarran todavía desordenado.",
                      cover="¿LA PERDISTE? / *presiona ya*", tags=["#fútbol", "#tácticadefútbol", "#presión", "#gegenpressing", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="You lose the ball. The next seconds decide everything. ⏱️\n\n🔴 Jog back → they turn and play forward → counter-attack\n🟢 Press at once → surround the ball → close the forward pass\n\nRight after losing it, they aren't organised yet.",
                         tt="Lost it? Press now ⏱️ The counter-press.", yt="Counter-press: the seconds after losing it ⚽",
                         pin="Does your team counter-press or drop after losing the ball? 👇"),
              "es": dict(ig="Pierdes el balón. Los segundos siguientes lo deciden todo. ⏱️\n\n🔴 Trotar hacia atrás → giran y juegan vertical → contragolpe\n🟢 Presionar ya → rodear el balón → cerrar el pase adelante\n\nJusto después de perderlo, el rival todavía no está ordenado.",
                         tt="¿La perdiste? Presiona ya ⏱️ Presión tras pérdida.", yt="Presión tras pérdida: los segundos que lo deciden ⚽",
                         pin="¿Tu equipo presiona tras pérdida o repliega? 👇")})
    p = E.p
    p("A10", "A", "Our attacking midfielder (lost the ball)", "Nuestro mediapunta (perdió el balón)", 71, 50)
    p("A8", "A", "Our central midfielder", "Nuestro interior", 64, 60); p("A9", "A", "Our striker", "Nuestro delantero", 76, 45)
    p("A6", "A", "Our holding midfielder", "Nuestro volante de contención", 58, 46); p("A11", "A", "Our left winger", "Nuestro extremo izquierdo", 72, 28)
    p("B6", "B", "Their midfielder (JUST WON IT)", "Su volante (ACABA DE RECUPERAR)", 68, 47)
    p("B9", "B", "Their striker (wants it forward)", "Su delantero (lo pide adelante)", 50, 52); p("B8", "B", "Their midfielder", "Su volante", 66, 62)
    p("B4", "B", "Their centre-back", "Su central", 80, 40); p("B7", "B", "Their winger", "Su extremo", 54, 82)
    E.setup(holder="B6", ball=(68, 47), cam_target=(64, 52), fov=56, cam_desc="High behind our team, ~26 m behind target, 24 m high, looking toward +x; frame x 44-84")
    E.scene("Hook: just lost it", 3.5, ("BALL LOST", "BALÓN PERDIDO"), ("You lose the ball. The next seconds decide everything.", "Pierdes el balón. Los segundos siguientes lo deciden todo."),
            [hl(0.2, "B6", 3.3)], [o(0.6, 3.5, "stopwatch_icon", "", "", "B6")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: they just won it", 3.5, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("They just won it in midfield. Their striker wants it forward.", "Acaban de recuperar en el medio. Su delantero lo pide adelante."),
            [hl(0.3, "B9", 3.0)], [o(0.0, 3.5, "label_chip_orange_ring", "JUST WON IT", "RECUPERÓ", "B6"), o(0.6, 3.5, "label_chip_orange", "WANTS IT", "LO PIDE", "B9")])
    E.scene("A · Jog back", 7.0, ("A · JOG BACK", "A · REPLIEGUE LENTO"),
            ("They turn and jog back. He has time to turn, and the counter-attack is on.", "Se giran y trotan hacia atrás. Él tiene tiempo para girar, y llega el contragolpe."),
            [mv(0.2, "A10", (64, 50), 1.6, "jog_back"), mv(0.2, "A8", (57, 58), 1.6, "jog_back"), mv(0.2, "A9", (70, 47), 1.6, "jog_back"),
             mv(0.3, "B6", (66, 48), 0.8, "turn_with_ball", "B6 turns to face forward."), ball(1.3, "B6", "pass_ground", "B9", 1.0, notes="Forward pass to B9."),
             mv(1.3, "B9", (46, 54), 1.2, "receive_on_the_move"), freeze_at(2.6, 4.4)],
            [o(0.2, 7.0, "run_line_dashed_red", "", "", "A10, A8, A9 back"), o(1.3, 2.3, "pass_line_solid_white", "", "", "B6->B9"),
             o(2.6, 7.0, "red_x_icon_and_ring", "COUNTER-ATTACK", "CONTRAGOLPE", "B9")],
            transition="rewind_effect", sfx=[(1.3, "pass kick"), (2.6, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact lost-ball state. Pause at the loss: the card asks before the answer.")
    E.specs[-1]["overlays"].append(o(0.5, 2.0, "prediction_card_lower_third", "PRESS OR DROP?", "¿PRESIONAR O REPLEGAR?", "screen"))
    E.scene("B · Press at once", 8.0, ("B · PRESS NOW", "B · PRESIÓN YA"),
            ("Now the closest players press at once. They surround the ball and close the forward pass.", "Ahora los más cercanos presionan ya. Rodean el balón y cierran el pase adelante."),
            [mv(0.0, "A10", (69, 46), 0.6, "counter_press", "Presses B6 immediately from the front."), mv(0.0, "A8", (66, 51), 0.9, "close_forward_lane", "Blocks the inside pass."),
             mv(0.0, "A9", (70, 44), 0.7, "press_from_behind"), mv(0.2, "A6", (54, 51), 1.0, "step_to_striker", "A6 tightens on B9."),
             ball(1.2, "B6", "pass_ground", "A8", 0.4, notes="B6's escape pass toward B8 is cut out by A8."),
             act(1.6, "interception", "A8", 0.0, "Ball won back (simulated example)."), freeze_at(1.8, 6.2, "Freeze on the regain.")],
            [o(0.0, 8.0, "press_arrows_blue", "", "", "A10, A8, A9 -> B6"), o(0.6, 8.0, "ground_zone_blue_ring", "", "", "around B6"),
             o(1.8, 8.0, "label_chip_green_check", "PASS CUT OUT", "PASE CORTADO", "A8")],
            transition="flash_to_freeze", sfx=[(1.2, "pass kick"), (1.6, "interception thud"), (1.8, "freeze click")])
    E.still("Why: they're not organised yet", 6.0, ("WHY", "POR QUÉ"),
            ("They're not organised yet. Even without winning it, you stop the forward pass.", "Todavía no están ordenados. Aunque no la recuperes, cortas el pase adelante."),
            of=5, at=1.0, events=[hl(0.2, "B6", 5.5, "Orange players shown scattered; blue triangle around the ball.")],
            overlays=[o(0.2, 6.0, "label_chip_orange", "NOT ORGANISED", "DESORDENADOS", "B9"), o(1.2, 6.0, "triangle_outline_blue", "", "", "A10,A8,A9")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Lose it, press at once. Does your team counter-press or drop?", "¿La pierdes? Presiona ya. ¿Tu equipo presiona o repliega?"),
           ("COUNTER-PRESS", "PRESIÓN TRAS PÉRDIDA"), [("Lose it? Press at once", "¿La pierdes? Presiona ya"), ("Close the forward pass", "Cierra el pase adelante")],
           ("Does your team counter-press or drop?", "¿Tu equipo presiona tras pérdida o repliega?"))
    return E
