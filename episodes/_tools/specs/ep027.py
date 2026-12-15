"""EP027 · football · Stay Wide to Open the Inside (2027-W02)."""
from epkit import *

def build():
    E = Ep("EP027", "football", "2027-W02", "2027-01-15",
      title=("Stay Wide to Open the Inside", "Quédate abierto para abrir el centro"),
      brand=("PITCH IQ · WIDTH", "PITCH IQ · AMPLITUD"),
      hook=("The winger touches the ball less. And the team creates more. How?", "El extremo toca menos el balón. Y el equipo crea más. ¿Cómo?"),
      cta=("Winger: stay wide or come inside?", "Extremo: ¿te quedas abierto o te metes?"),
      objective=("Hold the width so the opposing full-back is pinned and the channel inside opens for a runner", "Mantener la amplitud para fijar al lateral rival y abrir el carril interior para un compañero"),
      problem="The winger comes inside to ask for the ball; the full-back follows him and the inside space gets crowded.",
      solution="The winger stays on the touchline; the full-back can't leave him, so the gap between full-back and centre-back opens for the midfielder's run.",
      takeaway="Stay wide to pin the full-back; the space appears inside.",
      fmt="error / rewind / solution", category="positioning in possession", difficulty="intermediate", score=4.2,
      hypothesis="Off-the-ball value: does a hook about 'touching the ball less' spark debate in comments?",
      risk_notes="Staying wide is a team choice, not always right (inside forwards exist). CTA asks the viewer's view. No goal shown.",
      key=["A7", "A8", "D2", "D5"],
      research=[
        "Coaches' Voice (fuente 1): la posición abierta de los extremos permite que los interiores avancen y reciban en los carriles interiores (half-spaces).",
        "Footy Eye (fuente 2) describe la misma relación: dos jugadores no pueden ocupar un carril; la ubicación del extremo obliga a decidir al lateral y al central rival.",
        "El video muestra una sola idea: el extremo fija al lateral y el interior ataca el hueco entre lateral y central.",
      ],
      sources=[("Coaches' Voice — The half-spaces: football tactics explained", "https://learning.coachesvoice.com/cv/half-spaces-football-tactics-explained/", "Wingers' wide positions let the eights push into the half-spaces."),
               ("Footy Eye — Half-spaces in soccer", "https://footyeye.com/tactics/half-space", "Two players can't own one lane; the defender has to choose.")],
      assumptions=["Se muestra el sector derecho del ataque."],
      glossary=[("width", "amplitud"), ("pin the full-back", "fijar al lateral"), ("half-space / channel", "carril interior / half-space"), ("touchline", "línea de banda")],
      vo_notes_en=["S1: playful tone."], vo_notes_es=["S1: tono juguetón."],
      handoff=["S3: A7 se mete y D2 lo sigue: tres jugadores en el mismo espacio, zona roja.",
               "S5: A7 pisa la banda (y 94); D2 queda entre A7 y el hueco; A8 entra al hueco D2-D5 y recibe. Congelar sin remate.",
               "A8 en posición legal al salir el pase."],
      qa=["S5: A8 behind D5's line at the pass", "A7 stays on the touchline in S5", "No goal shown"],
      pub={"en": dict(titles=["Stay wide to open the inside", "He touches the ball less, the team creates more"],
                      desc="When the winger comes inside, the full-back follows and the inside gets crowded. When he stays on the touchline, the full-back can't leave him, and the gap between full-back and centre-back opens for a runner.",
                      cover="STAY WIDE / *open the inside*", tags=["#football", "#soccer", "#footballtactics", "#winger", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Quédate abierto para abrir el centro", "Toca menos el balón, el equipo crea más"],
                      desc="Si el extremo se mete, el lateral lo sigue y el centro se llena. Si se queda en la banda, el lateral no puede dejarlo, y el hueco entre lateral y central se abre para un compañero.",
                      cover="QUÉDATE ABIERTO / *abre el centro*", tags=["#fútbol", "#tácticadefútbol", "#extremo", "#amplitud", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="The winger touches the ball less. And the team creates more. How? ↔️\n\n🔴 Winger comes inside → full-back follows → crowded\n🟢 Winger stays on the touchline → full-back pinned → gap opens inside for a runner\n\nWidth creates space you don't use yourself.",
                         tt="Touch it less, create more ↔️ Stay wide.", yt="Stay wide to open the inside ⚽",
                         pin="Wingers: stay wide or come inside? 👇"),
              "es": dict(ig="El extremo toca menos el balón. Y el equipo crea más. ¿Cómo? ↔️\n\n🔴 El extremo se mete → el lateral lo sigue → todo lleno\n🟢 El extremo pisa la banda → lateral fijado → se abre el hueco por dentro\n\nLa amplitud crea espacio para otro.",
                         tt="Toca menos, crea más ↔️ Quédate abierto.", yt="Quédate abierto para abrir el centro ⚽",
                         pin="Extremos: ¿abiertos o por dentro? 👇")})
    p = E.p
    p("A6", "A", "Holding midfielder (ON THE BALL)", "Volante de contención (CON BALÓN)", 55, 55); p("A7", "A", "Right winger", "Extremo derecho", 72, 93)
    p("A8", "A", "Right central midfielder (THE RUNNER)", "Interior derecho (EL QUE ENTRA)", 62, 68); p("A9", "A", "Striker", "Delantero", 78, 50)
    p("D2", "D", "Left-back", "Lateral izquierdo", 74, 85); p("D5", "D", "Centre-back", "Central", 77, 60); p("D4", "D", "Centre-back", "Central", 77, 45)
    p("D8", "D", "Midfielder", "Volante", 64, 60)
    E.setup(holder="A6", ball=(55.6, 55), cam_target=(70, 70), fov=56, cam_desc="High behind the attack on the right side, ~26 m behind target, 24 m high, looking toward +x")
    E.scene("Hook: touch it less", 3.5, ("HOW?", "¿CÓMO?"), ("The winger touches the ball less. The team creates more.", "El extremo toca menos el balón. El equipo crea más."),
            [hl(0.2, "A7", 3.3)], [o(0.6, 3.5, "label_chip_question", "LESS = MORE?", "¿MENOS = MÁS?", "A7")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: winger and full-back", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Their full-back marks your winger. Watch the gap beside him.", "Su lateral marca a tu extremo. Mira el hueco a su lado."),
            [hl(0.3, "D2", 3.5)], [o(0.6, 4.0, "ground_zone_neutral", "THE GAP", "EL HUECO", "polygon:(72,66)(80,66)(80,80)(72,80)")])
    E.scene("A · Comes inside", 7.0, ("A · INSIDE", "A · POR DENTRO"), ("He comes inside to ask for it. The full-back follows, and the space gets crowded.", "Se mete a pedirla. El lateral lo sigue y el espacio se llena."),
            [mv(0.2, "A7", (70, 78), 1.4, "come_inside"), mv(0.3, "D2", (73, 76), 1.4, "follow"), mv(0.6, "A8", (68, 70), 1.0, "run_into_same_space"),
             freeze_at(1.8, 5.2, "Three players in one space.")],
            [o(1.8, 7.0, "ground_zone_red_translucent", "CROWDED", "TODO LLENO", "polygon:(66,66)(76,66)(76,78)(66,78)")],
            transition="rewind_effect", sfx=[(1.8, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Stays wide", 8.0, ("B · STAY WIDE", "B · ABIERTO"), ("Now he stays on the touchline. The full-back can't leave him, so the gap opens inside for the runner.", "Ahora se queda en la banda. El lateral no puede dejarlo, y el hueco se abre para el que entra."),
            [mv(0.0, "A7", (73, 94), 0.6, "hold_width"), mv(0.2, "D2", (74, 87), 0.6, "pinned"),
             mv(0.2, "A8", (75, 74), 1.6, "run_into_channel"), ball(1.2, "A6", "through_pass", "A8", 0.9), freeze_at(2.2, 5.8, "Freeze as A8 receives in the gap, no shot.")],
            [o(0.0, 8.0, "pin_line_blue", "PINNED", "FIJADO", "A7-D2"), o(1.2, 2.1, "pass_line_solid_white", "", "", "A6->A8"),
             o(2.2, 8.0, "label_chip_green_check", "GAP OPEN", "HUECO ABIERTO", "A8")],
            transition="flash_to_freeze", sfx=[(1.2, "pass kick"), (2.2, "freeze click")])
    E.still("Why: one defender, two jobs", 6.0, ("WHY", "POR QUÉ"), ("The full-back can't mark the winger and close the gap. Width makes him choose.", "El lateral no puede marcar al extremo y cerrar el hueco. La amplitud lo obliga a elegir."),
            of=5, at=1.2, events=[hl(0.2, "D2", 5.5)], overlays=[o(0.2, 6.0, "split_arrows_orange", "WINGER OR GAP?", "¿EXTREMO O HUECO?", "D2")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Stay wide, open the inside. Wide or inside: what do you do?", "Abierto, abres el centro. ¿Abierto o por dentro?"),
           ("WIDTH", "AMPLITUD"), [("Stay on the touchline", "Quédate en la banda"), ("The gap appears inside", "El hueco aparece por dentro")],
           ("Winger: stay wide or come inside?", "Extremo: ¿te quedas abierto o te metes?"))
    return E
