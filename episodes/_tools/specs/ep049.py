"""EP049 · football · Low Block: Shift as One (2027-W06). Lesson for the defending team (orange)."""
from epkit import *

def build():
    E = Ep("EP049", "football", "2027-W06", "2027-02-08",
      title=("Low Block: Slide Together", "Bloque bajo: muévanse juntos"),
      brand=("PITCH IQ · LOW BLOCK", "PITCH IQ · BLOQUE BAJO"),
      hook=("Eight defenders in the box. And still a gap. How?", "Ocho defensores atrás. Y aun así un hueco. ¿Cómo?"),
      cta=("Does your team slide together?", "¿Tu equipo se mueve junto?"),
      objective=("In a low block, slide the whole unit toward the ball side so the distances between players stay short", "En un bloque bajo, deslizar todo el bloque hacia el lado del balón para mantener cortas las distancias"),
      problem="The ball is switched and only the nearest defenders move; the distance between full-back and centre-back opens and a runner gets in.",
      solution="When the ball travels, the whole block slides together toward the ball; the gaps stay small and the runner finds no space.",
      takeaway="When the ball moves, everyone moves: same distances, no gaps.",
      fmt="error / rewind / solution", category="defending / block", difficulty="intermediate", score=4.2,
      hypothesis="Defending as a team: does a 'still a gap?' hook work for a block concept with many players?",
      risk_notes="Show only the shift, no goal. The block is a generic 4-4; no real teams.",
      key=["D5", "D2", "A8", "A2"],
      research=[
        "Sport Session Planner, protección del bloque bajo (fuente 1): compactos y estrechos protegiendo el centro; moverse como unidad cuando se mueve el balón.",
        "Coaches' Voice (fuente 2): en el bloque bajo, mantener al mínimo las distancias entre jugadores de cada línea y entre las líneas es clave.",
      ],
      sources=[("Sport Session Planner — DP1 Low-block protection", "https://www.sportsessionplanner.com/s/cshFi/SSE---Tactical-Session---DP1-Low-Block-Protection.html?interface=en", "Stay compact and narrow; move as a unit."),
               ("Coaches' Voice — The low block: football tactics explained", "https://learning.coachesvoice.com/cv/low-block-football-tactics-explained-simeone-dyche-mourinho/", "Keep distances within and between lines to a minimum.")],
      assumptions=["El 'tú' del video es el bloque naranja (4-4). Arco de la defensa en x 100."],
      glossary=[("low block", "bloque bajo"), ("slide / shift", "bascular / deslizarse"), ("ball side", "lado del balón"), ("distances", "distancias")],
      vo_notes_en=["S6 rule as a chant: 'ball moves, everyone moves'."], vo_notes_es=["S6: 'se mueve el balón, nos movemos todos'."],
      handoff=["Este episodio habla a la defensa (naranja). Líneas de distancia entre defensores visibles en S2, S3 y S5.",
               "S3: cambio de frente; solo D2 y D7 se mueven; hueco D5-D2 en rojo; A8 entra. Congelar en la recepción.",
               "S5: todo el bloque se desliza a la vez; A8 no encuentra hueco. Congelar sin pérdida."],
      qa=["Same switch pass in A and B", "S3: A8 onside at the pass", "No goal shown"],
      pub={"en": dict(titles=["Low block: slide together", "Eight defenders back and still a gap. How?"],
                      desc="When the ball is switched and only the nearest defenders move, the gap between full-back and centre-back opens. Slide the whole block toward the ball together: same distances, no gaps.",
                      cover="8 BACK / *still a gap?*", tags=["#football", "#soccer", "#footballtactics", "#lowblock", "#defending", "#footballiq"]),
           "es": dict(titles=["Bloque bajo: muévanse juntos", "Ocho atrás y aun así un hueco. ¿Cómo?"],
                      desc="Si cambian de frente y solo se mueven los más cercanos, se abre el hueco entre lateral y central. Deslicen todo el bloque hacia el balón a la vez: mismas distancias, sin huecos.",
                      cover="8 ATRÁS / *¿y un hueco?*", tags=["#fútbol", "#tácticadefútbol", "#bloquebajo", "#defensa", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="Eight defenders in the box. And still a gap. How? 🧱\n\n🔴 Ball switched, only the nearest players move → gap between full-back and centre-back\n🟢 The whole block slides together → same distances, no gap\n\nBall moves, everyone moves.",
                         tt="8 back and still a gap? 🧱 Slide together.", yt="Low block: slide together ⚽",
                         pin="Does your team slide together? 👇"),
              "es": dict(ig="Ocho defensores atrás. Y aun así un hueco. ¿Cómo? 🧱\n\n🔴 Cambio de frente, solo se mueven los cercanos → hueco entre lateral y central\n🟢 Todo el bloque se desliza junto → mismas distancias, sin hueco\n\nSe mueve el balón, nos movemos todos.",
                         tt="8 atrás y un hueco 🧱 Muévanse juntos.", yt="Bloque bajo: muévanse juntos ⚽",
                         pin="¿Tu equipo bascula junto? 👇")})
    p = E.p
    p("A6", "A", "Their midfielder (ON THE BALL)", "Su volante (CON BALÓN)", 62, 50); p("A2", "A", "Their right-back (far side)", "Su lateral derecho (lado lejano)", 70, 88)
    p("A8", "A", "Their midfielder (THE RUNNER)", "Su volante (EL QUE ENTRA)", 74, 66); p("A9", "A", "Their striker", "Su delantero", 82, 50)
    p("D3", "D", "Our left-back", "Nuestro lateral izquierdo", 86, 25); p("D4", "D", "Our centre-back", "Nuestro central", 86, 42); p("D5", "D", "Our centre-back", "Nuestro central", 86, 58)
    p("D2", "D", "Our right-back", "Nuestro lateral derecho", 86, 75); p("D11", "D", "Our wide midfielder", "Nuestro volante por fuera", 76, 28); p("D6", "D", "Our midfielder", "Nuestro volante", 76, 44)
    p("D8", "D", "Our midfielder", "Nuestro volante", 76, 58); p("D7", "D", "Our wide midfielder", "Nuestro volante por fuera", 76, 72)
    E.setup(holder="A6", ball=(62.6, 50), cam_target=(80, 52), fov=60, cam_desc="High behind the attacking team, ~30 m behind target, 30 m high, looking toward +x; the whole block in frame")
    E.scene("Hook: still a gap", 3.5, ("HOW?", "¿CÓMO?"), ("Eight defenders in the box. And still a gap.", "Ocho defensores atrás. Y aun así un hueco."),
            [hl(0.2, "D5", 3.3)], [o(0.6, 3.5, "count_chip_orange", "8 BACK", "8 ATRÁS", "screen")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the block", 3.5, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("Your block is compact. Now they switch the ball.", "Tu bloque está compacto. Ahora cambian de frente."),
            [hl(0.3, "A2", 3.0)], [o(0.0, 3.5, "distance_lines_white", "", "", "D3-D4-D5-D2, D11-D6-D8-D7")])
    E.scene("A · Only some move", 7.0, ("A · SOME MOVE", "A · SOLO ALGUNOS"), ("Only the nearest players move. The gap opens beside the centre-back, and a runner gets in.", "Solo se mueven los más cercanos. Se abre el hueco junto al central, y alguien se mete."),
            [ball(0.4, "A6", "switch_pass", "A2", 1.2), mv(0.6, "D2", (84, 84), 1.0, "go_to_ball"), mv(0.6, "D7", (75, 82), 1.0, "go_to_ball"),
             mv(0.8, "A8", (84, 72), 1.4, "run_into_gap"), ball(1.8, "A2", "pass_ground", "A8", 0.6), freeze_at(2.5, 4.5, "A8 receives in the gap.")],
            [o(0.4, 1.6, "pass_arc_white", "", "", "A6->A2"), o(1.6, 7.0, "gap_bracket_red", "GAP", "HUECO", "D5-D2"), o(2.5, 7.0, "red_x_icon_and_ring", "IN BEHIND", "SE METIÓ", "A8")],
            transition="rewind_effect", sfx=[(0.4, "long pass"), (1.8, "pass"), (2.5, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Slide together", 7.5, ("B · TOGETHER", "B · JUNTOS"), ("Now the whole block slides with the ball. Same distances, and the runner finds no space.", "Ahora todo el bloque se desliza con el balón. Mismas distancias, y el que entra no encuentra espacio."),
            [ball(0.4, "A6", "switch_pass", "A2", 1.2), mv(0.4, "D3", (86, 35), 1.2, "slide"), mv(0.4, "D4", (86, 50), 1.2, "slide"), mv(0.4, "D5", (86, 64), 1.2, "slide"),
             mv(0.4, "D2", (85, 82), 1.2, "slide"), mv(0.4, "D11", (76, 38), 1.2, "slide"), mv(0.4, "D6", (76, 54), 1.2, "slide"), mv(0.4, "D8", (76, 66), 1.2, "slide"),
             mv(0.4, "D7", (75, 80), 1.2, "slide"), mv(0.8, "A8", (80, 70), 1.2, "look_for_gap"), freeze_at(2.2, 5.3, "No gap; A2 has no forward pass.")],
            [o(0.4, 1.6, "pass_arc_white", "", "", "A6->A2"), o(1.6, 7.5, "distance_lines_green", "SAME DISTANCES", "MISMAS DISTANCIAS", "block"),
             o(2.2, 7.5, "label_chip_green_check", "NO GAP", "SIN HUECO", "D5")],
            transition="flash_to_freeze", sfx=[(0.4, "long pass"), (2.2, "freeze click")])
    E.still("Why: one unit", 6.0, ("THE RULE", "LA REGLA"), ("Ball moves, everyone moves. The block is only as strong as its biggest gap.", "Se mueve el balón, nos movemos todos. El bloque vale lo que su hueco más grande."),
            of=5, at=1.6, ghosts=((3, 1.6), ["D5"]), events=[hl(0.2, "D5", 5.5)],
            overlays=[o(0.2, 6.0, "distance_lines_green", "ONE UNIT", "UN SOLO BLOQUE", "block")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Ball moves, everyone moves. Does your team slide together?", "Se mueve el balón, nos movemos todos. ¿Tu equipo bascula junto?"),
           ("LOW BLOCK", "BLOQUE BAJO"), [("Slide toward the ball together", "Deslícense juntos hacia el balón"), ("Keep the same distances", "Mantengan las distancias")],
           ("Does your team slide together?", "¿Tu equipo se mueve junto?"))
    return E
