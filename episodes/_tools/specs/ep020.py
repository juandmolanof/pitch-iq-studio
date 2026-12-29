"""EP020 · football · Tight or Loose? Read It Before You Receive (2027-W01). Offensive 1v1, second person. Replaces 'Goal Kicks: Use the Box' (Juan, 2026-12-27: one offensive 1v1 per week)."""
from epkit import *
TEAMS = [{"id": "A", "name_en": "Your team", "name_es": "Tu equipo", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "B", "name_en": "Opponent", "name_es": "Rival", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]

def build():
    E = Ep("EP020", "football", "2027-W01", "2027-01-06", teams=TEAMS,
      variable=dict(actors=["A10"], en="Only whether you check your shoulder before the pass, and so your first touch; the pass, the camera and the defender's run are identical until your touch",
                    es="Solo cambia si miras por encima del hombro antes del pase, y por eso tu primer toque; el pase, la cámara y la carrera del defensor son idénticos hasta tu toque"),
      reference=("White ground mark where you receive (70,48) plus the mowing stripes; anchored to the ground, in frame from the setup through the explanation", (70, 48)),
      title=("Tight or Loose? Read It Before You Receive", "¿Encima o lejos? Léelo antes de recibir"),
      brand=("PITCH IQ · 1V1", "PITCH IQ · 1V1"),
      hook=("Your back to goal. Do you turn, or play it back?", "De espaldas al arco. ¿Te giras o la devuelves?"),
      cta=("Do you turn or play it back?", "¿Te giras o la devuelves?"),
      objective=("Check the defender before the pass: if he is tight, protect the ball on the safe side; if he is loose, take a positive first touch forward and face him",
                 "Mirar al defensor antes del pase: si está encima, proteger del lado seguro; si está lejos, primer toque hacia adelante y encararlo"),
      problem="The player receives with his back to goal by habit, even when the defender is several metres away, and ends up playing it back.",
      solution="Check the shoulder before the pass. Loose defender: first touch forward with the front foot, turn and face him 1v1.",
      takeaway="Tight: protect it on the safe side. Loose: first touch forward and face him.",
      fmt="error / rewind / solution", category="offensive 1v1 / receiving", difficulty="beginner", score=4.4,
      hypothesis="Growth test (Juan, 2026-12-27): first offensive 1v1 episode in second person. Does 'you' framing raise saves and follows?",
      risk_notes="FIFA coaching point quoted as written (defender not tight → positive first touch with the front foot instead of receiving on the safe side with the back to goal). No distance in metres is claimed as a rule.",
      key=["A10", "B4", "A6"],
      research=[
        "FIFA Training Centre, sesión 3-05-6 (fuente 1): el receptor debe estar atento a la presión del defensor para orientar su primer toque. Con el defensor no encima, en vez de recibir del lado seguro de espaldas al arco, puede dar un primer toque positivo con el pie adelantado y encarar al defensor.",
        "La misma sesión pide moverse hacia el pase para ganar impulso y ventaja sobre el defensor.",
        "FIFA Training Centre, sesión 11-3 (fuente 2): movimientos sutiles y engaños para separarse del marcador y abrir espacio para el toque.",
        "No se afirma ninguna distancia exacta como regla: 'encima' y 'lejos' se muestran con una barra de distancia sin cifra.",
      ],
      sources=[("FIFA Training Centre — 1v1 finishing: Beating the defender and scoring (3-05-6)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/1v1-finishing-beating-the-defender-and-score.php", "Orientate the first touch to the defender's pressure; if he is not tight, positive first touch with the front foot to engage him."),
               ("FIFA Training Centre — Finishing exercise: Feinting and finishing (11-3)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/11finishing-exercise-feinting-and-finishing.php", "Subtle, deceptive movements to get away from a marker and open space to take a touch into.")],
      assumptions=["Ejemplo simulado: tú eres A10 (azul), de espaldas al arco rival en la zona del mediapunta. Sin equipos ni jugadores reales."],
      glossary=[("safe side", "lado seguro (el cuerpo entre el balón y el rival)"), ("first touch", "primer toque / control"), ("check your shoulder", "mirar por encima del hombro / perfilarse"), ("tight / loose", "encima / lejos")],
      vo_notes_en=["Speak to the viewer: 'you'. S6: contrast 'tight' / 'loose'."], vo_notes_es=["Hablarle al espectador de tú. S6: contraste 'encima' / 'lejos'."],
      handoff=["Chip 'TÚ'/'YOU' fijo sobre A10 durante todo el video.", "Barra de distancia A10-B4 sin cifra en S2, S5 y S6 (verde = lejos).",
               "S3: A10 recibe de espaldas, B4 cierra, A10 devuelve a A6. S5: A10 gira la cabeza antes del pase, primer toque hacia adelante, queda de frente a B4. Sin regate ni gol: congelar en el encare."],
      qa=["S5: A10 checks the shoulder before the pass arrives", "S5 freeze: A10 facing B4 with the ball, no contact", "No goal or dribble outcome shown"],
      pub={"en": dict(titles=["Back to goal: turn or play it back?", "Read the defender before the ball arrives"],
                      desc="Before the pass, check your shoulder. If the defender is tight, protect the ball on the safe side. If he is loose, take your first touch forward and face him. Most players receive with their back to goal out of habit.",
                      cover="TIGHT OR LOOSE? / *read it first*", tags=["#football", "#soccer", "#1v1", "#footballskills", "#soccertips", "#footballiq"]),
           "es": dict(titles=["De espaldas: ¿te giras o la devuelves?", "Lee al defensor antes de que llegue el balón"],
                      desc="Antes del pase, mira por encima del hombro. Si el defensor está encima, protege el balón del lado seguro. Si está lejos, tu primer toque va hacia adelante y lo encaras. Casi todos reciben de espaldas por costumbre.",
                      cover="¿ENCIMA O LEJOS? / *léelo antes*", tags=["#fútbol", "#1contra1", "#tácticadefútbol", "#consejosdefútbol", "#futbolamateur", "#inteligenciatáctica"])},
      social={"en": dict(ig="Your back to goal. Do you turn, or play it back? 👀\n\n🔴 Receive back to goal by habit → he closes you → you play it back\n🟢 Check your shoulder first → he's loose → first touch forward → you face him 1v1\n\nTight: protect it. Loose: turn.",
                         tt="Tight or loose? 👀 Read him before the ball arrives.", yt="Back to goal: turn or play it back? ⚽",
                         pin="Be honest: do you check your shoulder before every pass? 👇"),
              "es": dict(ig="De espaldas al arco. ¿Te giras o la devuelves? 👀\n\n🔴 Recibes de espaldas por costumbre → te cierra → la devuelves\n🟢 Miras antes por encima del hombro → está lejos → primer toque adelante → lo encaras 1 contra 1\n\nEncima: protégela. Lejos: gírate.",
                         tt="¿Encima o lejos? 👀 Léelo antes de recibir.", yt="De espaldas: ¿te giras o la devuelves? ⚽",
                         pin="Sé sincero: ¿miras por encima del hombro antes de cada pase? 👇")})
    p = E.p
    p("A6", "A", "Your midfielder (PASSER)", "Tu volante (PASADOR)", 55, 40); p("A10", "A", "YOU (receiving)", "TÚ (recibes)", 70, 48)
    p("A9", "A", "Your striker", "Tu delantero", 86, 40); p("A7", "A", "Your winger", "Tu extremo", 72, 88); p("A4", "A", "Your centre-back", "Tu central", 38, 45)
    p("B4", "B", "Their centre-back (ON YOU)", "Su central (SOBRE TI)", 77, 50); p("B5", "B", "Their centre-back", "Su central", 88, 36)
    p("B6", "B", "Their midfielder", "Su volante", 62, 58); p("B8", "B", "Their midfielder", "Su volante", 60, 30); p("B2", "B", "Their full-back", "Su lateral", 82, 80)
    E.setup(holder="A6", ball=(55.6, 40), cam_target=(70, 48), fov=50, cam_desc="High behind your team, ~18 m behind target, 22 m high, looking toward +x; frame x 50-92")
    E.scene("Hook: turn or play back", 3.5, ("TURN?", "¿GIRAR?"), ("Your back to goal. Do you turn, or play it back?", "De espaldas al arco. ¿Te giras o la devuelves?"),
            [hl(0.2, "A10", 3.3)], [o(0.0, 3.5, "player_tag_you", "YOU", "TÚ", "A10"), o(0.6, 3.5, "label_chip_question", "TIGHT OR LOOSE?", "¿ENCIMA O LEJOS?", "B4")],
            move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: check first", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Before the pass, check your shoulder: how close is he?", "Antes del pase, mira por encima del hombro: ¿qué tan cerca está?"),
            [act(0.4, "scan_head_turn", "A10", 0.5, "Shoulder check toward B4.")],
            [o(0.0, 4.0, "player_tag_you", "YOU", "TÚ", "A10"), o(0.8, 4.0, "distance_bar_neutral", "", "", "A10->B4")])
    E.scene("A · Back to goal by habit", 7.0, ("A · BY HABIT", "A · POR COSTUMBRE"),
            ("Back to goal, you wait. He closes you down, and you play it back.", "De espaldas, esperas. Te cierra, y la tienes que devolver."),
            [ball(0.3, "A6", "pass_ground", "A10", 0.8, notes="A10 receives facing his own goal."), mv(0.3, "B4", (75, 49.5), 0.8, "close_down"), mv(1.1, "B4", (72.5, 49), 0.6, "close_down", "Keeps closing: you waited."),
             ball(2.0, "A10", "pass_ground", "A6", 0.8, notes="Safe pass back."), freeze_at(2.9, 4.1, "Freeze: ball back with A6, nobody beaten.")],
            [o(0.0, 7.0, "player_tag_you", "YOU", "TÚ", "A10"), o(0.3, 1.1, "pass_line_solid_white", "", "", "A6->A10"), o(2.0, 2.8, "pass_line_back_red", "", "", "A10->A6"),
             o(2.9, 7.0, "red_x_icon_and_ring", "PLAYED BACK", "DEVUELTA", "A10")],
            transition="rewind_effect", sfx=[(0.3, "pass"), (2.0, "pass"), (2.9, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Loose: touch forward", 8.0, ("B · TURN", "B · GÍRATE"),
            ("Now you check first. He's loose, so your first touch goes forward: you turn and face him.", "Ahora miras antes. Está lejos, así que tu primer toque va adelante: te giras y lo encaras."),
            [act(0.0, "scan_head_turn", "A10", 0.4, "Shoulder check before the pass."), ball(0.3, "A6", "pass_ground", "A10", 0.8),
             mv(1.1, "A10", (74, 46), 0.8, "open_first_touch_turn", "Front-foot touch forward, body opens to face B4."), mv(0.3, "B4", (75, 49.5), 0.8, "close_down", "Same run as in A until your touch."), mv(1.1, "B4", (76, 47.5), 0.6, "react_jockey"),
             freeze_at(2.0, 6.0, "Freeze: A10 facing B4 with the ball, space to attack.")],
            [o(0.0, 8.0, "player_tag_you", "YOU", "TÚ", "A10"), o(0.0, 1.0, "distance_bar_green", "LOOSE", "LEJOS", "A10->B4"), o(0.3, 1.1, "pass_line_solid_white", "", "", "A6->A10"),
             o(2.0, 8.0, "label_chip_green_check", "FACE HIM", "ENCÁRALO", "A10")],
            transition="flash_to_freeze", sfx=[(0.3, "pass"), (1.1, "soft first touch"), (2.0, "freeze click")])
    E.still("Why: read it first", 6.0, ("WHY", "POR QUÉ"),
            ("If he's tight, protect it on the safe side. If he's loose, turn and attack him.", "Si está encima, protégela del lado seguro. Si está lejos, gírate y encáralo."),
            of=5, at=1.9, events=[hl(0.2, "A10", 5.5)],
            overlays=[o(0.0, 6.0, "player_tag_you", "YOU", "TÚ", "A10"), o(0.4, 6.0, "split_card_two_cases", "TIGHT → PROTECT | LOOSE → TURN", "ENCIMA → PROTEGE | LEJOS → GÍRATE", "screen"),
                      o(1.6, 6.0, "source_chip_small", "FIFA Training Centre", "FIFA Training Centre", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Read him before the ball arrives. Do you turn or play it back?", "Léelo antes de que llegue el balón. ¿Te giras o la devuelves?"),
           ("TIGHT OR LOOSE?", "¿ENCIMA O LEJOS?"), [("Tight: protect on the safe side", "Encima: protégela del lado seguro"), ("Loose: first touch forward", "Lejos: primer toque adelante")],
           ("Do you turn or play it back?", "¿Te giras o la devuelves?"))
    return E
