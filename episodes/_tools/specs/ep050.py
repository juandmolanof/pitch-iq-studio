"""EP050 · football · Blind-Side Run (2027-W06). Offensive 1v1, second person. Replaces 'Nobody Pressing You? Carry It' (Juan, 2026-12-27: one offensive 1v1 per week)."""
from epkit import *
TEAMS = [{"id": "A", "name_en": "Your team", "name_es": "Tu equipo", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "B", "name_en": "Opponent", "name_es": "Rival", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]

def build():
    E = Ep("EP050", "football", "2027-W06", "2027-02-10", teams=TEAMS,
      title=("The Blind-Side Run", "La carrera a la espalda"),
      brand=("PITCH IQ · 1V1", "PITCH IQ · 1V1"),
      hook=("Want to get behind him? Go where he can't see you.", "¿Quieres ganarle la espalda? Ve donde no te ve."),
      cta=("Do you ask for it in front or behind?", "¿La pides delante o a la espalda?"),
      objective=("Beat your marker off the ball: when he watches the ball, run around his blind side into the space behind him, starting level to stay onside",
                 "Ganarle a tu marca sin balón: cuando mira el balón, corre por su lado ciego al espacio de su espalda, saliendo en línea para no quedar en fuera de juego"),
      problem="The striker comes in front of the defender, inside his vision; the defender sees him and steps in to cut the pass out.",
      solution="Wait until the defender watches the ball, then run around his back (blind side) into the space behind him; start level with him so you are onside when the pass is played.",
      takeaway="Run where he can't see you, and start level to stay onside.",
      fmt="error / rewind / solution", category="offensive 1v1 / movement off the ball", difficulty="intermediate", score=4.4,
      hypothesis="Growth test: off-the-ball 1v1 in second person with a 'he can't see you' hook. Pairs with the offside rule from EP025.",
      risk_notes="FIFA coaching point paraphrased (outside the marker's vision → blind-side run to attack the space behind the defender). Offside: A9 is level with the second-last defender when the pass is played (Law 11); clear, not marginal.",
      key=["A9", "B5", "A10"],
      research=[
        "FIFA Training Centre, sesión 3-05-5b (fuente 1): los jugadores sin balón deben reconocer cuándo están fuera de la visión de su marca para hacer carreras por el lado ciego y atacar el espacio a la espalda del defensor.",
        "IFAB Regla 11 (fuente 2): la posición de fuera de juego se juzga cuando un compañero juega o toca el balón; estar a la altura del penúltimo adversario no es fuera de juego.",
        "En S5, A9 está a la altura de B5 (penúltimo defensor, con el arquero como último) en el momento del pase; lo verifica el QA.",
      ],
      sources=[("FIFA Training Centre — 4v4 small-sided game: Winning your individual battles (3-05-5b)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/4v4-small-sided-game-winning-your-individual-battles.php", "Outside the marker's vision → blind-side runs to attack the space behind the defender."),
               ("IFAB — Law 11: Offside", "https://www.theifab.com/laws/latest/offside/", "Offside position judged when the ball is played by a team-mate; level is not offside.")],
      assumptions=["Ejemplo simulado: tú eres A9 (azul), delantero marcado por B5; A10 conduce el balón. B5 y B4 forman la última línea con el arquero detrás."],
      glossary=[("blind side", "lado ciego / a la espalda"), ("marker", "marca"), ("onside", "habilitado"), ("in behind", "a la espalda de la defensa")],
      vo_notes_en=["S5: 'while he watches the ball' slower."], vo_notes_es=["S5: 'mientras él mira el balón' más despacio."],
      handoff=["Chip 'TÚ'/'YOU' fijo sobre A9. Cono de visión de B5 (naranja translúcido) en S2, S3 y S5.",
               "S3: A9 entra en el cono de visión de B5; B5 se adelanta y corta el pase; congelar en el corte sin desenlace.",
               "S5: B5 mira el balón; A9 rodea su espalda por fuera del cono y arranca al espacio. Línea de fuera de juego punteada blanca en el instante del pase: A9 a la altura de B5. Congelar al recibir, sin tiro."],
      qa=["S5: A9 level with B5 (second-last defender) at the moment of the pass", "S5: A9's run stays outside B5's vision cone until the pass", "No shot or goal shown"],
      pub={"en": dict(titles=["The blind-side run: go where he can't see you", "How strikers get in behind"],
                      desc="Come in front of your defender and he sees you and cuts it out. Wait until he watches the ball, then run around his back into the space behind him. Start level with him so you stay onside.",
                      cover="HE CAN'T SEE YOU / *run behind him*", tags=["#football", "#soccer", "#1v1", "#striker", "#footballtactics", "#footballiq"]),
           "es": dict(titles=["La carrera a la espalda: ve donde no te ve", "Cómo los delanteros le ganan la espalda a la defensa"],
                      desc="Si te pones delante de tu defensor, te ve y corta el pase. Espera a que mire el balón y corre por su espalda al espacio que hay detrás. Sal en línea con él para no quedar en fuera de juego.",
                      cover="NO TE VE / *ve a su espalda*", tags=["#fútbol", "#1contra1", "#delantero", "#desmarque", "#futbolamateur", "#inteligenciatáctica"])},
      social={"en": dict(ig="Want to get behind him? Go where he can't see you. 👁️\n\n🔴 Come in front of him → he sees you → he cuts it out\n🟢 He watches the ball → you run around his back → in behind, onside\n\nHe can't mark what he can't see.",
                         tt="He can't see you 👁️ The blind-side run.", yt="The blind-side run: go where he can't see you ⚽",
                         pin="Strikers: in front or behind, where do you ask for it? 👇"),
              "es": dict(ig="¿Quieres ganarle la espalda? Ve donde no te ve. 👁️\n\n🔴 Te pones delante → te ve → corta el pase\n🟢 Él mira el balón → corres por su espalda → detrás de la defensa, habilitado\n\nNo puede marcar lo que no ve.",
                         tt="No te ve 👁️ La carrera a la espalda.", yt="La carrera a la espalda: ve donde no te ve ⚽",
                         pin="Delanteros: ¿delante o a la espalda, dónde la piden? 👇")})
    p = E.p
    p("A10", "A", "Your attacking midfielder (ON THE BALL)", "Tu mediapunta (CON BALÓN)", 65, 40); p("A9", "A", "YOU (striker)", "TÚ (delantero)", 82, 58)
    p("A7", "A", "Your winger", "Tu extremo", 80, 88); p("A8", "A", "Your midfielder", "Tu volante", 58, 60)
    p("B5", "B", "Their centre-back (YOUR MARKER)", "Su central (TU MARCA)", 84, 55); p("B4", "B", "Their centre-back", "Su central", 84, 38)
    p("B2", "B", "Their full-back", "Su lateral", 82, 78); p("B6", "B", "Their midfielder", "Su volante", 70, 48); p("B1", "B", "Their goalkeeper", "Su arquero", 98, 50)
    E.setup(holder="A10", ball=(65.6, 40.5), cam_target=(82, 52), fov=52, cam_desc="High behind your team, ~18 m behind target, 22 m high, looking toward +x; frame x 58-100")
    E.scene("Hook: where he can't see", 3.5, ("IN BEHIND?", "¿A LA ESPALDA?"), ("Want to get behind him? Go where he can't see you.", "¿Quieres ganarle la espalda? Ve donde no te ve."),
            [hl(0.2, "A9", 3.3)], [o(0.0, 3.5, "player_tag_you", "YOU", "TÚ", "A9"), o(0.6, 3.5, "vision_cone_orange", "", "", "B5")],
            move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: he watches the ball", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("He's watching the ball. You're behind his shoulder.", "Él mira el balón. Tú estás detrás de su hombro."),
            [hl(0.3, "B5", 3.5)], [o(0.0, 4.0, "player_tag_you", "YOU", "TÚ", "A9"), o(0.3, 4.0, "vision_cone_orange", "HE SEES", "LO QUE VE", "B5")])
    E.scene("A · In front of him", 7.0, ("A · IN FRONT", "A · DELANTE"),
            ("You come in front of him. He sees you, and steps in to cut it out.", "Te pones delante de él. Te ve, y se adelanta para cortar."),
            [mv(0.2, "A9", (77, 52), 0.9, "come_to_ball"), ball(0.9, "A10", "pass_ground", "A9", 0.7),
             mv(0.8, "B5", (78.5, 51), 0.8, "step_in_to_intercept"), freeze_at(1.6, 5.4, "Freeze as B5 reaches the passing lane, before the touch.")],
            [o(0.0, 7.0, "player_tag_you", "YOU", "TÚ", "A9"), o(0.0, 1.6, "vision_cone_orange", "", "", "B5"), o(0.9, 1.6, "pass_line_solid_white", "", "", "A10->A9"),
             o(1.6, 7.0, "red_x_icon_and_ring", "HE SEES YOU", "TE VE", "A9")],
            transition="rewind_effect", sfx=[(0.9, "pass"), (1.6, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Around his back", 8.0, ("B · BLIND SIDE", "B · LADO CIEGO"),
            ("Now, while he watches the ball, you run around his back, starting level with him.", "Ahora, mientras él mira el balón, corres por su espalda, saliendo en línea con él."),
            [mv(0.2, "A9", (83, 63), 0.8, "drift_blind_side"), mv(1.0, "A9", (93, 50), 1.5, "blind_side_run_in_behind"),
             ball(1.1, "A10", "pass_ground", "A9", 1.2, notes="Pass played with A9 just behind B5 (x ≈ 83.7 vs 84): onside."), mv(1.5, "B5", (88, 53), 0.9, "late_turn"),
             freeze_at(2.6, 5.4, "Freeze on the reception in behind, no shot.")],
            [o(0.0, 8.0, "player_tag_you", "YOU", "TÚ", "A9"), o(0.0, 1.5, "vision_cone_orange", "", "", "B5"), o(1.0, 1.6, "offside_line_dashed_white", "ONSIDE", "HABILITADO", "x=84"),
             o(1.1, 2.3, "pass_line_solid_white", "", "", "A10->A9"), o(2.6, 8.0, "label_chip_green_check", "IN BEHIND", "A SU ESPALDA", "A9")],
            transition="flash_to_freeze", sfx=[(1.0, "sneaker burst"), (1.1, "through pass"), (2.6, "freeze click")])
    E.still("Why: he can't see you", 6.0, ("WHY", "POR QUÉ"),
            ("He can't mark what he can't see. Start level, so you stay onside.", "No puede marcar lo que no ve. Sal en línea con él, para no quedar en fuera de juego."),
            of=5, at=1.1, events=[hl(0.2, "B5", 5.5)],
            overlays=[o(0.0, 6.0, "player_tag_you", "YOU", "TÚ", "A9"), o(0.2, 6.0, "vision_cone_orange", "", "", "B5"), o(0.6, 6.0, "offside_line_dashed_white", "LEVEL = ONSIDE", "EN LÍNEA = HABILITADO", "x=84"),
                      o(1.6, 6.0, "source_chip_small", "FIFA TC · IFAB Law 11", "FIFA TC · Regla 11 IFAB", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Run where he can't see you. Do you ask for it in front or behind?", "Corre donde no te ve. ¿La pides delante o a la espalda?"),
           ("BLIND-SIDE RUN", "CARRERA A LA ESPALDA"), [("Wait until he watches the ball", "Espera a que mire el balón"), ("Run behind his back, onside", "Corre a su espalda, habilitado")],
           ("Do you ask for it in front or behind?", "¿La pides delante o a la espalda?"))
    return E
