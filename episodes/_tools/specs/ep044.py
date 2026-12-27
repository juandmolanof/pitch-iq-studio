"""EP044 · football · First Touch Past Him (2027-W05). Offensive 1v1, second person. Replaces 'Support Angles' (Juan, 2026-12-27: one offensive 1v1 per week)."""
from epkit import *
TEAMS = [{"id": "A", "name_en": "Your team", "name_es": "Tu equipo", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "B", "name_en": "Opponent", "name_es": "Rival", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]

def build():
    E = Ep("EP044", "football", "2027-W05", "2027-02-03", teams=TEAMS,
      title=("First Touch Past Him", "Primer toque para superarlo"),
      brand=("PITCH IQ · 1V1", "PITCH IQ · 1V1"),
      hook=("Your first touch can beat him before he even arrives.", "Tu primer toque puede superarlo antes de que llegue."),
      cta=("Stop it, or take it past him?", "¿La paras o lo superas?"),
      objective=("Use a directional first touch into the space beside a pressing defender, away from his run, instead of stopping the ball dead",
                 "Usar un control orientado al espacio junto al defensor que presiona, lejos de su carrera, en vez de parar el balón en seco"),
      problem="The player stops the ball dead under his foot; the pressing defender arrives and he is stuck.",
      solution="Directional first touch into the space beside the defender, away from his run: one touch and he is past before the defender can stop.",
      takeaway="Make your first touch a move: touch it away from his run.",
      fmt="error / rewind / solution", category="offensive 1v1 / first touch", difficulty="intermediate", score=4.3,
      hypothesis="Growth test: technique-led offensive 1v1 in second person. 'One touch and he's gone' payoff for rewatches.",
      risk_notes="FIFA coaching point paraphrased (different types of directional controls and feints to beat the defender; positive first touch to engage). No foul or goal shown.",
      key=["A7", "B3", "A6"],
      research=[
        "FIFA Training Centre, sesión 06-5 (fuente 1): animar a los atacantes a usar distintos tipos de control orientado y fintas para superar al defensor.",
        "FIFA Training Centre, sesión 3-05-6 (fuente 2): orientar el primer toque según la presión del defensor; un primer toque positivo para encararlo.",
        "Deducción didáctica: un defensor que corre a presionar no puede frenar y cambiar de dirección al instante; el toque hacia el lado contrario a su carrera aprovecha eso. Sin cifras.",
      ],
      sources=[("FIFA Training Centre — Finishing: Dribbling past the defender and scoring (06-5)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/finishing-dribbling-past-the-defender-and-scoring.php", "Different types of directional controls and feints to beat the defender."),
               ("FIFA Training Centre — 1v1 finishing: Beating the defender and scoring (3-05-6)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/1v1-finishing-beating-the-defender-and-score.php", "Orientate the first touch to the defender's pressure; positive first touch to engage him.")],
      assumptions=["Ejemplo simulado: tú eres A7 (azul), recibes por el carril derecho interior; B3 sale a presionarte."],
      glossary=[("directional first touch", "control orientado"), ("stop it dead", "pararla en seco"), ("press", "presionar / salir al cruce")],
      vo_notes_en=["S5: 'One touch' with a beat after it."], vo_notes_es=["S5: 'Un toque' con una pausa breve."],
      handoff=["Chip 'TÚ'/'YOU' fijo sobre A7.", "S3: A7 la para en seco (pie encima del balón); B3 llega; congelar sin robo.",
               "S5: A7 toca el balón al espacio junto a B3, lejos de su carrera, y queda a su lado/pasado; flecha del toque en verde. Congelar sin contacto."],
      qa=["S5: the first touch goes away from B3's run", "S5 freeze: A7 level with or past B3, no contact", "No foul, shot or goal shown"],
      pub={"en": dict(titles=["One touch and he's gone", "Stop it dead or take it past him?"],
                      desc="The defender is sprinting to press you. Stop it dead and he arrives. Make your first touch go into the space beside him, away from his run: one touch, and you're past before he can stop.",
                      cover="ONE TOUCH / *and he's gone*", tags=["#football", "#soccer", "#1v1", "#firsttouch", "#footballskills", "#footballiq"]),
           "es": dict(titles=["Un toque y lo pasaste", "¿La paras en seco o lo superas?"],
                      desc="El defensor corre a presionarte. Si la paras en seco, llega. Haz que tu primer toque vaya al espacio a su lado, lejos de su carrera: un toque, y lo pasaste antes de que pueda frenar.",
                      cover="UN TOQUE / *y lo pasaste*", tags=["#fútbol", "#1contra1", "#controlorientado", "#consejosdefútbol", "#futbolamateur", "#inteligenciatáctica"])},
      social={"en": dict(ig="Your first touch can beat him before he even arrives. ✨\n\n🔴 Stop it dead → he arrives → you're stuck\n🟢 Touch it into the space beside him, away from his run → one touch, you're past\n\nMake your first touch a move.",
                         tt="One touch and he's gone ✨ Make your first touch a move.", yt="One touch and he's gone ⚽",
                         pin="Which foot do you use for your first touch? 👇"),
              "es": dict(ig="Tu primer toque puede superarlo antes de que llegue. ✨\n\n🔴 La paras en seco → llega → quedas atrapado\n🟢 La tocas al espacio a su lado, lejos de su carrera → un toque, lo pasaste\n\nQue tu primer toque sea un movimiento.",
                         tt="Un toque y lo pasaste ✨ Que tu primer toque sea un movimiento.", yt="Un toque y lo pasaste ⚽",
                         pin="¿Con qué pie das tu primer toque? 👇")})
    p = E.p
    p("A6", "A", "Your midfielder (PASSER)", "Tu volante (PASADOR)", 55, 45); p("A7", "A", "YOU (receiving)", "TÚ (recibes)", 68, 30)
    p("A9", "A", "Your striker", "Tu delantero", 86, 48); p("A3", "A", "Your left-back", "Tu lateral izquierdo", 58, 10)
    p("B3", "B", "Their defender (PRESSING YOU)", "Su defensor (TE PRESIONA)", 77, 33); p("B4", "B", "Their centre-back", "Su central", 88, 44)
    p("B6", "B", "Their midfielder", "Su volante", 64, 50); p("B2", "B", "Their full-back", "Su lateral", 82, 14)
    E.setup(holder="A6", ball=(55.6, 44.5), cam_target=(70, 32), fov=50, cam_desc="High behind your team on the left, ~18 m behind target, 22 m high, looking toward +x; frame x 50-92, y 0-60")
    E.scene("Hook: beat him with one touch", 3.5, ("ONE TOUCH", "UN TOQUE"), ("Your first touch can beat him before he even arrives.", "Tu primer toque puede superarlo antes de que llegue."),
            [hl(0.2, "A7", 3.3)], [o(0.0, 3.5, "player_tag_you", "YOU", "TÚ", "A7"), o(0.6, 3.5, "label_chip_orange", "PRESSING", "PRESIONA", "B3")],
            move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: he's coming", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("The ball comes to you. He's sprinting to press.", "El balón viene a ti. Él corre a presionarte."),
            [hl(0.3, "B3", 3.5)], [o(0.0, 4.0, "player_tag_you", "YOU", "TÚ", "A7"), o(0.6, 4.0, "arrow_orange", "", "", "B3->A7")])
    E.scene("A · Stopped dead", 7.0, ("A · STOPPED", "A · PARADA"),
            ("You stop it dead under your foot. He arrives, and you're stuck.", "La paras en seco bajo tu pie. Él llega, y quedas atrapado."),
            [ball(0.3, "A6", "pass_ground", "A7", 0.8), act(1.1, "sole_stop", "A7", 0.3, "Ball stopped dead under the sole."),
             mv(0.5, "B3", (70.5, 31), 1.2, "press"), freeze_at(1.9, 5.1, "Freeze: B3 on A7, no way forward.")],
            [o(0.0, 7.0, "player_tag_you", "YOU", "TÚ", "A7"), o(0.3, 1.1, "pass_line_solid_white", "", "", "A6->A7"), o(1.9, 7.0, "red_x_icon_and_ring", "STUCK", "ATRAPADO", "A7")],
            transition="rewind_effect", sfx=[(0.3, "pass"), (1.1, "dead stop"), (1.9, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Touch past him", 8.0, ("B · TOUCH PAST", "B · TOCA Y PASA"),
            ("Now your first touch goes into the space beside him. One touch, and you're past.", "Ahora tu primer toque va al espacio a su lado. Un toque, y ya lo pasaste."),
            [ball(0.3, "A6", "pass_ground", "A7", 0.8), mv(0.5, "B3", (70.5, 31), 1.2, "press"),
             mv(1.1, "A7", (74, 24), 0.9, "directional_first_touch_past", "Touch away from B3's run, into the space on his outside."),
             freeze_at(2.1, 5.9, "Freeze: A7 level with/past B3, ball ahead.")],
            [o(0.0, 8.0, "player_tag_you", "YOU", "TÚ", "A7"), o(0.3, 1.1, "pass_line_solid_white", "", "", "A6->A7"), o(1.1, 2.0, "touch_arrow_green", "", "", "A7 path"),
             o(2.1, 8.0, "label_chip_green_check", "PAST HIM", "LO PASASTE", "A7")],
            transition="flash_to_freeze", sfx=[(0.3, "pass"), (1.1, "crisp first touch"), (2.1, "freeze click")])
    E.still("Why: he can't stop", 6.0, ("WHY", "POR QUÉ"),
            ("He's running one way. Your touch takes the ball the other way, before he can stop.", "Él corre hacia un lado. Tu toque lleva el balón al otro, antes de que pueda frenar."),
            of=5, at=1.5, events=[hl(0.2, "B3", 5.5)],
            overlays=[o(0.0, 6.0, "player_tag_you", "YOU", "TÚ", "A7"), o(0.4, 6.0, "arrow_orange", "HIS RUN", "SU CARRERA", "B3 path"), o(0.8, 6.0, "touch_arrow_green", "YOUR TOUCH", "TU TOQUE", "A7 path"),
                      o(1.6, 6.0, "source_chip_small", "FIFA Training Centre", "FIFA Training Centre", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Make your first touch a move. Stop it, or take it past him?", "Que tu primer toque sea un movimiento. ¿La paras o lo superas?"),
           ("TOUCH PAST HIM", "TOCA Y SUPÉRALO"), [("Don't stop it dead", "No la pares en seco"), ("Touch it away from his run", "Tócala lejos de su carrera")],
           ("Stop it, or take it past him?", "¿La paras o lo superas?"))
    return E
