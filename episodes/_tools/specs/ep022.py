"""EP022 · rugby_union · Draw and Pass: the 2-on-1 (2027-W01), multisport-en. First rugby episode."""
from epkit import *

def build():
    E = Ep("EP022", "rugby_union", "2027-W01", "2027-01-05",
      title=("Rugby 2-on-1: Draw Before You Pass",),
      brand="SPORT IQ · RUGBY 2-ON-1",
      hook=("Two attackers, one defender. Why do they still get tackled?",),
      cta=("When would you pass: early or late?",),
      objective=("Turn a 2-on-1 into a line break by fixing the defender before passing",),
      problem="The ball carrier passes early in a 2-on-1; the defender simply drifts onto the receiver and makes the tackle.",
      solution="Run straight at the defender's inside shoulder to fix him, then pass late to the support runner, who is in space.",
      takeaway="In a 2-on-1, fix the defender first, then pass.",
      fmt="error / rewind / solution", category="attack / decision making", difficulty="beginner", score=4.2,
      hypothesis="First rugby episode: does a universal 2-on-1 idea travel to a non-rugby audience (watch time vs other multisport)?",
      risk_notes="Passes are backward (rugby law); the receiver is always behind the passer. No try and no tackle impact shown; freeze before contact.",
      key=["A10", "A13", "D13"],
      research=[
        "Rugby Toolbox (fuente 1): en el 2 contra 1, el portador corre con velocidad para comprometer al defensor y pasa al apoyo.",
        "Sportplan (fuente 2): esperar a que el defensor esté cerca antes de pasar; si se pasa temprano, el defensor puede ir a por el receptor.",
        "Ley del rugby: el pase no puede ir hacia adelante; en el video el receptor siempre está detrás del pasador (x menor).",
      ],
      sources=[("Rugby Toolbox — 2 v 1", "https://www.rugbytoolbox.co.nz/training/technique/2-v-1", "Carrier runs at speed to commit the defender, then passes."),
               ("Sportplan — 2 v 1 Drawing the Defender", "https://www.sportplan.net/drills/Rugby/Decision-making/2-v-1-Drawing-The-Defender-rcd28.jsp", "Wait until the defender is close before passing.")],
      assumptions=["Se muestra solo el 2 contra 1 en el carril derecho; el resto de jugadores queda fuera de cuadro.", "Sin equipos, escudos ni jugadores reales."],
      glossary=[("2-on-1", "two attackers against one defender"), ("fix / draw the defender", "make the defender commit to the ball carrier"),
                ("inside shoulder", "the defender's shoulder closest to the middle of the pitch"), ("support runner", "the teammate running beside the carrier")],
      vo_notes_en=["Rugby words: carrier, support, defender, tackle.", "Stress 'late' in S5."],
      handoff=["Ventana de 50 m de campo de rugby union. Línea de 22 en x 56.", "Pase SIEMPRE hacia atrás: el receptor tiene x menor que el pasador en el momento del pase.",
               "S3: D13 deriva hacia A13 y lo alcanza; congelar antes del placaje.", "S5: A10 corre al hombro interior de D13; D13 se compromete; pase tardío; A13 rompe la línea. Congelar sin try."],
      qa=["Every pass travels backward", "No tackle impact and no try shown", "S5 pass only after D13 commits to A10"],
      pub={"en": dict(titles=["Rugby 2-on-1: draw before you pass", "Two attackers, one defender... still tackled?"],
                      desc="In a 2-on-1, passing early lets the defender drift onto your support runner. Run straight at the defender's inside shoulder until he commits, then pass late: your teammate is in space.",
                      cover="2 v 1 / *fix him first*", tags=["#rugby", "#rugbyunion", "#rugbycoaching", "#sportsiq", "#rugbytraining"])},
      social={"en": dict(ig="Two attackers, one defender. Why do they still get tackled? 🏉\n\n🔴 Pass early → the defender drifts onto the receiver\n🟢 Run at his inside shoulder → he commits → pass late → space\n\nIn a 2-on-1, fix the defender first.",
                         tt="2-on-1 and still tackled? 🏉 Fix the defender first.", yt="Rugby 2-on-1: draw before you pass 🏉",
                         pin="Early or late: when do you pass in a 2-on-1? 👇")})
    p = E.p
    p("A10", "A", "Ball carrier", 60, 40); p("A13", "A", "Support runner", 56, 55)
    p("D13", "D", "Last defender", 72, 48); p("D12", "D", "Defender (beaten, inside)", 64, 30)
    E.setup(holder="A10", ball=(60.6, 40.5), cam_target=(66, 48), fov=55, cam_desc="High behind the attack, ~24 m behind target, 22 m high, looking toward +x (try line)")
    E.scene("Hook: still tackled", 3.5, "WHY?", ("Two attackers, one defender. Why do they still get tackled?",),
            [hl(0.2, "D13", 3.3)], [o(0.6, 3.5, "count_chip_white", "2 v 1", "", "screen")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the 2-on-1", 3.5, "THE SETUP", ("Ball carrier, support runner, and one defender.",),
            [hl(0.3, "A13", 3.0)], [o(0.0, 3.5, "label_chip_white", "CARRIER", "", "A10"), o(0.4, 3.5, "label_chip_white", "SUPPORT", "", "A13"), o(0.8, 3.5, "label_chip_orange_ring", "DEFENDER", "", "D13")])
    E.scene("A · Pass early", 6.5, "A · EARLY", ("He passes early. The defender just drifts across and catches the receiver.",),
            [mv(0.0, "A10", (62, 41), 0.4, "carry"), ball(0.4, "A10", "spin_pass", "A13", 0.5, notes="Early pass, backward."),
             mv(0.0, "A13", (60, 56), 0.9, "support_run"), mv(0.5, "D13", (66, 57), 1.3, "drift", "D13 drifts onto A13."),
             mv(0.9, "A13", (63, 57), 0.9, "carry"), freeze_at(1.9, 4.6, "Freeze just before the tackle.")],
            [o(0.4, 0.9, "pass_line_solid_white", "", "", "A10->A13"), o(1.9, 6.5, "red_x_icon_and_ring", "2 v 1 BECAME 1 v 1", "", "A13")],
            transition="rewind_effect", sfx=[(0.4, "pass"), (1.9, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Fix, then pass", 8.0, "B · FIX HIM",
            ("Now he runs straight at the defender's inside shoulder. The defender commits, the pass goes late, and the support runner is in space.",),
            [mv(0.0, "A10", (70, 46), 1.4, "carry_at_inside_shoulder"), mv(0.4, "D13", (71.5, 45.5), 1.0, "commit_to_carrier", "D13 has to take the carrier."),
             mv(0.0, "A13", (67, 58), 1.8, "support_run", "Stays behind the carrier."),
             ball(1.4, "A10", "spin_pass", "A13", 0.4, notes="Late pass, backward."), mv(2.0, "A13", (80, 60), 1.2, "line_break"),
             freeze_at(3.2, 4.8, "Freeze as A13 breaks the line, no try.")],
            [o(0.0, 1.4, "run_line_dashed_blue", "", "", "A10 path"), o(1.4, 1.8, "pass_line_solid_white", "", "", "A10->A13"),
             o(3.2, 8.0, "label_chip_green_check", "SPACE", "", "A13")],
            transition="flash_to_freeze", sfx=[(1.4, "pass"), (3.2, "freeze click")])
    E.still("Why: one defender, one choice", 6.0, "WHY",
            ("Once the defender commits to the carrier, he can't get to the support runner.",),
            of=5, at=1.4, events=[hl(0.2, "D13", 5.5, "D13 ring; dotted line D13 -> A13 crossed out.")],
            overlays=[o(0.2, 6.0, "label_chip_orange", "COMMITTED", "", "D13"), o(1.2, 6.0, "blocked_line_red", "TOO FAR", "", "D13->A13")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Fix the defender, then pass. Early or late: when would you pass?",), ("RUGBY 2-ON-1", ""),
           [("Run at his inside shoulder", ""), ("Pass once he commits", "")], ("When would you pass: early or late?", ""))
    return E
