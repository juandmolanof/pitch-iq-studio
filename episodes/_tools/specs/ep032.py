"""EP032 · football · Wide 1v1: Take What He Gives You (2027-W03). Offensive 1v1, second person. Replaces 'Attack the Near Post' (Juan, 2026-12-27: one offensive 1v1 per week)."""
from epkit import *
TEAMS = [{"id": "A", "name_en": "Your team", "name_es": "Tu equipo", "kit_primary": "#2F6BFF", "kit_secondary": "#FFFFFF", "attack_direction": "+x"},
         {"id": "B", "name_en": "Opponent", "name_es": "Rival", "kit_primary": "#FF7A1A", "kit_secondary": "#1A1A1A", "attack_direction": "-x"}]

def build():
    E = Ep("EP032", "football", "2027-W03", "2027-01-20", teams=TEAMS,
      title=("Wide 1v1: Take What He Gives You", "1 contra 1 por la banda: toma lo que te da"),
      brand=("PITCH IQ · 1V1", "PITCH IQ · 1V1"),
      hook=("One v one on the wing. Outside or inside?", "Uno contra uno por la banda. ¿Por fuera o por dentro?"),
      cta=("Outside or inside?", "¿Por fuera o por dentro?"),
      objective=("In a wide 1v1, read where the defender stands and attack the side he leaves open; drive inside toward goal when he blocks the outside",
                 "En el 1 contra 1 por la banda, leer dónde se para el defensor y atacar el lado que deja libre; entrar hacia el arco cuando cierra afuera"),
      problem="The winger always goes down the line, straight into the full-back who is already standing on his outside.",
      solution="Read the full-back's position: he blocks the outside, so drive inside toward goal for a shot or a pass. If he blocks inside, go outside or combine.",
      takeaway="Take the side he leaves open: he blocks outside, you go inside.",
      fmt="error / rewind / solution", category="offensive 1v1 / wide play", difficulty="beginner", score=4.4,
      hypothesis="Growth test: classic wide 1v1 decision in second person. Debate CTA 'outside or inside?' to drive comments.",
      risk_notes="FIFA coaching point paraphrased: drive inside toward goal if the pressure leaves space inside; adapt if the 1v1 does not offer it. Going outside is not 'wrong' in general: the error is ignoring where he stands.",
      key=["A7", "B2", "B4"],
      research=[
        "FIFA Training Centre, sesión 14-3 (fuente 1): el atacante debe identificar cuándo conducir hacia dentro y hacia el arco si la presión defensiva deja espacio por dentro; priorizar conducir hacia dentro y hacia el arco, y adaptarse rápido si el 1 contra 1 no ofrece el resultado buscado (por ejemplo, combinar).",
        "FIFA Training Centre, sesión 06-5 (fuente 2): usar distintos controles orientados y fintas para superar al defensor.",
        "No se da ningún porcentaje de éxito de una opción frente a la otra.",
      ],
      sources=[("FIFA Training Centre — Attack v. defence: Outplaying defenders in wide channels (14-3)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/attack-v-defence-outplaying-defenders-in-wide-channels.php", "Drive the ball inside and towards goal if the defensive pressure allows space inside; adapt if the 1v1 does not offer it."),
               ("FIFA Training Centre — Finishing: Dribbling past the defender and scoring (06-5)", "https://www.fifatrainingcentre.com/en/practice/talent-coach-programme/create-and-finish/finishing-dribbling-past-the-defender-and-scoring.php", "Different types of directional controls and feints to beat the defender.")],
      assumptions=["Ejemplo simulado: tú eres A7 (azul), extremo derecho con balón frente a su lateral B2."],
      glossary=[("full-back", "lateral"), ("drive inside", "conducir hacia dentro / encarar hacia el centro"), ("down the line", "por la línea / por fuera"), ("combine", "combinar / tirar una pared")],
      vo_notes_en=["S2: 'Look at his feet' slow and clear."], vo_notes_es=["S2: 'Mírale los pies' despacio y claro."],
      handoff=["Chip 'TÚ'/'YOU' fijo sobre A7.", "S2: resaltar en el césped el lado libre (verde translúcido, por dentro) y el lado cerrado (naranja, por fuera).",
               "S3: A7 conduce por fuera, B2 lo acompaña hacia el córner; congelar antes del choque. S5: A7 conduce por dentro hacia el arco; congelar con línea de tiro abierta, sin disparo."],
      qa=["S2: B2 clearly stands on A7's outside", "S5 freeze: A7 inside with an open shooting lane, no shot taken", "No contact or foul shown"],
      pub={"en": dict(titles=["Wide 1v1: outside or inside?", "Take the side the full-back gives you"],
                      desc="In a 1v1 on the wing, look at where the full-back stands. If he blocks the outside, drive inside toward goal: that's where the shot and the pass are. If he blocks inside, go outside or combine.",
                      cover="OUTSIDE OR INSIDE? / *read his feet*", tags=["#football", "#soccer", "#1v1", "#winger", "#footballskills", "#footballiq"]),
           "es": dict(titles=["1 contra 1 por la banda: ¿por fuera o por dentro?", "Toma el lado que te deja el lateral"],
                      desc="En el 1 contra 1 por la banda, mira dónde se para el lateral. Si te cierra afuera, conduce por dentro hacia el arco: ahí están el tiro y el pase. Si te cierra adentro, ve por fuera o combina.",
                      cover="¿POR FUERA O POR DENTRO? / *mírale los pies*", tags=["#fútbol", "#1contra1", "#extremo", "#consejosdefútbol", "#futbolamateur", "#inteligenciatáctica"])},
      social={"en": dict(ig="One v one on the wing. Outside or inside? ⚡\n\n🔴 Always down the line → straight into him → toward the corner\n🟢 He blocks the outside → drive inside → shot or pass toward goal\n\nTake what he gives you.",
                         tt="Wide 1v1 ⚡ Outside or inside? Read his feet.", yt="Wide 1v1: outside or inside? ⚽",
                         pin="Wingers: outside or inside, what's your favourite? 👇"),
              "es": dict(ig="Uno contra uno por la banda. ¿Por fuera o por dentro? ⚡\n\n🔴 Siempre por la línea → directo hacia él → hacia el córner\n🟢 Te cierra afuera → conduce por dentro → tiro o pase hacia el arco\n\nToma lo que te da.",
                         tt="1 contra 1 por la banda ⚡ ¿Por fuera o por dentro? Mírale los pies.", yt="1 contra 1 por la banda: ¿por fuera o por dentro? ⚽",
                         pin="Extremos: ¿por fuera o por dentro, cuál es su favorito? 👇")})
    p = E.p
    p("A7", "A", "YOU (right winger, on the ball)", "TÚ (extremo derecho, con balón)", 74, 82); p("A9", "A", "Your striker", "Tu delantero", 88, 50)
    p("A8", "A", "Your midfielder", "Tu volante", 64, 62); p("A2", "A", "Your right-back", "Tu lateral derecho", 60, 90)
    p("B2", "B", "Their full-back (ON YOU)", "Su lateral (SOBRE TI)", 80, 86); p("B4", "B", "Their centre-back", "Su central", 88, 56)
    p("B5", "B", "Their centre-back", "Su central", 90, 42); p("B6", "B", "Their midfielder", "Su volante", 76, 60)
    E.setup(holder="A7", ball=(74.6, 81.5), cam_target=(80, 72), fov=50, cam_desc="High behind your team on the right side, ~18 m behind target, 22 m high, looking toward +x; frame x 58-100, y 40-100")
    E.scene("Hook: outside or inside", 3.5, ("1 V 1", "1 CONTRA 1"), ("One v one on the wing. Outside or inside?", "Uno contra uno por la banda. ¿Por fuera o por dentro?"),
            [hl(0.2, "A7", 3.3)], [o(0.0, 3.5, "player_tag_you", "YOU", "TÚ", "A7"), o(0.6, 3.5, "two_arrow_icon_question", "OUT? IN?", "¿AFUERA? ¿ADENTRO?", "A7")],
            move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: where he stands", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Look at his feet: he's standing on your outside.", "Mírale los pies: está parado por tu lado de afuera."),
            [hl(0.3, "B2", 3.5)], [o(0.0, 4.0, "player_tag_you", "YOU", "TÚ", "A7"), o(0.6, 4.0, "ground_zone_orange_translucent", "CLOSED", "CERRADO", "polygon:(78,84)(92,84)(92,98)(78,98)"),
                                   o(0.9, 4.0, "ground_zone_green_translucent", "OPEN", "LIBRE", "polygon:(78,66)(90,66)(90,80)(78,80)")])
    E.scene("A · Down the line anyway", 7.0, ("A · OUTSIDE", "A · POR FUERA"),
            ("You go outside anyway. Straight into him, and toward the corner.", "Igual vas por fuera. Directo hacia él, y hacia el córner."),
            [mv(0.3, "A7", (84, 92), 1.6, "dribble_down_line"), mv(0.3, "B2", (85, 92), 1.2, "jockey_outside"),
             freeze_at(2.0, 5.0, "Freeze before contact: A7 pushed toward the corner flag.")],
            [o(0.0, 7.0, "player_tag_you", "YOU", "TÚ", "A7"), o(2.0, 7.0, "red_x_icon_and_ring", "PUSHED WIDE", "CONTRA LA LÍNEA", "A7")],
            transition="rewind_effect", sfx=[(0.3, "dribble touches"), (2.0, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Inside, toward goal", 8.0, ("B · INSIDE", "B · POR DENTRO"),
            ("Now you take what he gives you: inside, toward goal.", "Ahora tomas lo que te da: por dentro, hacia el arco."),
            [mv(0.4, "A7", (84, 70), 1.5, "drive_inside"), mv(0.6, "B2", (84, 78), 1.2, "turn_and_recover"), mv(0.6, "B4", (88, 62), 1.2, "step_across"),
             freeze_at(2.0, 6.0, "Freeze: A7 inside with an open shooting lane and A9 available.")],
            [o(0.0, 8.0, "player_tag_you", "YOU", "TÚ", "A7"), o(0.4, 1.9, "arrow_blue_dribble", "", "", "A7 path"),
             o(2.0, 8.0, "shot_lane_green", "SHOT OR PASS", "TIRO O PASE", "A7->goal")],
            transition="flash_to_freeze", sfx=[(0.4, "dribble touches"), (2.0, "freeze click")])
    E.still("Why: he closed one side", 6.0, ("WHY", "POR QUÉ"),
            ("He closed the outside, so the inside is open. Inside means a shot or a pass.", "Cerró el lado de afuera, así que el de adentro está libre. Por dentro hay tiro o pase."),
            of=5, at=1.9, events=[hl(0.2, "A7", 5.5)],
            overlays=[o(0.0, 6.0, "player_tag_you", "YOU", "TÚ", "A7"), o(0.4, 6.0, "shot_lane_green", "", "", "A7->goal"), o(0.8, 6.0, "pass_option_dashed_white", "", "", "A7->A9"),
                      o(1.6, 6.0, "source_chip_small", "FIFA Training Centre", "FIFA Training Centre", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Take the side he leaves open. Outside or inside?", "Toma el lado que te deja libre. ¿Por fuera o por dentro?"),
           ("TAKE WHAT HE GIVES", "TOMA LO QUE TE DA"), [("He blocks outside? Go inside", "¿Cierra afuera? Ve por dentro"), ("He blocks inside? Outside or combine", "¿Cierra adentro? Por fuera o combina")],
           ("Outside or inside?", "¿Por fuera o por dentro?"))
    return E
