"""EP026 · football · Lose Your Marker: Fake, Then Go (2027-W02). Offensive 1v1, second person. Replaces 'Open Ball? Drop.' (Juan, 2026-12-27: one offensive 1v1 per week)."""
from epkit import *
TEAMS = [{"id": "A", "name_en": "Your team", "name_es": "Tu equipo", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "B", "name_en": "Opponent", "name_es": "Rival", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]

def build():
    E = Ep("EP026", "football", "2027-W02", "2027-01-13", teams=TEAMS,
      title=("Lose Your Marker: Fake, Then Go", "Suelta a tu marca: amaga y sal"),
      brand=("PITCH IQ · 1V1", "PITCH IQ · 1V1"),
      hook=("You're marked tight. So how do you get free?", "Te marcan encima. ¿Cómo te sueltas?"),
      cta=("How do you lose your marker?", "¿Cómo sueltas a tu marca?"),
      objective=("Lose a tight marker with a double movement: take him away first, then dart into the space he leaves",
                 "Soltarse de una marca encima con un doble movimiento: primero llevarlo lejos y luego entrar al espacio que deja"),
      problem="The player comes straight to the ball; the marker comes with him and he receives under pressure.",
      solution="First move away (toward goal), the marker follows; then a sharp change of direction back into the space he left, and receive free.",
      takeaway="Take him away first, then dart into the space he leaves.",
      fmt="error / rewind / solution", category="offensive 1v1 / movement off the ball", difficulty="beginner", score=4.3,
      hypothesis="Growth test: offensive 1v1 off the ball, second person. Does 'how do you get free?' hold viewers past 3 s?",
      risk_notes="The FIFA wording (double movements, darting into space to get away from a marker; finding ways to lose the marker) is paraphrased, not quoted as a rule. No result shown after receiving.",
      key=["A10", "B6", "A4"],
      research=[
        "FIFA Training Centre, sesión 11-3 (fuente 1): movimientos sutiles del cuerpo, dobles movimientos y arrancadas al espacio para separarse del marcador; en zonas centrales, engaños para confundir al defensor y abrir espacio para el toque.",
        "FIFA Training Centre, sesión 3-05-5b (fuente 2): ante marcaje individual, el jugador sin balón debe buscar maneras de soltarse de su marca y ofrecer línea de pase; cambios de dirección repentinos para engañar al defensor.",
        "Deducción didáctica: el defensor reacciona al primer movimiento; el segundo, en dirección contraria, crea la separación. No se da ninguna cifra.",
      ],
      sources=[("FIFA Training Centre — Finishing exercise: Feinting and finishing (11-3)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/11finishing-exercise-feinting-and-finishing.php", "Double movements and darting into space to get away from a marker."),
               ("FIFA Training Centre — 4v4 small-sided game: Winning your individual battles (3-05-5b)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/4v4-small-sided-game-winning-your-individual-battles.php", "Find ways to lose the marker and offer passing options; sudden directional changes to deceive defenders.")],
      assumptions=["Ejemplo simulado: tú eres A10 (azul), mediapunta con marca individual. Tu central A4 tiene el balón."],
      glossary=[("marker", "marca / marcador"), ("double movement", "doble movimiento / amague"), ("dart", "arrancar / salir rápido"), ("get free", "soltarse / desmarcarse")],
      vo_notes_en=["S5: rhythm 'away... then back'."], vo_notes_es=["S5: ritmo 'te alejas... y vuelves'."],
      handoff=["Chip 'TÚ'/'YOU' fijo sobre A10.", "S3: A10 viene recto al balón con B6 pegado; recibe con contacto inminente; congelar antes del choque.",
               "S5: A10 se aleja hacia el arco rival (B6 lo sigue), cambia de dirección y vuelve al espacio; huella del recorrido en forma de V. Congelar al recibir libre."],
      qa=["S5: B6 follows the first move before A10 changes direction", "S5 freeze: clear gap between A10 and B6 on the reception", "No contact or foul shown"],
      pub={"en": dict(titles=["Marked tight? Fake, then go", "How to lose your marker in one move"],
                      desc="Come straight to the ball and your marker comes with you. Take him away first: he follows. Then dart back into the space he just left, and you receive free.",
                      cover="MARKED TIGHT? / *fake, then go*", tags=["#football", "#soccer", "#1v1", "#footballskills", "#soccertips", "#footballiq"]),
           "es": dict(titles=["¿Te marcan encima? Amaga y sal", "Cómo soltar a tu marca con un solo movimiento"],
                      desc="Si vas directo al balón, tu marca viene contigo. Primero llévatelo lejos: te sigue. Luego vuelve rápido al espacio que acaba de dejar, y recibes libre.",
                      cover="¿TE MARCAN ENCIMA? / *amaga y sal*", tags=["#fútbol", "#1contra1", "#desmarque", "#consejosdefútbol", "#futbolamateur", "#inteligenciatáctica"])},
      social={"en": dict(ig="You're marked tight. So how do you get free? 🌀\n\n🔴 Come straight to the ball → he comes with you → you receive under pressure\n🟢 Go away first → he follows → dart back into the space he left → free\n\nFake, then go.",
                         tt="Marked tight? 🌀 Fake, then go.", yt="Marked tight? Fake, then go ⚽",
                         pin="What's your move to lose a marker? 👇"),
              "es": dict(ig="Te marcan encima. ¿Cómo te sueltas? 🌀\n\n🔴 Vas directo al balón → viene contigo → recibes presionado\n🟢 Primero te alejas → te sigue → vuelves rápido al espacio que dejó → libre\n\nAmaga y sal.",
                         tt="¿Te marcan encima? 🌀 Amaga y sal.", yt="¿Te marcan encima? Amaga y sal ⚽",
                         pin="¿Cuál es tu movimiento para soltar la marca? 👇")})
    p = E.p
    p("A4", "A", "Your centre-back (ON THE BALL)", "Tu central (CON BALÓN)", 35, 50); p("A10", "A", "YOU (marked)", "TÚ (con marca)", 62, 48)
    p("A6", "A", "Your midfielder", "Tu volante", 45, 30); p("A9", "A", "Your striker", "Tu delantero", 80, 50); p("A5", "A", "Your centre-back", "Tu central", 35, 72)
    p("B6", "B", "Their midfielder (YOUR MARKER)", "Su volante (TU MARCA)", 64.5, 49); p("B9", "B", "Their forward", "Su delantero", 48, 52)
    p("B8", "B", "Their midfielder", "Su volante", 58, 30); p("B4", "B", "Their centre-back", "Su central", 84, 46); p("B5", "B", "Their centre-back", "Su central", 84, 62)
    E.setup(holder="A4", ball=(35.6, 50), cam_target=(56, 48), fov=54, cam_desc="High behind your team, ~20 m behind target, 24 m high, looking toward +x; frame x 30-88")
    E.scene("Hook: marked tight", 3.5, ("GET FREE?", "¿SOLTARTE?"), ("You're marked tight. So how do you get free?", "Te marcan encima. ¿Cómo te sueltas?"),
            [hl(0.2, "A10", 3.3)], [o(0.0, 3.5, "player_tag_you", "YOU", "TÚ", "A10"), o(0.6, 3.5, "label_chip_orange", "GLUED TO YOU", "PEGADO A TI", "B6")],
            move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: man-marked", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Your centre-back has it. Your marker is glued to you.", "Tu central tiene el balón. Tu marca está pegada a ti."),
            [hl(0.3, "B6", 3.5)], [o(0.0, 4.0, "player_tag_you", "YOU", "TÚ", "A10"), o(0.6, 4.0, "tether_line_orange", "", "", "B6->A10")])
    E.scene("A · Straight to the ball", 7.0, ("A · STRAIGHT", "A · DIRECTO"),
            ("You come straight to the ball. He comes with you, and you receive under pressure.", "Vas directo al balón. Él viene contigo, y recibes presionado."),
            [mv(0.2, "A10", (52, 48), 1.4, "come_short"), mv(0.3, "B6", (54, 48.5), 1.4, "track"),
             ball(1.6, "A4", "pass_ground", "A10", 0.7), freeze_at(2.4, 4.6, "Freeze before contact: B6 on A10's back.")],
            [o(0.0, 7.0, "player_tag_you", "YOU", "TÚ", "A10"), o(1.6, 2.3, "pass_line_solid_white", "", "", "A4->A10"), o(2.4, 7.0, "red_x_icon_and_ring", "UNDER PRESSURE", "PRESIONADO", "A10")],
            transition="rewind_effect", sfx=[(1.6, "pass"), (2.4, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Away, then back", 8.0, ("B · FAKE, THEN GO", "B · AMAGA Y SAL"),
            ("Now go away first. He follows. Then you dart back into the space he left.", "Ahora primero aléjate. Él te sigue. Luego vuelves rápido al espacio que dejó."),
            [mv(0.2, "A10", (68, 44), 0.8, "fake_away"), mv(0.4, "B6", (69, 46), 0.9, "track"),
             mv(1.0, "A10", (58, 50), 1.3, "dart_back_short"), mv(1.4, "B6", (64, 49), 1.2, "late_recover"),
             ball(1.9, "A4", "pass_ground", "A10", 0.8), freeze_at(2.8, 5.2, "Freeze: A10 receives with a clear gap to B6.")],
            [o(0.0, 8.0, "player_tag_you", "YOU", "TÚ", "A10"), o(0.2, 2.3, "run_trail_v_shape_blue", "", "", "A10 path"),
             o(1.9, 2.7, "pass_line_solid_white", "", "", "A4->A10"), o(2.8, 8.0, "label_chip_green_check", "FREE", "LIBRE", "A10")],
            transition="flash_to_freeze", sfx=[(1.0, "sneaker cut"), (1.9, "pass"), (2.8, "freeze click")])
    E.still("Why: he reacts to move one", 6.0, ("WHY", "POR QUÉ"),
            ("He reacts to your first move. The second move is yours, and you're free.", "Él reacciona a tu primer movimiento. El segundo es tuyo, y quedas libre."),
            of=5, at=2.7, events=[hl(0.2, "B6", 5.5)],
            overlays=[o(0.0, 6.0, "player_tag_you", "YOU", "TÚ", "A10"), o(0.4, 6.0, "distance_bar_green", "YOUR SPACE", "TU ESPACIO", "A10->B6"),
                      o(1.6, 6.0, "source_chip_small", "FIFA Training Centre", "FIFA Training Centre", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Fake, then go. How do you lose your marker?", "Amaga y sal. ¿Cómo sueltas a tu marca?"),
           ("FAKE, THEN GO", "AMAGA Y SAL"), [("Take him away first", "Primero llévatelo lejos"), ("Then dart into the space", "Luego entra al espacio")],
           ("How do you lose your marker?", "¿Cómo sueltas a tu marca?"))
    return E
