"""EP038 · football · Move Onto the Pass (2027-W04). Offensive 1v1, second person. Replaces 'Short Corners' (Juan, 2026-12-27: one offensive 1v1 per week)."""
from epkit import *
TEAMS = [{"id": "A", "name_en": "Your team", "name_es": "Tu equipo", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "B", "name_en": "Opponent", "name_es": "Rival", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]

def build():
    E = Ep("EP038", "football", "2027-W04", "2027-01-27", teams=TEAMS,
      title=("Move Onto the Pass", "Ataca el pase"),
      brand=("PITCH IQ · 1V1", "PITCH IQ · 1V1"),
      hook=("You wait for the ball. And the defender gets there first.", "Esperas el balón. Y el defensor llega primero."),
      cta=("Do you wait or attack the pass?", "¿Esperas o atacas el pase?"),
      objective=("Move onto the pass instead of waiting for it, to arrive first and gain momentum and an advantage over the defender",
                 "Ir hacia el pase en lugar de esperarlo, para llegar primero y ganar impulso y ventaja sobre el defensor"),
      problem="The forward stands still and waits for the ball; the defender steps in tight before it arrives.",
      solution="Move onto the pass: meet the ball first, already running, so the defender has to react to you.",
      takeaway="Don't wait for the ball: meet it with speed.",
      fmt="error / rewind / solution", category="offensive 1v1 / receiving", difficulty="beginner", score=4.3,
      hypothesis="Growth test: offensive 1v1 with a single habit ('don't wait'). Does a one-word fix keep retention high?",
      risk_notes="FIFA wording paraphrased: 'move onto the pass to gain momentum and an advantage over the defender'. No interception or goal shown.",
      key=["A9", "B4", "A8"],
      research=[
        "FIFA Training Centre, sesión 3-05-6 (fuente 1): se pide a los jugadores moverse hacia el pase para ganar impulso y ventaja sobre el defensor; el atacante debe intentar superar al defensor y trabajar el espacio para el tiro con fintas.",
        "FIFA Training Centre, sesión 06-4 (fuente 2): la coordinación entre pasador y receptor es clave para que el receptor llegue al balón con buen tiempo.",
        "Deducción didáctica: quieto, el receptor deja que el defensor decida la distancia; en movimiento, el defensor tiene que reaccionar. Sin cifras.",
      ],
      sources=[("FIFA Training Centre — 1v1 finishing: Beating the defender and scoring (3-05-6)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/1v1-finishing-beating-the-defender-and-score.php", "Players move onto the pass to gain momentum and an advantage over the defender."),
               ("FIFA Training Centre — Finishing: Offering to receive and score (06-4)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/finishing-offering-to-receive-and-score.php", "Passer-runner coordination so the receiver meets the ball with good timing.")],
      assumptions=["Ejemplo simulado: tú eres A9 (azul), delantero en el borde del área; A8 te da el pase."],
      glossary=[("move onto the pass", "atacar el pase / ir hacia el balón"), ("momentum", "impulso / inercia"), ("step in", "anticiparse / meterse delante")],
      vo_notes_en=["S6: contrast 'he decides' / 'you decide'."], vo_notes_es=["S6: contraste 'decide él' / 'decides tú'."],
      handoff=["Chip 'TÚ'/'YOU' fijo sobre A9.", "S3: A9 quieto; B4 se le pega antes de que llegue el balón; congelar sin robo.",
               "S5: A9 arranca hacia el balón, lo recibe primero en carrera y sigue hacia B4 con impulso; congelar en el encare, sin regate ni tiro."],
      qa=["S5: A9 is already moving when the pass is played", "S5 freeze: A9 running at B4 with the ball, no contact", "No interception, shot or goal shown"],
      pub={"en": dict(titles=["Don't wait for the ball: attack the pass", "Why the defender always gets there first"],
                      desc="Stand still and wait, and the defender steps in before the ball arrives. Move onto the pass: you meet it first, already running, and now he has to react to you.",
                      cover="DON'T WAIT / *meet the ball*", tags=["#football", "#soccer", "#1v1", "#striker", "#footballskills", "#footballiq"]),
           "es": dict(titles=["No esperes el balón: ataca el pase", "Por qué el defensor siempre llega primero"],
                      desc="Si te quedas quieto esperando, el defensor se anticipa antes de que llegue el balón. Ataca el pase: llegas primero, ya en carrera, y ahora él tiene que reaccionar a ti.",
                      cover="NO ESPERES / *ve al balón*", tags=["#fútbol", "#1contra1", "#delantero", "#consejosdefútbol", "#futbolamateur", "#inteligenciatáctica"])},
      social={"en": dict(ig="You wait for the ball. And the defender gets there first. 🏃\n\n🔴 Stand still → he steps in tight before the ball arrives\n🟢 Move onto the pass → you meet it first → already running at him\n\nDon't wait. Meet the ball.",
                         tt="Don't wait for the ball 🏃 Attack the pass.", yt="Don't wait for the ball: attack the pass ⚽",
                         pin="Strikers: do you wait for it or go meet it? 👇"),
              "es": dict(ig="Esperas el balón. Y el defensor llega primero. 🏃\n\n🔴 Te quedas quieto → se te pega antes de que llegue el balón\n🟢 Atacas el pase → llegas primero → ya vas en carrera hacia él\n\nNo esperes. Ve al balón.",
                         tt="No esperes el balón 🏃 Ataca el pase.", yt="No esperes el balón: ataca el pase ⚽",
                         pin="Delanteros: ¿la esperan o la van a buscar? 👇")})
    p = E.p
    p("A8", "A", "Your midfielder (PASSER)", "Tu volante (PASADOR)", 64, 36); p("A9", "A", "YOU (striker)", "TÚ (delantero)", 80, 50)
    p("A7", "A", "Your winger", "Tu extremo", 80, 86); p("A10", "A", "Your attacking midfielder", "Tu mediapunta", 70, 60)
    p("B4", "B", "Their centre-back (ON YOU)", "Su central (SOBRE TI)", 84.5, 52); p("B5", "B", "Their centre-back", "Su central", 86, 34)
    p("B6", "B", "Their midfielder", "Su volante", 72, 44); p("B2", "B", "Their full-back", "Su lateral", 86, 76)
    E.setup(holder="A8", ball=(64.6, 36.5), cam_target=(78, 48), fov=50, cam_desc="High behind your team, ~18 m behind target, 22 m high, looking toward +x; frame x 58-100")
    E.scene("Hook: he gets there first", 3.5, ("WHY?", "¿POR QUÉ?"), ("You wait for the ball. And the defender gets there first.", "Esperas el balón. Y el defensor llega primero."),
            [hl(0.2, "A9", 3.3)], [o(0.0, 3.5, "player_tag_you", "YOU", "TÚ", "A9"), o(0.6, 3.5, "label_chip_question", "WAITING?", "¿ESPERANDO?", "A9")],
            move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the pass is coming", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("The pass is coming to you on the edge of the box.", "El pase viene hacia ti en el borde del área."),
            [hl(0.3, "A8", 3.5)], [o(0.0, 4.0, "player_tag_you", "YOU", "TÚ", "A9"), o(0.6, 4.0, "pass_option_dashed_white", "", "", "A8->A9")])
    E.scene("A · Standing still", 7.0, ("A · WAITING", "A · ESPERANDO"),
            ("You stand still and wait. He steps in tight before the ball arrives.", "Te quedas quieto y esperas. Él se te pega antes de que llegue el balón."),
            [ball(0.3, "A8", "pass_ground", "A9", 1.0), mv(0.3, "B4", (81.5, 50.5), 1.0, "step_in_tight"),
             freeze_at(1.4, 5.6, "Freeze on the reception: B4 tight on A9's back.")],
            [o(0.0, 7.0, "player_tag_you", "YOU", "TÚ", "A9"), o(0.3, 1.3, "pass_line_solid_white", "", "", "A8->A9"), o(1.4, 7.0, "red_x_icon_and_ring", "HE DECIDES", "DECIDE ÉL", "B4")],
            transition="rewind_effect", sfx=[(0.3, "pass"), (1.4, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Meet the ball", 8.0, ("B · ATTACK THE PASS", "B · ATACA EL PASE"),
            ("Now you move onto the pass. You meet it first, and you're already running at him.", "Ahora atacas el pase. Llegas primero, y ya vas corriendo hacia él."),
            [mv(0.1, "A9", (75, 45), 0.9, "move_onto_pass"), ball(0.3, "A8", "pass_ground", "A9", 0.7),
             mv(1.1, "A9", (80, 44), 0.9, "carry_with_momentum"), mv(0.8, "B4", (83, 48), 1.0, "react_and_turn"),
             freeze_at(2.1, 5.9, "Freeze: A9 running at B4 with the ball.")],
            [o(0.0, 8.0, "player_tag_you", "YOU", "TÚ", "A9"), o(0.1, 1.0, "run_arrow_blue", "", "", "A9 path"), o(0.3, 1.0, "pass_line_solid_white", "", "", "A8->A9"),
             o(2.1, 8.0, "label_chip_green_check", "YOU DECIDE", "DECIDES TÚ", "A9")],
            transition="flash_to_freeze", sfx=[(0.3, "pass"), (1.0, "first touch on the run"), (2.1, "freeze click")])
    E.still("Why: moving beats waiting", 6.0, ("WHY", "POR QUÉ"),
            ("Standing still, he decides. Moving, you decide, and he has to react.", "Quieto, decide él. En movimiento, decides tú, y él tiene que reaccionar."),
            of=5, at=2.0, ghosts=((3, 1.3), ["A9", "B4"]), events=[hl(0.2, "A9", 5.5)],
            overlays=[o(0.0, 6.0, "player_tag_you", "YOU", "TÚ", "A9"), o(0.4, 6.0, "momentum_arrow_green", "MOMENTUM", "IMPULSO", "A9"),
                      o(1.6, 6.0, "source_chip_small", "FIFA Training Centre", "FIFA Training Centre", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Meet the ball, don't wait for it. Do you wait or attack the pass?", "Ve al balón, no lo esperes. ¿Esperas o atacas el pase?"),
           ("MOVE ONTO THE PASS", "ATACA EL PASE"), [("Don't wait for the ball", "No esperes el balón"), ("Meet it with speed", "Ve a buscarlo con velocidad")],
           ("Do you wait or attack the pass?", "¿Esperas o atacas el pase?"))
    return E
