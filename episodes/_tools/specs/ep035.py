"""EP035 · rugby_union · The Decoy Runner (2027-W03), multisport-en."""
from epkit import *

def build():
    E = Ep("EP035", "rugby_union", "2027-W03", "2027-01-21",
      title=("Rugby: The Runner Who Never Gets the Ball",),
      brand="SPORT IQ · DECOY RUNNER",
      hook=("His best run of the game. He never touched the ball.",),
      cta=("Would you trust the decoy, or take the easy pass?",),
      objective=("Use a decoy runner's hard line to hold a defender, then pass behind him to the runner who hits the gap",),
      problem="The carrier passes straight to the next man; the defenders drift together and make the tackle.",
      solution="The first runner attacks a hard line without the ball; the defender has to hold for him, and the pass goes behind the decoy to a runner hitting the gap.",
      takeaway="A decoy who runs like he'll get the ball makes the space for the one who does.",
      fmt="error / rewind / solution", category="attack / set play", difficulty="intermediate", score=4.15,
      hypothesis="Off-the-ball hero framing: does 'never touched the ball' get more shares than a technique hook?",
      risk_notes="The decoy must not block or change his line into a defender (obstruction); he stops short of contact. Every pass travels backward. No try shown.",
      key=["A10", "A12", "A13", "D12"],
      research=[
        "Un decoy (corredor señuelo) ataca la línea con total convicción y obliga a los defensores a decidir, creando espacio para un compañero (fuente 1, Ratel Rugby).",
        "VantaSports, jugada con señuelos (fuente 2): las líneas de carrera obligan a los defensores a decidir si siguen a los señuelos o esperan al portador; el corredor ataca el hueco que crean.",
        "Ley: el señuelo no puede obstruir a un defensor; en el video se detiene antes del contacto.",
      ],
      sources=[("Ratel Rugby — Rugby IQ: what is a decoy runner? (post)", "https://www.facebook.com/ratelrugby/posts/-rugby-iq-series-day-26what-is-a-decoy-runnernot-every-great-attacking-play-is-m/1775052760591591/", "A decoy attacks the line with full commitment, forcing defenders to decide."),
               ("VantaSports — Rugby crash ball play with decoy runners", "https://www.vantasports.ai/drills/rugby-crash-ball-play-decoy-runners-attacking-set-play", "Decoy lines force defenders to decide; the runner hits the gap they create.")],
      assumptions=["Se muestra un 3 contra 3 en el carril central; el resto queda fuera de cuadro.", "Sin equipos, escudos ni jugadores reales."],
      glossary=[("decoy runner", "a runner who attacks the line without getting the ball"), ("out the back", "a pass behind the decoy"), ("hit the gap", "run hard into the space between two defenders"), ("obstruction", "illegally blocking a defender")],
      vo_notes_en=["S1 slightly playful."],
      handoff=["S3: pase directo a A12; D12 y D13 derivan juntos; congelar antes del placaje.",
               "S5: A12 corre línea dura hacia D12 SIN balón y se detiene antes del contacto; pase por detrás a A13, que rompe entre D12 y D13. Todos los pases hacia atrás.",
               "Congelar con A13 en el hueco, sin try."],
      qa=["Every pass backward", "Decoy makes no contact with D12", "No try shown"],
      pub={"en": dict(titles=["Rugby: the runner who never gets the ball", "His best run of the game, and he never touched the ball"],
                      desc="Pass straight to the next man and the defence drifts together. Send a decoy on a hard line instead: the defender has to hold for him, and the pass behind him finds a runner hitting the gap.",
                      cover="NEVER TOUCHED IT / *made the break*", tags=["#rugby", "#rugbyunion", "#rugbycoaching", "#sportsiq", "#rugbytactics"])},
      social={"en": dict(ig="His best run of the game. He never touched the ball. 🏉\n\n🔴 Pass straight to the next man → defenders drift together → tackled\n🟢 Decoy runs a hard line → defender holds → pass behind him → runner hits the gap\n\nThe decoy makes the space.",
                         tt="Never touched the ball 🏉 The decoy runner.", yt="Rugby: the runner who never gets the ball 🏉",
                         pin="Tag the teammate who does the dirty work 👇")})
    p = E.p
    p("A10", "A", "Fly-half (ON THE BALL)", 61, 40); p("A12", "A", "Inside centre (THE DECOY)", 58, 52); p("A13", "A", "Outside centre (THE RUNNER)", 55, 62)
    p("D10", "D", "Defender", 72, 38); p("D12", "D", "Defender (held by the decoy)", 72, 50); p("D13", "D", "Defender", 72, 64)
    E.setup(holder="A10", ball=(61.6, 40.5), cam_target=(66, 52), fov=55, cam_desc="High behind the attack, ~24 m behind target, 22 m high, looking toward +x (try line)")
    E.scene("Hook: never touched it", 3.5, "THE DECOY", ("His best run of the game. He never touched the ball.",),
            [hl(0.2, "A12", 3.3)], [o(0.6, 3.5, "label_chip_question", "NO BALL?", "", "A12")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: three on three", 3.5, "THE SETUP", ("Three attackers, three defenders. No space yet.",),
            [hl(0.3, "A10", 3.0)], [o(0.0, 3.5, "count_chip_white", "3 v 3", "", "screen")])
    E.scene("A · Straight to him", 6.5, "A · OBVIOUS", ("He passes straight to the next man. The defenders drift together, and he's tackled.",),
            [mv(0.0, "A10", (63, 41), 0.4, "carry"), mv(0.0, "A12", (59, 52), 0.8, "support_run"), ball(0.4, "A10", "spin_pass", "A12", 0.4),
             mv(0.6, "D12", (66, 53), 1.0, "drift"), mv(0.6, "D13", (67, 63), 1.0, "drift"), mv(0.8, "A12", (63, 53), 0.8, "carry"),
             freeze_at(1.8, 4.7, "Freeze just before the tackle.")],
            [o(0.4, 0.8, "pass_line_solid_white", "", "", "A10->A12"), o(1.8, 6.5, "red_x_icon_and_ring", "NO SPACE", "", "A12")],
            transition="rewind_effect", sfx=[(0.4, "pass"), (1.8, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · The decoy", 8.0, "B · DECOY", ("Now he runs a hard line, like he'll get it. The defender has to hold, and the pass goes behind him into the gap.",),
            [mv(0.0, "A10", (64, 41), 0.8, "carry"), mv(0.0, "A12", (66, 48), 1.0, "decoy_hard_line", "Stops short of D12: no contact."),
             mv(0.4, "D12", (69, 49), 0.8, "hold_for_decoy"), mv(0.0, "A13", (62, 60), 1.0, "run_at_gap"), ball(0.8, "A10", "spin_pass", "A13", 0.5, notes="Out the back, behind the decoy."),
             mv(1.3, "A13", (76, 58), 1.2, "hit_the_gap"), mv(1.0, "D13", (72, 66), 0.6, "hold"), freeze_at(2.5, 5.5, "Freeze with A13 through the gap, no try.")],
            [o(0.0, 1.0, "run_line_dashed_blue", "DECOY", "", "A12 path"), o(0.8, 1.3, "pass_line_solid_white", "", "", "A10->A13"),
             o(2.5, 8.0, "label_chip_green_check", "THE GAP", "", "A13")],
            transition="flash_to_freeze", sfx=[(0.8, "pass"), (2.5, "freeze click")])
    E.still("Why: he has to respect it", 6.0, "WHY", ("If the decoy runs like he'll get the ball, the defender has to respect it. That's the gap.",),
            of=5, at=1.0, events=[hl(0.2, "D12", 5.5)], overlays=[o(0.2, 6.0, "label_chip_orange", "HELD", "", "D12"), o(1.2, 6.0, "ground_zone_green_translucent", "THE GAP", "", "polygon:(68,52)(76,52)(76,62)(68,62)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("The decoy makes the space. Trust the decoy, or take the easy pass?",), ("THE DECOY RUNNER", ""),
           [("Run like you'll get it", ""), ("Pass behind the decoy", "")], ("Would you trust the decoy, or take the easy pass?", ""))
    return E
