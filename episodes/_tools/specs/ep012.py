"""EP012 · american_football · The Screen Pass: Let Them In (W52), multisport-en. Format: pause and predict."""
from epkit import *

def build():
    E = Ep("EP012", "american_football", "2026-W52", "2026-12-26",
      title=("The Screen Pass: Why the Line Lets Them In",),
      brand="SPORT IQ · SCREEN PASS",
      hook=("Why would a line let the pass rush through?",),
      cta=("Mistake or plan: did you call it?",),
      objective=("Recognise a screen pass: blockers let the rush in, then release in front of a short catch",),
      problem="An aggressive pass rush gets to the quarterback before deep routes open.",
      solution="Screen: the line blocks briefly, lets the rushers run past, then releases in front of the running back for a short pass behind them.",
      takeaway="A screen uses the rush against itself: let them in, then block in front of the ball.",
      fmt="pause and predict", category="offensive concept", difficulty="beginner", score=4.3,
      hypothesis="Pause-and-predict test: does the 'mistake or plan?' freeze raise comments versus the A/B format?",
      risk_notes="Linemen stay within 1 yd of the line of scrimmage until the catch behind the line (ineligible-downfield rules differ by level). No tackle or touchdown shown.",
      key=["O1", "O2", "O5", "O6", "O7", "D3", "D5"],
      research=[
        "Pase pantalla (screen pass): la línea ofensiva protege uno o dos segundos y luego suelta a los defensores; el receptor (a menudo el corredor) se coloca detrás de los linieros que salen a bloquear y recibe un pase corto (fuente 1).",
        "Si sale bien, los defensores que presionan al quarterback quedan atrás del balón y los linieros bloquean a los linebackers por delante del receptor (fuente 1). ESPN 'Football 101' (fuente 2) describe el paquete de pantallas como respuesta a defensas agresivas.",
        "Riesgo real (fuente 1): si un defensor se mete en la línea de pase, la intercepción es peligrosa. No se muestra.",
        "Reglas: los linieros no deben avanzar más de lo permitido antes de un pase que cruce la línea; aquí el pase se recibe detrás de la línea de scrimmage y los linieros se mantienen dentro de 1 yarda hasta la recepción, para no depender de un reglamento concreto.",
      ],
      sources=[("Wikipedia — Screen pass", "https://en.wikipedia.org/wiki/Screen_pass", "Line protects 1-2 s, releases; receiver sets up behind the released linemen; risks."),
               ("ESPN — Football 101: The screen package (Bob Davie)", "https://www.espn.com/ncf/columns/davie/1433797.html", "Screen package as a tool against aggressive defenses.")],
      assumptions=["Formación genérica 11 contra 11 simplificada: se dibujan 11 ofensivos y 9 defensivos visibles; dos defensores profundos quedan fuera de cuadro.", "Sin equipos, logos ni jugadores reales."],
      glossary=[("screen pass", "short pass behind released blockers after letting the rush in"), ("line of scrimmage (LOS)", "the line where the play starts"),
                ("pass rush", "defenders attacking the quarterback"), ("release", "a blocker stops pass-protecting and goes to block in space")],
      vo_notes_en=["S4 is a silent 2.5 s prediction beat: no VO, music drops.", "American football words only (quarterback, line, rush, screen)."],
      handoff=["Ventana de 50 yardas (adaptador de EP005). LOS en x 30.",
               "S4 es una pausa de predicción: congelado de S3 al final, sin voz, cuenta 3-2-1 en pantalla.",
               "S5 continúa EXACTAMENTE desde el estado final de S3 (misma jugada, no es un rewind).",
               "Linieros O5, O6, O7: nunca más allá de x 32 (1 yarda) antes de la recepción. La recepción de O2 ocurre detrás de la LOS (x 25).",
               "Congelar en la recepción con los linieros por delante. Sin placaje ni touchdown."],
      qa=["Catch behind the line of scrimmage (x < 30)", "Linemen O5-O7 stay at x <= 32 until the catch", "S5 starts from S3's exact end state", "No tackle or touchdown shown"],
      pub={"en": dict(titles=["The screen pass: why the line lets them in", "Mistake or plan? The screen pass explained"],
                      desc="The defense rushes, and the offensive line just... lets them through. Mistake? No: it's a screen. The line blocks for a moment, lets the rushers run past, then releases in front of the running back for a short pass behind them.",
                      cover="THEY LET THEM IN / *on purpose*", tags=["#americanfootball", "#footballiq", "#nfl", "#footballcoach", "#sportsiq"])},
      social={"en": dict(ig="Why would a line let the pass rush through? 🏈\n\n1️⃣ The line blocks for a moment\n2️⃣ Then lets the rushers run past\n3️⃣ Releases in front of the running back\n4️⃣ Short pass behind them, blockers in front\n\nThe screen uses the rush against itself.",
                         tt="Mistake or plan? 🏈 Pause at the freeze and call it.", yt="Mistake or plan? The screen pass explained 🏈",
                         pin="Did you call it before the reveal? Mistake or plan? 👇")})
    p = E.p
    p("O1", "O", "Quarterback (shotgun)", 22, 50); p("O2", "O", "Running back (SCREEN RECEIVER)", 22, 56)
    p("O3", "O", "Left tackle", 29, 42); p("O4", "O", "Left guard", 29, 46); p("O5", "O", "Center (releases)", 29, 50)
    p("O6", "O", "Right guard (releases)", 29, 54); p("O7", "O", "Right tackle (releases)", 29, 58)
    p("O8", "O", "Wide receiver left (clear-out route)", 30, 12); p("O9", "O", "Wide receiver right (clear-out route)", 30, 88)
    p("O10", "O", "Tight end left", 29, 37); p("O11", "O", "Slot receiver right", 29.5, 76)
    p("D1", "D", "Defensive end (left side)", 31.5, 39); p("D2", "D", "Defensive tackle", 31.5, 47); p("D3", "D", "Defensive tackle (RUSHER)", 31.5, 53)
    p("D4", "D", "Defensive end (RUSHER)", 31.5, 60); p("D5", "D", "Linebacker", 40, 46); p("D6", "D", "Linebacker (screen side)", 40, 60)
    p("D7", "D", "Cornerback left", 36, 12); p("D8", "D", "Cornerback right", 36, 88); p("D9", "D", "Slot defender", 38, 76)
    E.setup(holder="O5", ball=(29.5, 50), cam_target=(32, 55), fov=52, cam_type="all22_high",
            cam_desc="All-22 style: high behind the offense, ~20 m up, tilted 55 deg, looking toward +x; frame x 12-55")
    E.scene("Hook: they let them in", 3.5, "MISTAKE?", ("Why would a line let the pass rush through?",),
            [hl(0.2, "D3", 3.3, "Orange arrows from D3 and D4 straight at the quarterback.")], [o(0.6, 3.5, "label_chip_question", "MISTAKE?", "", "O6")],
            move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: pass play", 3.5, "THE SETUP", ("Pass play. The defense is bringing pressure.",),
            [hl(0.3, "O2", 3.0, "Blue ring under the running back.")],
            [o(0.0, 3.5, "label_chip_white", "QB", "", "O1"), o(0.4, 3.5, "label_chip_white", "RUNNING BACK", "", "O2"), o(0.8, 3.5, "label_chip_orange_ring", "RUSH", "", "D3")])
    E.scene("Play: the rush gets through", 6.0, "THE RUSH",
            ("The quarterback drops back. The line blocks for a moment and then lets the rushers through.",),
            [ball(0.2, "O5", "snap", "O1", 0.4, notes="Shotgun snap."),
             mv(0.6, "O1", (17, 50), 1.2, "dropback", "Deep drop: sells a long pass."),
             mv(0.6, "O2", (21, 60), 0.6, "fake_block", "RB pretends to block, then slips out."),
             mv(1.6, "O2", (25, 70), 1.0, "slip_to_flat", "RB settles behind the right side of the line, behind the LOS."),
             mv(0.4, "D3", (24, 53), 1.6, "pass_rush", "Allowed through after a brief block."), mv(0.4, "D4", (22, 58), 1.6, "pass_rush", "Allowed through."),
             mv(0.4, "D2", (27, 48), 1.6, "pass_rush", "Engaged by O4."), mv(0.4, "D1", (26, 41), 1.6, "pass_rush", "Engaged by O3."),
             mv(0.6, "O8", (60, 12), 2.4, "clear_out_route", "Takes the cornerback deep."), mv(0.6, "O9", (60, 88), 2.4, "clear_out_route", "Takes the cornerback deep."),
             mv(0.6, "D7", (58, 14), 2.4, "carry_deep"), mv(0.6, "D8", (58, 86), 2.4, "carry_deep"),
             freeze_at(2.6, 3.4, "Freeze: rushers inside, linemen apparently 'beaten'.")],
            [o(0.4, 6.0, "rush_arrow_orange", "", "", "D3, D4 -> O1"), o(2.6, 6.0, "label_chip_question", "BEATEN?", "", "O6")],
            sfx=[(0.2, "snap"), (2.6, "freeze click")], risk="The line must look like it 'gives up' naturally, not fall over.")
    E.still("Predict: mistake or plan?", 2.5, "YOUR CALL", ("",), of=3, at=6.0,
            overlays=[o(0.0, 2.5, "countdown_3_2_1", "MISTAKE OR PLAN?", "", "screen")], move="static", sfx=[(0.0, "music drops to silence; soft ticks 3-2-1")],
            risk="Silent beat: no VO, captions empty. Countdown readable.")
    E.scene("Reveal: it's a screen", 7.5, "THE SCREEN",
            ("It's a plan. The linemen release in front of the running back, and the pass goes behind the rush.",),
            [mv(0.0, "O5", (31, 62), 0.9, "release", "Releases right, stays within 1 yd of the LOS."), mv(0.0, "O6", (31.5, 68), 0.9, "release"),
             mv(0.0, "O7", (31.5, 74), 0.9, "release"), mv(0.0, "O11", (36, 80), 1.0, "block_downfield_setup", "Slot looks to block D9 after the catch."),
             mv(0.0, "D5", (36, 52), 1.0, "read_and_flow"), mv(0.2, "D6", (37, 64), 1.0, "flow_to_screen"),
             ball(0.3, "O1", "throw", "O2", 0.5, notes="Soft throw over the rushers to O2 at (25,70), behind the LOS."),
             mv(0.3, "D3", (20, 52), 0.6, "pass_rush"), freeze_at(1.0, 6.5, "Freeze on the catch: three linemen in front of the running back. No tackle, no touchdown.")],
            [o(0.0, 7.5, "release_arrows_blue", "", "", "O5,O6,O7"), o(0.3, 0.8, "pass_line_solid_white", "", "", "O1->O2"),
             o(1.0, 7.5, "label_chip_green_check", "BLOCKERS IN FRONT", "", "O6")],
            transition="flash_to_freeze", sfx=[(0.3, "throw"), (1.0, "catch + freeze click")],
            risk="Starts from S3's exact end state. Catch behind the LOS.")
    E.still("Why: the rush is behind the ball", 6.0, "WHY",
            ("The rushers ran past the play. Now they're behind the ball, blockers in front.",),
            of=5, at=1.0, events=[hl(0.2, "D3", 2.5, "D3, D4 rings: behind the ball."), hl(2.0, "O2", 3.8, "Green lane in front of O2.")],
            overlays=[o(0.2, 6.0, "label_chip_orange", "BEHIND THE BALL", "", "D3"), o(1.8, 6.0, "ground_zone_green_translucent", "BLOCKERS IN FRONT", "", "polygon:(27,60)(40,60)(40,80)(27,80)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Let them in, block in front. Mistake or plan: did you call it?",), ("THE SCREEN PASS", ""),
           [("Let the rush in", ""), ("Block in front of the ball", "")], ("Mistake or plan: did you call it?", ""))
    return E
