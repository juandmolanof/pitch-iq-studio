"""EP045 · football · The Inverted Full-Back (2027-W05)."""
from epkit import *

def build():
    E = Ep("EP045", "football", "2027-W05", "2027-02-05",
      title=("The Inverted Full-Back: Why He Steps Inside", "El lateral por dentro: por qué se mete al medio"),
      brand=("PITCH IQ · INVERTED FULL-BACK", "PITCH IQ · LATERAL POR DENTRO"),
      hook=("A full-back in midfield? He's lost. Or is he?", "¿Un lateral en el medio? Está perdido. ¿O no?"),
      cta=("Full-back: wide or inside in build-up?", "Lateral: ¿abierto o por dentro en la salida?"),
      objective=("In build-up, the full-back steps into midfield beside the holding midfielder to create a central overload", "En la salida, el lateral se mete al medio junto al volante de contención para crear superioridad por dentro"),
      problem="The full-back stays wide; the holding midfielder is alone against two pressing players and the pass into him is cut.",
      solution="The full-back steps inside next to the holding midfielder; the two pressers can't mark both, so one of them is free to receive.",
      takeaway="Step inside: two against two in the middle beats one against two.",
      fmt="error / rewind / solution", category="build-up / roles", difficulty="intermediate", score=4.2,
      hypothesis="Modern-role explainer: does 'he's lost... or is he?' framing work for viewers who know the term from TV?",
      risk_notes="Real players or coaches are not named. Inverting leaves the flank to the winger; mentioned in the still. No turnover consequence beyond the freeze.",
      key=["A2", "A6", "A4", "D9", "D10"],
      research=[
        "Coaches' Voice (fuente 1): los laterales que se meten por dentro cuando su equipo tiene el balón se llaman 'invertidos'; añaden presencia en el centro y pueden dar superioridad numérica en el mediocampo. En la transición defensiva vuelven a la línea.",
        "Mark Caron, Decoding Soccer (fuente 2): cuando el lateral se mete como pivote junto al volante, crea superioridad central.",
      ],
      sources=[("Coaches' Voice — Inverted full-backs: football tactics explained", "https://learning.coachesvoice.com/cv/inverted-full-backs-guardiola-cancelo-trent-alexander-arnold-lahm-football-tactics/", "Full-backs moving inside add central presence and a numerical overload."),
               ("Decoding Soccer (Mark Caron) — Inverted fullback training session", "https://decoding-soccer.medium.com/inverted-fullback-training-session-391b272b2446", "Inverting into midfield beside the holding midfielder creates a central overload.")],
      assumptions=["Salida desde atrás en campo propio; ataque hacia +x."],
      glossary=[("inverted full-back", "lateral invertido / lateral por dentro"), ("overload", "superioridad numérica"), ("build-up", "salida / construcción"), ("pivot", "pivote / volante de contención")],
      vo_notes_en=["S1 playful doubt."], vo_notes_es=["S1 duda juguetona."],
      handoff=["S3: A2 abierto en la banda; A6 solo contra D9 y D10; el pase a A6 lo corta D10. Congelar.",
               "S5: A2 se mete junto a A6; D10 se queda con A6; A4 juega a A2, libre y de frente. Congelar en la recepción.",
               "Chip '1 v 2' en S3 y '2 v 2' en S5."],
      qa=["Same start in A and B", "S5: A2 receives facing forward, unmarked", "No goal or turnover consequence shown"],
      pub={"en": dict(titles=["The inverted full-back: why he steps inside", "A full-back in midfield? He's lost... or is he?"],
                      desc="If the full-back stays wide, the holding midfielder is alone against two pressers. Step inside next to him: the two can't mark both, and one of you is free to receive facing forward.",
                      cover="LOST? / *on purpose*", tags=["#football", "#soccer", "#footballtactics", "#invertedfullback", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["El lateral por dentro: por qué se mete al medio", "¿Un lateral en el medio? Perdido... ¿o no?"],
                      desc="Si el lateral se queda abierto, el volante queda solo contra dos que presionan. Si se mete a su lado, los dos rivales no pueden marcar a ambos, y uno queda libre para recibir de frente.",
                      cover="¿PERDIDO? / *a propósito*", tags=["#fútbol", "#tácticadefútbol", "#lateral", "#salidajugando", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="A full-back in midfield? He's lost. Or is he? 🔄\n\n🔴 Full-back stays wide → holding mid alone v 2 → pass cut\n🟢 Full-back steps inside → 2 v 2 in the middle → one of them is free\n\nStep inside to win the middle.",
                         tt="Full-back in midfield? 🔄 On purpose.", yt="The inverted full-back: why he steps inside ⚽",
                         pin="Full-back: wide or inside in build-up? 👇"),
              "es": dict(ig="¿Un lateral en el medio? Está perdido. ¿O no? 🔄\n\n🔴 Lateral abierto → volante solo contra 2 → pase cortado\n🟢 Lateral por dentro → 2 contra 2 en el medio → uno queda libre\n\nMeterse al medio para ganar el medio.",
                         tt="¿Lateral en el medio? 🔄 A propósito.", yt="El lateral por dentro: por qué se mete al medio ⚽",
                         pin="Lateral: ¿abierto o por dentro en la salida? 👇")})
    p = E.p
    p("A4", "A", "Centre-back (ON THE BALL)", "Central (CON BALÓN)", 22, 40); p("A5", "A", "Centre-back", "Central", 22, 62)
    p("A6", "A", "Holding midfielder", "Volante de contención", 36, 52); p("A2", "A", "Right-back (THE INVERTED FULL-BACK)", "Lateral derecho (EL QUE SE METE)", 35, 90)
    p("A7", "A", "Right winger", "Extremo derecho", 55, 94); p("D9", "D", "Pressing forward", "Delantero que presiona", 40, 48)
    p("D10", "D", "Pressing midfielder", "Volante que presiona", 42, 58); p("D11", "D", "Wide midfielder", "Volante por fuera", 44, 84)
    E.setup(holder="A4", ball=(22.6, 40), cam_target=(34, 60), fov=58, cam_desc="High behind our centre-backs, ~26 m behind target, 26 m high, looking toward +x")
    E.scene("Hook: lost?", 3.5, ("LOST?", "¿PERDIDO?"), ("A full-back in midfield? He's lost. Or is he?", "¿Un lateral en el medio? Está perdido. ¿O no?"),
            [hl(0.2, "A2", 3.3)], [o(0.6, 3.5, "label_chip_question", "LOST?", "¿PERDIDO?", "A2")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: two pressers", 3.5, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Building from the back. Two of them press the middle.", "Salida desde atrás. Dos rivales presionan el medio."),
            [hl(0.3, "A6", 3.0)], [o(0.4, 3.5, "count_chip_orange", "1 v 2", "1 contra 2", "A6")])
    E.scene("A · Stays wide", 7.0, ("A · WIDE", "A · ABIERTO"), ("He stays wide. The holding midfielder is alone against two, and the pass is cut.", "Se queda abierto. El volante está solo contra dos, y le cortan el pase."),
            [mv(0.6, "D10", (38, 54), 0.8, "close"), mv(0.6, "D9", (37, 49), 0.8, "close"), ball(0.8, "A4", "pass_ground", "D10", 0.7, notes="Cut out by D10."),
             freeze_at(1.6, 5.4, "D10 intercepts.")],
            [o(0.0, 7.0, "count_chip_orange", "1 v 2", "1 contra 2", "A6"), o(1.6, 7.0, "red_x_icon_and_ring", "CUT OUT", "CORTADO", "D10")],
            transition="rewind_effect", sfx=[(0.8, "pass"), (1.6, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Steps inside", 8.0, ("B · INSIDE", "B · POR DENTRO"), ("Now he steps inside next to him. Two against two, they can't mark both, and he's free.", "Ahora se mete a su lado. Dos contra dos, no pueden marcar a ambos, y queda libre."),
            [mv(0.0, "A2", (36, 64), 2.2, "invert"), mv(0.6, "D10", (38, 54), 0.8, "stay_on_A6"), mv(0.6, "D9", (30, 44), 1.3, "press_ball"),
             ball(2.2, "A4", "pass_ground", "A2", 0.8), freeze_at(3.1, 4.9, "A2 receives facing forward.")],
            [o(0.0, 8.0, "count_chip_white", "2 v 2", "2 contra 2", "A2, A6"), o(2.2, 3.0, "pass_line_solid_white", "", "", "A4->A2"),
             o(3.1, 8.0, "label_chip_green_check", "FREE", "LIBRE", "A2")],
            transition="flash_to_freeze", sfx=[(2.2, "pass"), (3.1, "freeze click")])
    E.still("Why: one more in the middle", 6.0, ("WHY", "POR QUÉ"), ("One more in the middle and they can't mark both. The winger keeps the width.", "Uno más en el medio y no pueden marcar a ambos. El extremo mantiene la amplitud."),
            of=5, at=2.2, events=[hl(0.2, "A2", 3.0), hl(3.0, "A7", 2.7)],
            overlays=[o(0.2, 6.0, "count_chip_white", "+1 IN THE MIDDLE", "+1 EN EL MEDIO", "A2"), o(3.0, 6.0, "label_chip_white", "WIDTH", "AMPLITUD", "A7")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Step inside, win the middle. Wide or inside?", "Por dentro ganas el medio. ¿Abierto o por dentro?"),
           ("INVERTED FULL-BACK", "LATERAL POR DENTRO"), [("Step inside next to the six", "Métete junto al volante"), ("Two v two beats one v two", "Dos contra dos gana a uno contra dos")],
           ("Full-back: wide or inside in build-up?", "Lateral: ¿abierto o por dentro en la salida?"))
    return E
