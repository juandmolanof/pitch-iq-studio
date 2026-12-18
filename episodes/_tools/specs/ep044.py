"""EP044 · football · Get Out of the Shadow: Support Angles (2027-W05)."""
from epkit import *

def build():
    E = Ep("EP044", "football", "2027-W05", "2027-02-03",
      title=("Get Out of His Shadow: Support Angles", "Sal de su sombra: ángulos de apoyo"),
      brand=("PITCH IQ · SUPPORT ANGLES", "PITCH IQ · APOYOS"),
      hook=("He's open. So why can't he get the ball?", "Está solo. ¿Por qué no le llega el balón?"),
      cta=("Do you check your angle before asking for it?", "¿Miras tu ángulo antes de pedirla?"),
      objective=("Move out of the defender's cover shadow to create a passing angle and a triangle", "Salir de la sombra del defensor para crear una línea de pase y un triángulo"),
      problem="The midfielder stands right behind the pressing defender; he looks free but the pass is blocked by the defender's body.",
      solution="Two or three steps sideways take him out of the cover shadow; now there is a clear passing lane and a triangle with the passer.",
      takeaway="Free isn't enough; step out of his shadow.",
      fmt="error / rewind / solution", category="positioning in possession", difficulty="beginner", score=4.2,
      hypothesis="Cover-shadow graphic: does a visible 'shadow' cone make the idea instantly clear for youth players?",
      risk_notes="Show the cover shadow as a soft cone behind the defender. No turnover consequence shown beyond the interception.",
      key=["A6", "A8", "D9"],
      research=[
        "Coach-OS (fuente 1): dos compañeros alineados detrás del defensor no forman un triángulo sino una fila; ambos quedan en la misma sombra y un solo movimiento de presión los corta. La 'sombra' es el espacio detrás del defensor que tapa con su cuerpo.",
        "Villarreal Houston (fuente 2): el triángulo favorece los ángulos de apoyo; el apoyo plano deja a los jugadores en la misma línea de pase.",
      ],
      sources=[("Coach-OS — The triangle in football: training passing options", "https://www.coach-os.com/en/wiki/dreieck-fussball-anspielstationen", "Cover shadow: the area behind a defender screened by his body shape."),
               ("Villarreal Houston — 8 youth soccer passing drills", "https://www.villarrealhouston.com/post/youth-soccer-passing-drills", "Triangles encourage support angles; flat support stands in the same lane.")],
      assumptions=["Salida en campo propio; se muestra el sector central."],
      glossary=[("cover shadow", "sombra (del defensor)"), ("support angle", "ángulo de apoyo"), ("passing lane", "línea de pase"), ("triangle", "triángulo")],
      vo_notes_en=["S6: 'free isn't enough' slowly."], vo_notes_es=["S6: 'estar solo no basta' despacio."],
      handoff=["Cono de sombra gris translúcido detrás de D9 en S2, S3 y S6.",
               "S3: A8 dentro de la sombra; el pase de A6 lo corta D9. Congelar en la intercepción.",
               "S5: A8 se desplaza 2-3 pasos y sale de la sombra; triángulo A6-A8-A4 dibujado; pase limpio."],
      qa=["S3: A8 inside the shadow cone", "S5: A8 clearly outside the cone", "Triangle visible in S5"],
      pub={"en": dict(titles=["Get out of his shadow: support angles", "He's open. Why can't he get the ball?"],
                      desc="Standing right behind the pressing defender, you look free but the pass is blocked by his body. Two or three steps sideways take you out of his shadow: clear lane, and a triangle with the passer.",
                      cover="OPEN? / *not in his shadow*", tags=["#football", "#soccer", "#footballtactics", "#passing", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Sal de su sombra: ángulos de apoyo", "Está solo. ¿Por qué no le llega el balón?"],
                      desc="Si te quedas justo detrás del defensor que presiona, pareces libre pero su cuerpo tapa el pase. Dos o tres pasos al costado te sacan de su sombra: línea de pase limpia y un triángulo con el que la tiene.",
                      cover="¿SOLO? / *no en su sombra*", tags=["#fútbol", "#tácticadefútbol", "#apoyos", "#pases", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="He's open. So why can't he get the ball? 🔦\n\n🔴 Right behind the pressing defender → in his shadow → pass blocked\n🟢 Two steps sideways → out of the shadow → clear lane + triangle\n\nFree isn't enough. Step out of his shadow.",
                         tt="Open but no ball? 🔦 Get out of his shadow.", yt="Get out of his shadow: support angles ⚽",
                         pin="Coaches: how do you teach cover shadows? 👇"),
              "es": dict(ig="Está solo. ¿Por qué no le llega el balón? 🔦\n\n🔴 Justo detrás del defensor que presiona → en su sombra → pase tapado\n🟢 Dos pasos al costado → fuera de la sombra → línea limpia + triángulo\n\nEstar solo no basta. Sal de su sombra.",
                         tt="¿Solo y no le llega? 🔦 Sal de su sombra.", yt="Sal de su sombra: ángulos de apoyo ⚽",
                         pin="Entrenadores: ¿cómo enseñan la sombra del defensor? 👇")})
    p = E.p
    p("A6", "A", "Holding midfielder (ON THE BALL)", "Volante de contención (CON BALÓN)", 40, 50); p("A8", "A", "Central midfielder (THE SUPPORT)", "Interior (EL APOYO)", 55, 50)
    p("A4", "A", "Centre-back", "Central", 30, 36); p("A10", "A", "Attacking midfielder", "Mediapunta", 66, 40)
    p("D9", "D", "Pressing forward", "Delantero que presiona", 46, 50); p("D8", "D", "Midfielder", "Volante", 60, 64); p("D6", "D", "Midfielder", "Volante", 62, 42)
    E.setup(holder="A6", ball=(40.6, 50), cam_target=(50, 50), fov=50, cam_desc="High behind the team in possession, ~22 m behind target, 22 m high, looking toward +x")
    E.scene("Hook: open but no ball", 3.5, ("WHY?", "¿POR QUÉ?"), ("He's open. So why can't he get the ball?", "Está solo. ¿Por qué no le llega el balón?"),
            [hl(0.2, "A8", 3.3)], [o(0.6, 3.5, "label_chip_question", "OPEN?", "¿SOLO?", "A8")], move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the shadow", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"), ("He's standing right behind the defender. In his shadow.", "Está justo detrás del defensor. En su sombra."),
            [hl(0.3, "D9", 3.5)], [o(0.3, 4.0, "cover_shadow_cone", "SHADOW", "SOMBRA", "D9 -> +x")])
    E.scene("A · In the shadow", 6.5, ("A · SHADOW", "A · SOMBRA"), ("He asks for it from there. The defender's body is in the way, and the pass is cut out.", "La pide desde ahí. El cuerpo del defensor tapa el pase, y se lo cortan."),
            [mv(0.2, "D9", (44, 50), 0.4, "press"), ball(0.6, "A6", "pass_ground", "D9", 0.3, notes="Blocked by D9."), freeze_at(1.0, 5.5, "Interception.")],
            [o(0.0, 6.5, "cover_shadow_cone", "", "", "D9 -> +x"), o(1.0, 6.5, "red_x_icon_and_ring", "BLOCKED", "TAPADO", "D9")],
            transition="rewind_effect", sfx=[(0.6, "pass + block thud"), (1.0, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Two steps out", 7.5, ("B · STEP OUT", "B · SAL"), ("Now he takes two steps sideways. Out of the shadow, a clear lane, and a triangle with the passer.", "Ahora da dos pasos al costado. Fuera de la sombra, línea limpia, y un triángulo con el que la tiene."),
            [mv(0.0, "A8", (54, 60), 0.9, "step_out_of_shadow"), mv(0.2, "D9", (44, 50), 0.4, "press"), ball(1.0, "A6", "pass_ground", "A8", 0.7),
             freeze_at(1.8, 5.7, "A8 receives facing forward.")],
            [o(0.0, 7.5, "cover_shadow_cone", "", "", "D9 -> +x"), o(1.0, 1.7, "pass_line_solid_white", "", "", "A6->A8"),
             o(1.8, 7.5, "triangle_lines_green", "TRIANGLE", "TRIÁNGULO", "A4-A6-A8")],
            transition="flash_to_freeze", sfx=[(1.0, "pass kick"), (1.8, "freeze click")])
    E.still("Why: free isn't enough", 6.0, ("WHY", "POR QUÉ"), ("Free isn't enough. If you're in his shadow, the ball can't reach you.", "Estar solo no basta. Si estás en su sombra, el balón no te llega."),
            of=5, at=1.0, ghosts=((3, 0.6), ["A8"]), events=[hl(0.2, "A8", 5.5)],
            overlays=[o(0.2, 6.0, "cover_shadow_cone", "SHADOW", "SOMBRA", "D9 -> +x"), o(1.2, 6.0, "lane_green", "CLEAR LANE", "LÍNEA LIMPIA", "A6->A8")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Step out of his shadow. Do you check your angle first?", "Sal de su sombra. ¿Miras tu ángulo antes?"),
           ("SUPPORT ANGLES", "ÁNGULOS DE APOYO"), [("Not behind the defender", "No detrás del defensor"), ("Two steps out: a triangle", "Dos pasos al costado: triángulo")],
           ("Do you check your angle before asking for it?", "¿Miras tu ángulo antes de pedirla?"))
    return E
