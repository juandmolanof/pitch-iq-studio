"""EP008 · football · Receive on the Half-Turn (W52)."""
from epkit import *

def build():
    E = Ep("EP008", "football", "2026-W52", "2026-12-23",
      title=("Receive on the Half-Turn", "Recibe perfilado"),
      brand=("PITCH IQ · HALF-TURN", "PITCH IQ · PERFILADO"),
      hook=("Same pass. Why can only one play forward?", "Mismo pase. ¿Por qué solo uno juega hacia adelante?"),
      cta=("Which foot do you receive with?", "¿Con qué pie recibes tú?"),
      objective=("Open the body side-on before the ball arrives and receive on the back foot", "Perfilarse antes de que llegue el balón y recibir con el pie lejano"),
      problem="The midfielder receives square to his own goal (closed body); when pressure arrives the only safe pass is backwards.",
      solution="Open the body side-on before the pass arrives and take the first touch with the back (far) foot, so the forward pass is already in view.",
      takeaway="Open your body before the ball arrives; receive on the back foot.",
      fmt="comparison A/B", category="receiving / technique in context", difficulty="beginner", score=4.3,
      hypothesis="Series test: does a follow-up to EP003 (scanning) keep returning viewers? Compare saves with EP003.",
      risk_notes="Do not present 'always receive on the back foot' as absolute: it depends on pressure and space. Same defender movement in A and B.",
      key=["A4", "A6", "A10", "D8"],
      research=[
        "Recibir 'perfilado' o 'a media vuelta' (half-turn) significa colocar el cuerpo de lado antes de recibir, para controlar con cualquiera de los dos pies y ver opciones a ambos lados (fuentes 1 y 2).",
        "Inter CTFC (fuente 3) presenta el control con el pie de atrás como una de las habilidades más importantes del mediocampista: el primer toque ya lleva el balón hacia adelante.",
        "Continuidad con EP003 (escanear): EP003 enseña a mirar; EP008 enseña a colocar el cuerpo. Es el siguiente paso de la serie, no un duplicado.",
        "Comparación justa: el pase de A4 y la carrera de presión de D8 son idénticos en A y B. Solo cambia el cuerpo de A6.",
        "Matiz: no siempre conviene recibir de lado (por ejemplo, con un rival pegado a la espalda a veces es mejor proteger). La regla del video es para cuando hay tiempo para perfilarse.",
        "Revisión Codex 2026-12-17 (verificada 2026-12-18): la FA (fuentes nuevas) pide planear la siguiente acción y perfilar el cuerpo para ver balón y arco antes de recibir; el primer control depende del espacio y de los compañeros. Por eso la tarjeta dice 'pie lejano si el espacio está adelante' y no una regla absoluta.",
      ],
      sources=[("The Mastermind Site — The importance of receiving the ball on the half-turn", "https://themastermindsite.com/2018/10/14/the-importance-of-receiving-the-ball-on-the-half-turn/", "Open body position to receive with either foot and see both sides."),
               ("Sport Session Planner — Receiving on the Half-Turn", "https://www.sportsessionplanner.com/s/UONV/Receiving-on-the-Half-Turn.html?interface=en", "Purpose: body opened up to the most options."),
               ("Inter CTFC — Receiving on the back foot", "https://www.interctfc.com/receiving-on-back-foot", "Back-foot receiving as a key midfield skill."),
               ("The FA — Top tips for receiving the ball", "https://www.thefa.com/bootroom/resources/coaching/top-tips-for-receiving-the-ball", "Scan and plan the next move before receiving; body shape so you can see ball and goal; first touch depends on teammates (Codex review, read 2026-12-18)."),
               ("The FA — How to help players improve their receiving skills", "https://www.thefa.com/bootroom/resources/coaching/how-to-help-players-improve-their-receiving-skills", "Receiving technique (Codex review).")],
      assumptions=["Se muestran 12 jugadores del sector central; el resto queda fuera de cuadro."],
      glossary=[("half-turn", "perfilado / media vuelta"), ("back foot", "pie lejano / pie de atrás"), ("closed body", "cuerpo cerrado"), ("first touch", "primer control")],
      pron=[("half-turn", "HAF-turn")],
      vo_notes_en=["Stress 'before' in S5 and the rule card."], vo_notes_es=["Acentuar 'antes' en S5 y en la tarjeta. 'Perfilado' = per-fi-LA-do."],
      handoff=["**Orientación del cuerpo** de A6 es la lección: en S3 mira al arco propio (hombros perpendiculares a x); en S5 está de lado (hombros a ~45°, pecho hacia la banda derecha) ANTES de que llegue el pase.",
               "Cuña de visión de A6 (triángulo verde translúcido) en S5 y S6: incluye a A10. En S3 la cuña solo incluye a A4.",
               "D8 hace exactamente el mismo recorrido en S3 y S5.",
               "Primer control de A6 en S5 con el pie derecho (el lejano al balón)."],
      qa=["A6 body orientation clearly different (closed in S3, side-on in S5) before the ball arrives", "D8 identical path in S3 and S5", "No outcome after the forward pass", "Rule card says the back foot depends on where the space is (Codex: foot and body shape follow space and next action); never presented as absolute"],
      pub={"en": dict(titles=["Receive on the half-turn: same pass, different player", "Why you can't play forward: your body shape"],
                      desc="Same pass, same pressure. One midfielder receives facing his own goal and can only go backwards. The other opens his body before the ball arrives, takes it on the back foot and the forward pass is already in front of him.",
                      cover="SAME PASS / *different body*", tags=["#football", "#soccer", "#footballtactics", "#midfielder", "#soccercoaching", "#footballiq"]),
           "es": dict(titles=["Recibe perfilado: mismo pase, otro jugador", "Por qué no puedes jugar hacia adelante: tu perfil"],
                      desc="Mismo pase, misma presión. Un volante recibe mirando su arco y solo puede jugar hacia atrás. El otro se perfila antes de que llegue el balón, controla con el pie lejano y el pase hacia adelante ya está frente a él.",
                      cover="MISMO PASE / *otro perfil*", tags=["#fútbol", "#tácticadefútbol", "#volante", "#perfilado", "#entrenadordefútbol", "#inteligenciatáctica"])},
      social={"en": dict(ig="Same pass. Why can only one play forward? 🤔\n\n🔴 Closed body → facing your own goal → pressure arrives → back pass\n🟢 Side-on before the ball arrives → back-foot touch → forward pass already in view\n\nYour body shape decides your options.",
                         tt="Same pass, different body 👀 Open up before the ball arrives.", yt="Receive on the half-turn: same pass, different player ⚽",
                         pin="Coaches: how do you teach the half-turn to young players? 👇"),
              "es": dict(ig="Mismo pase. ¿Por qué solo uno juega hacia adelante? 🤔\n\n🔴 Cuerpo cerrado → mirando tu arco → llega la presión → pase atrás\n🟢 Perfilado antes de que llegue → control con el pie lejano → el pase adelante ya está a la vista\n\nTu perfil decide tus opciones.",
                         tt="Mismo pase, otro perfil 👀 Ábrete antes de que llegue el balón.", yt="Recibe perfilado: mismo pase, otro jugador ⚽",
                         pin="Entrenadores: ¿cómo enseñan a recibir perfilado a los chicos? 👇")})
    p = E.p
    p("A4", "A", "Centre-back (ON THE BALL)", "Central (CON BALÓN)", 30, 40)
    p("A5", "A", "Centre-back", "Central", 30, 62)
    p("A6", "A", "Holding midfielder (THE RECEIVER)", "Volante de contención (EL QUE RECIBE)", 42, 50)
    p("A8", "A", "Right central midfielder", "Interior derecho", 52, 74)
    p("A10", "A", "Attacking midfielder between the lines", "Mediapunta entre líneas", 58, 62)
    p("A2", "A", "Right-back", "Lateral derecho", 40, 90)
    p("D8", "D", "Midfielder pressing from behind (THE PRESSURE)", "Volante que presiona por la espalda (LA PRESIÓN)", 50, 56)
    p("D10", "D", "Midfielder", "Volante", 48, 36)
    p("D9", "D", "Striker", "Delantero", 38, 44)
    p("D6", "D", "Holding midfielder", "Volante de contención", 63, 50)
    p("D7", "D", "Winger", "Extremo", 48, 82)
    p("D4", "D", "Centre-back", "Central", 70, 56)
    E.setup(holder="A4", ball=(30.6, 40), cam_target=(46, 54), fov=56,
            cam_desc="Behind and above team A's centre-backs, ~24 m behind target, 22 m high, looking toward +x; frame x 26-66")
    same_press = lambda: mv(0.4, "D8", (45, 53), 1.3, "press_from_behind", "Identical in A and B: D8 closes A6 from behind.")
    E.scene("Hook: same pass, two outcomes", 3.5, ("SAME PASS?", "¿MISMO PASE?"),
            ("Same pass. Why can only one play forward?", "Mismo pase. ¿Por qué solo uno juega hacia adelante?"),
            [hl(0.2, "A6", 3.3, "Split-screen feel: A6 pulsing.")], [o(0.6, 3.5, "label_chip_question", "FORWARD?", "¿ADELANTE?", "A6")],
            move="slow push-in 5%", sfx=[(0.0, "low stadium ambience bed"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: pass into midfield, pressure behind", 4.0, ("THE SETUP", "EL PUNTO DE PARTIDA"),
            ("Your centre-back plays into midfield. Pressure comes from behind.", "Tu central juega al medio. La presión llega por la espalda."),
            [hl(0.3, "D8", 3.5, "Orange ring under D8.")],
            [o(0.0, 4.0, "label_chip_white", "YOUR MIDFIELDER", "TU VOLANTE", "A6"), o(0.6, 4.0, "label_chip_orange_ring", "PRESSURE", "PRESIÓN", "D8"),
             o(1.2, 4.0, "label_chip_white", "FREE BETWEEN LINES", "LIBRE ENTRE LÍNEAS", "A10")])
    E.scene("A · Closed body: only backwards", 7.0, ("A · CLOSED", "A · CERRADO"),
            ("Closed body. He receives facing his own goal. Pressure arrives, and the only pass is backwards.",
             "Cuerpo cerrado. Recibe mirando su propio arco. Llega la presión y el único pase es hacia atrás."),
            [ball(0.4, "A4", "pass_ground", "A6", 0.8, notes="A4 -> A6. A6 faces A4 (square to own goal)."),
             act(1.2, "first_touch", "A6", 0.0, "Touch stops the ball under him, still facing his own goal."), same_press(),
             ball(1.8, "A6", "pass_ground", "A4", 0.8, notes="Forced back pass to A4."), freeze_at(2.6, 4.4)],
            [o(0.2, 7.0, "vision_wedge_red", "", "", "A6 facing -x"), o(1.8, 2.6, "pass_line_solid_white", "", "", "A6->A4"),
             o(2.6, 7.0, "red_x_icon_and_ring", "BACK AGAIN", "OTRA VEZ ATRÁS", "A6")],
            transition="rewind_effect", sfx=[(0.4, "pass kick"), (1.8, "pass kick"), (2.6, "freeze click + short negative tone")],
            risk="A6 must clearly face his own goal before and during the reception. D8 path identical to S5.")
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Side-on: forward pass in view", 8.0, ("B · OPEN", "B · PERFILADO"),
            ("Now he opens his body before the ball arrives. Back-foot touch, and the forward pass is already in front of him.",
             "Ahora abre el cuerpo antes de que llegue el balón. Controla con el pie lejano y ya tiene el pase adelante."),
            [mv(0.0, "A6", (42, 52.5), 0.5, "open_body_adjust", "Two small steps: side-on, chest toward the right touchline, before the pass."),
             ball(0.4, "A4", "pass_ground", "A6", 0.8, notes="Same pass as S3."), act(1.2, "receive_open_body", "A6", 0.0, "Back-foot (right foot) touch, ball moves forward."),
             same_press(), ball(1.6, "A6", "pass_ground", "A10", 0.8, notes="Forward pass between the lines before D8 arrives."), freeze_at(2.6, 5.4, "Freeze as A10 receives. No outcome after.")],
            [o(0.2, 8.0, "vision_wedge_green", "", "", "A6 side-on"), o(1.6, 2.4, "pass_line_solid_white", "", "", "A6->A10"),
             o(2.6, 8.0, "label_chip_green_check", "FORWARD", "ADELANTE", "A10")],
            transition="flash_to_freeze", sfx=[(0.4, "pass kick"), (1.6, "pass kick"), (2.6, "freeze click")],
            risk="Body turn must happen BEFORE the ball arrives (by 0.5 s into the scene). First touch with the far (right) foot.")
    E.still("Why: side-on sees both", 6.0, ("WHY", "POR QUÉ"),
            ("Side-on, he sees both things: the pressure and the pass forward.", "Perfilado ve las dos cosas: la presión y el pase adelante."),
            of=5, at=1.2, events=[hl(0.2, "A6", 5.0, "Green wedge covers A10 and D8. Ghost of closed A6 (from S3) faces the other way.")],
            overlays=[o(0.2, 6.0, "vision_wedge_green", "", "", "A6"), o(0.8, 6.0, "label_chip_orange", "PRESSURE IN VIEW", "VE LA PRESIÓN", "D8"),
                      o(1.6, 6.0, "label_chip_green", "PASS IN VIEW", "VE EL PASE", "A10")],
            ghosts=((3, 1.2), ["A6"]), transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")],
            risk="Ghost A6 at 35% opacity, rotated to face his own goal.")
    E.rule(5.0, ("Open before it arrives. Which foot do you receive with?", "Ábrete antes de que llegue. ¿Con qué pie recibes tú?"),
           ("RECEIVE ON THE HALF-TURN", "RECIBE PERFILADO"), [("Open your body before the ball", "Ábrete antes del balón"), ("Back foot if the space is ahead", "Pie lejano si el espacio está adelante")],
           ("Which foot do you receive with?", "¿Con qué pie recibes tú?"))
    return E
