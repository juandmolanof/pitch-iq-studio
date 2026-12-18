"""EP020 · football · Goal Kicks: Use the Box (2027-W01). Our team (blue) builds from its own goal at x = 0."""
from epkit import *
TEAMS = [{"id": "A", "name_en": "Our team (goal kick)", "name_es": "Nuestro equipo (saque de meta)", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "B", "name_en": "Opponent (pressing)", "name_es": "Rival (presionando)", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]

def build():
    E = Ep("EP020", "football", "2027-W01", "2027-01-06", teams=TEAMS,
      title=("Goal Kicks: Use the Box", "Saque de meta: usa el área"),
      brand=("PITCH IQ · GOAL KICK", "PITCH IQ · SAQUE DE META"),
      hook=("Goal kicks give you free time. Do you use it?", "El saque de meta te regala tiempo. ¿Lo usas?"),
      cta=("Short or long: what does your team do?", "¿Corto o largo: qué hace tu equipo?"),
      objective=("Use Law 16: centre-backs split inside the penalty area, opponents must wait outside until the ball is kicked", "Usar la Regla 16: los centrales se abren dentro del área y los rivales deben esperar afuera hasta que se patea"),
      problem="The goalkeeper kicks long by default; the ball becomes a 50/50 contest in midfield.",
      solution="Centre-backs split wide inside the box; opponents must start outside the box until the kick, so the short pass gives the centre-back time to play out.",
      takeaway="Split wide inside the box; they must wait outside, so use the time.",
      fmt="error / rewind / solution", category="build-up / rules", difficulty="beginner", score=4.35,
      hypothesis="Rule-based hook: does 'the rules give you free time' outperform purely tactical hooks?",
      risk_notes="Law 16 is quoted exactly (ball in play when kicked and clearly moves; opponents outside the area until then). Long kicks are not 'wrong': the CTA asks the team's choice.",
      key=["A1", "A4", "A5", "A2", "B9", "B10"],
      research=[
        "Regla 16 de la IFAB (fuente 1): el balón está en juego cuando se patea y se mueve claramente; los adversarios deben estar fuera del área penal hasta que el balón esté en juego.",
        "La FA (fuente 2) reproduce el mismo texto. La guía de la IFAB añade un caso: tras el saque, un rival puede entrar y presionar legalmente una vez el balón está en juego.",
        "Consecuencia táctica (deducción didáctica, no cifra): si los centrales reciben dentro del área y abiertos, los rivales salen desde más lejos y el central gana tiempo. El saque largo queda como alternativa (CTA).",
        "No se afirma ningún porcentaje sobre balones largos ganados o perdidos.",
      ],
      sources=[("IFAB — Law 16: The Goal Kick", "https://www.theifab.com/laws/latest/the-goal-kick/", "Ball in play when kicked and clearly moves; opponents outside the penalty area until then."),
               ("The FA — Law 16: The Goal Kick", "https://www.thefa.com/football-rules-governance/lawsandrules/laws/football-11-11/law-16---the-goal-kick", "Same wording for 11v11.")],
      assumptions=["Nuestro equipo (azul) saca desde su arco (x = 0). Área: x ≤ 15,71, y 20,35-79,65."],
      glossary=[("goal kick", "saque de meta / saque de puerta"), ("penalty area", "área (penal / grande)"), ("split", "abrirse"), ("play out from the back", "salir jugando")],
      vo_notes_en=["Say 'Law 16' clearly in S6."], vo_notes_es=["Decir 'Regla 16' con claridad en S6."],
      handoff=["Resaltar el área penal (contorno blanco) en S2, S5 y S6. En S5, B9 y B10 esperan con los pies FUERA del área hasta el instante del pase (master 19.8 s).",
               "S3: saque largo en parábola alta hasta el medio; disputa aérea y congelado sin desenlace.",
               "Chip de fuente 'IFAB Law 16' en S6."],
      qa=["S5: B9 and B10 outside the penalty area (x > 15.71) until the ball is kicked", "Short pass lands inside the box with A5", "No goal or turnover shown"],
      pub={"en": dict(titles=["Goal kicks: the rules give you free time", "Why centre-backs split inside the box on goal kicks"],
                      desc="On a goal kick, opponents must stay outside the penalty area until the ball is kicked and clearly moves (Law 16). Split your centre-backs wide inside the box and that rule gives you time to play out.",
                      cover="FREE TIME / *from the rulebook*", tags=["#football", "#soccer", "#footballtactics", "#buildup", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Saque de meta: el reglamento te regala tiempo", "Por qué los centrales se abren dentro del área en el saque"],
                      desc="En el saque de meta, los rivales deben quedarse fuera del área hasta que el balón se patea y se mueve claramente (Regla 16). Abre a tus centrales dentro del área y esa regla te da tiempo para salir jugando.",
                      cover="TIEMPO GRATIS / *del reglamento*", tags=["#fútbol", "#tácticadefútbol", "#salidajugando", "#reglamento", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="On a goal kick, the rules give you free time. Do you use it? ⏱️\n\n📘 Law 16: opponents stay outside the box until the ball is kicked and clearly moves\n🔴 Kick long by default → 50/50 in midfield\n🟢 Centre-backs split wide inside the box → they have to come from outside → time to play\n\nUse the box.",
                         tt="Free time from the rulebook ⏱️ Use the box on goal kicks.", yt="Goal kicks: the rules give you free time ⚽",
                         pin="Does your team play short or go long on goal kicks? 👇"),
              "es": dict(ig="En el saque de meta, el reglamento te regala tiempo. ¿Lo usas? ⏱️\n\n📘 Regla 16: los rivales fuera del área hasta que el balón se patea y se mueve\n🔴 Saque largo por defecto → balón dividido en el medio\n🟢 Centrales abiertos dentro del área → los rivales vienen de afuera → tiempo para jugar\n\nUsa el área.",
                         tt="Tiempo gratis del reglamento ⏱️ Usa el área en el saque de meta.", yt="Saque de meta: el reglamento te regala tiempo ⚽",
                         pin="¿Tu equipo sale corto o saca largo? 👇")})
    p = E.p
    p("A1", "A", "Our goalkeeper (TAKES THE GOAL KICK)", "Nuestro arquero (SACA)", 5, 50)
    p("A4", "A", "Our left centre-back", "Nuestro central izquierdo", 8, 30); p("A5", "A", "Our right centre-back", "Nuestro central derecho", 8, 70)
    p("A6", "A", "Our holding midfielder", "Nuestro volante de contención", 22, 50); p("A2", "A", "Our right-back", "Nuestro lateral derecho", 22, 92)
    p("A3", "A", "Our left-back", "Nuestro lateral izquierdo", 22, 8); p("A9", "A", "Our striker", "Nuestro delantero", 50, 50)
    p("B9", "B", "Their forward", "Su delantero", 19, 42); p("B10", "B", "Their forward", "Su delantero", 19, 58); p("B8", "B", "Their midfielder on A6", "Su volante sobre A6", 26, 50)
    p("B7", "B", "Their winger", "Su extremo", 32, 78); p("B11", "B", "Their winger", "Su extremo", 32, 22); p("B4", "B", "Their centre-back", "Su central", 56, 50)
    E.setup(holder="A1", ball=(5.6, 50), cam_target=(20, 52), fov=58, cam_desc="High behind OUR goal, ~22 m behind target, 26 m high, looking toward +x; frame x 0-60, full width")
    E.scene("Hook: free time", 3.5, ("FREE TIME?", "¿TIEMPO GRATIS?"), ("Goal kicks give you free time. Do you use it?", "El saque de meta te regala tiempo. ¿Lo usas?"),
            [hl(0.2, "A1", 3.3)], [o(0.6, 3.5, "box_outline_white", "", "", "penalty area")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: goal kick", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Goal kick. Your centre-backs are split wide, inside the box.", "Saque de meta. Tus centrales están abiertos, dentro del área."),
            [hl(0.3, "A5", 3.5)], [o(0.0, 4.0, "box_outline_white", "", "", "penalty area"), o(0.6, 4.0, "label_chip_orange", "MUST WAIT OUTSIDE", "DEBEN ESPERAR AFUERA", "B9,B10")])
    E.scene("A · Long by default", 7.0, ("A · LONG", "A · LARGO"),
            ("He kicks it long without looking. A fifty-fifty in midfield: it's a coin toss.", "Saca largo sin mirar. Balón dividido en el medio: es una moneda al aire."),
            [ball(0.3, "A1", "goal_kick", None, 2.0, to=(52, 50), notes="High long goal kick to the halfway line."),
             mv(0.6, "B4", (53, 50), 1.4, "attack_the_ball"), mv(0.6, "A9", (51.5, 50), 1.2, "challenge_run"),
             act(2.3, "aerial_duel", "B4", 0.4, "Aerial contest; freeze before the outcome."), freeze_at(2.5, 4.5)],
            [o(0.3, 2.3, "pass_arc_white", "", "", "A1->(52,50)"), o(2.5, 7.0, "coin_icon_red", "50 / 50", "50 / 50", "(52,50)")],
            transition="rewind_effect", sfx=[(0.3, "long kick"), (2.5, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Short, inside the box", 8.0, ("B · USE THE BOX", "B · USA EL ÁREA"),
            ("Now he plays short, inside the box. Their forwards had to wait outside, so your centre-back has time to play.",
             "Ahora juega corto, dentro del área. Sus delanteros tuvieron que esperar afuera, así que tu central tiene tiempo para jugar."),
            [ball(0.3, "A1", "goal_kick", "A5", 0.8, notes="Short goal kick to A5 inside the box. Ball in play when kicked and clearly moves."),
             mv(0.3, "B10", (13, 64), 1.3, "press_after_kick", "B10 may only enter the box once the ball is in play."),
             mv(0.3, "B9", (14, 50), 1.3, "press_after_kick"),
             ball(1.6, "A5", "pass_ground", "A2", 0.9, notes="A5 plays out to A2 before B10 arrives."), freeze_at(2.6, 5.4, "Freeze with A2 on the ball and space ahead.")],
            [o(0.0, 8.0, "box_outline_white", "", "", "penalty area"), o(0.3, 1.1, "pass_line_solid_white", "", "", "A1->A5"),
             o(1.6, 2.5, "pass_line_solid_white", "", "", "A5->A2"), o(2.6, 8.0, "label_chip_green_check", "TIME TO PLAY", "TIEMPO PARA JUGAR", "A2")],
            transition="flash_to_freeze", sfx=[(0.3, "short pass"), (1.6, "pass kick"), (2.6, "freeze click")])
    E.still("Why: Law 16", 6.0, ("WHY", "POR QUÉ"),
            ("Law sixteen: opponents stay outside the box until the ball is kicked and moves. That distance is your time.", "Regla dieciséis: los rivales fuera del área hasta que se patea. Esa distancia es tu tiempo."),
            of=5, at=0.3, events=[hl(0.2, "B10", 5.5, "Distance B10 -> A5 drawn.")],
            overlays=[o(0.2, 6.0, "box_outline_white", "", "", "penalty area"), o(0.6, 6.0, "distance_bar_green", "YOUR TIME", "TU TIEMPO", "B10->A5"),
                      o(1.6, 6.0, "source_chip_small", "IFAB Law 16", "Regla 16 IFAB", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Split wide inside the box. Short or long: what does your team do?", "Ábranse dentro del área. ¿Corto o largo: qué hace tu equipo?"),
           ("USE THE BOX", "USA EL ÁREA"), [("Split wide inside the box", "Ábranse dentro del área"), ("They wait outside: use the time", "Ellos esperan afuera: usa el tiempo")],
           ("Short or long: what does your team do?", "¿Corto o largo: qué hace tu equipo?"))
    return E
