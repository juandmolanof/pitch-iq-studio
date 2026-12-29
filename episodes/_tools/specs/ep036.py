"""EP036 · american_football · Beat Cover 2: The Sideline Hole (2027-W03), multisport-en."""
from epkit import *

def build():
    E = Ep("EP036", "american_football", "2027-W03", "2027-01-23", variable=dict(actors=["O9"]),
      title=("Beat Cover 2: Drop It in the Hole",),
      brand="SPORT IQ · COVER 2",
      hook=("Two deep safeties. So where's the open space?",),
      cta=("Could you spot the hole before the snap?",),
      objective=("Find the sideline hole in Cover 2: behind the flat cornerback, in front of the deep-half safety",),
      problem="The quarterback throws deep down the sideline; the deep-half safety is already there.",
      solution="The receiver releases outside and settles in the hole between the corner (sitting in the flat) and the safety (deep half); the ball is dropped in over the corner before the safety arrives.",
      takeaway="In Cover 2, throw over the corner and in front of the safety.",
      fmt="error / rewind / solution", category="pass concept vs coverage", difficulty="intermediate", score=4.1,
      hypothesis="Coverage explainer: does zone shading (who covers what) work for non-American viewers?",
      risk_notes="Show zones as simple shading; no interception or touchdown shown. Linemen pass protect behind the line of scrimmage.",
      key=["O1", "O9", "D7", "D9"],
      research=[
        "Cover 2: dos safeties profundos cubren cada uno una mitad del campo y los cornerbacks juegan las zonas cortas exteriores (flats).",
        "CoachYouths / Football Playbook Designer (fuente 1): la debilidad de banda de Cover 2 es la zona detrás del corner que juega el flat y delante del safety de la mitad profunda; una ruta corner, un 'hole shot' o un out profundo bien sincronizados la atacan.",
      ],
      sources=[("CoachYouths — Cover 2 (library)", "https://www.footballplaybookdesigner.com/library/article/cover-2", "Sideline hole: behind the flat corner, in front of the deep-half safety.")],
      assumptions=["11 contra 11 simplificado: 11 ofensivos y 10 defensivos visibles.", "Sin equipos, logos ni jugadores reales."],
      glossary=[("Cover 2", "a zone defense with two deep safeties, each covering half the field"), ("flat", "the short area near the sideline"), ("hole shot", "a throw into the gap between corner and safety")],
      vo_notes_en=["'Cover two' clearly in S2."],
      handoff=["Sombreado de zonas en S2 y S6: flat del corner (naranja claro), mitad profunda del safety (naranja), HOLE en verde.",
               "S3: ruta profunda por la banda; el safety llega; congelar con el balón en el aire (sin intercepción).",
               "S5: O9 se asienta en el hueco (x ~58, y ~93); D7 se queda en el flat; pase por encima de D7. Congelar en la recepción, sin placaje ni touchdown."],
      qa=["Zones readable in S2", "No interception, tackle or touchdown shown", "Linemen behind the line on the pass"],
      pub={"en": dict(titles=["Beat Cover 2: drop it in the hole", "Two deep safeties. Where's the open space?"],
                      desc="Against Cover 2, throwing deep down the sideline goes straight to the deep-half safety. The space is in between: behind the corner sitting in the flat and in front of the safety. Drop it in the hole.",
                      cover="2 DEEP? / *find the hole*", tags=["#americanfootball", "#nfl", "#footballiq", "#cover2", "#sportsiq"])},
      social={"en": dict(ig="Two deep safeties. So where's the open space? 🏈\n\n🔴 Deep down the sideline → the safety is already there\n🟢 Behind the corner in the flat, in front of the safety → the hole\n\nIn Cover 2, throw over the corner and in front of the safety.",
                         tt="Beat Cover 2 🏈 Find the hole.", yt="Beat Cover 2: drop it in the hole 🏈",
                         pin="Could you spot the hole before the snap? 👇")})
    p = E.p
    p("O1", "O", "Quarterback (shotgun)", 24, 50); p("O2", "O", "Running back", 24, 58)
    p("O3", "O", "Left tackle", 29, 42); p("O4", "O", "Left guard", 29, 46); p("O5", "O", "Center", 29, 50); p("O6", "O", "Right guard", 29, 54); p("O7", "O", "Right tackle", 29, 58)
    p("O8", "O", "Wide receiver left", 30, 10); p("O9", "O", "Wide receiver right (THE HOLE)", 30, 90); p("O10", "O", "Tight end", 29, 63); p("O11", "O", "Slot left", 29.5, 25)
    p("D1", "D", "Defensive end", 31.5, 40); p("D2", "D", "Defensive tackle", 31.5, 47); p("D3", "D", "Defensive tackle", 31.5, 53); p("D4", "D", "Defensive end", 31.5, 61)
    p("D5", "D", "Linebacker", 39, 44); p("D6", "D", "Linebacker", 39, 60); p("D7", "D", "Cornerback right (FLAT)", 33, 88); p("D8", "D", "Cornerback left (FLAT)", 33, 12)
    p("D9", "D", "Safety right (DEEP HALF)", 56, 72); p("D10", "D", "Safety left (DEEP HALF)", 56, 28)
    E.setup(holder="O5", ball=(29.5, 50), cam_target=(42, 70), fov=56, cam_type="all22_high", cam_desc="All-22 style: high behind the offense, ~22 m up, tilted 55 deg; frame x 14-82, right side emphasised")
    E.scene("Hook: two deep", 3.5, "WHERE?", ("Two deep safeties. So where's the open space?",),
            [hl(0.2, "D9", 3.3)], [o(0.6, 3.5, "label_chip_question", "OPEN?", "", "screen")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: Cover 2", 4.0, "THE SETUP", ("Cover two: corners sit short, each safety takes a deep half.",),
            [hl(0.3, "D7", 3.5)], [o(0.3, 4.0, "zone_shade_orange_light", "FLAT", "", "D7 zone"), o(0.9, 4.0, "zone_shade_orange", "DEEP HALF", "", "D9 zone")])
    E.scene("A · Deep down the sideline", 6.5, "A · DEEP", ("He throws deep down the sideline. The safety is already there.",),
            [ball(0.2, "O5", "snap", "O1", 0.3), mv(0.4, "O1", (20, 50), 0.6, "dropback"), mv(0.4, "O9", (76, 92), 2.4, "go_route"),
             mv(0.4, "D7", (38, 90), 0.8, "sit_in_flat"), mv(0.4, "D9", (74, 88), 2.4, "deep_half"),
             ball(1.6, "O1", "throw", None, 1.3, to=(76, 92)), freeze_at(2.2, 4.3, "Ball in the air, safety arriving. No interception.")],
            [o(1.6, 6.5, "pass_arc_white", "", "", "O1->(76,92)"), o(2.2, 6.5, "red_x_icon_and_ring", "SAFETY'S BALL", "", "D9")],
            transition="rewind_effect", sfx=[(0.2, "snap"), (1.6, "throw"), (2.2, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · The hole", 8.0, "B · THE HOLE", ("Now he settles behind the corner, in front of the safety. The ball drops in over the corner.",),
            [ball(0.2, "O5", "snap", "O1", 0.3), mv(0.4, "O1", (20, 50), 0.6, "dropback"), mv(0.4, "O9", (58, 93), 1.6, "hole_shot"),
             mv(0.4, "D7", (38, 90), 0.8, "sit_in_flat"), mv(0.6, "D9", (62, 82), 1.4, "widen_late"),
             ball(1.0, "O1", "throw", "O9", 1.0), freeze_at(2.1, 5.9, "Freeze on the catch, no tackle or touchdown.")],
            [o(0.4, 8.0, "zone_shade_green", "THE HOLE", "", "polygon:(48,84)(64,84)(64,98)(48,98)"), o(1.0, 2.0, "pass_arc_white", "", "", "O1->O9"),
             o(2.1, 8.0, "label_chip_green_check", "IN THE HOLE", "", "O9")],
            transition="flash_to_freeze", sfx=[(0.2, "snap"), (1.0, "throw"), (2.1, "catch + freeze click")])
    E.still("Why: between two jobs", 6.0, "WHY", ("The corner stays short, the safety stays deep. The space between them belongs to nobody.",),
            of=5, at=1.0, events=[hl(0.2, "D7", 2.5), hl(2.0, "D9", 3.5)],
            overlays=[o(0.2, 6.0, "zone_shade_orange_light", "SHORT", "", "D7 zone"), o(0.8, 6.0, "zone_shade_orange", "DEEP", "", "D9 zone"),
                      o(1.6, 6.0, "zone_shade_green", "NOBODY'S", "", "polygon:(48,84)(64,84)(64,98)(48,98)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Over the corner, in front of the safety. Could you spot the hole?",), ("BEAT COVER 2", ""),
           [("Over the corner", ""), ("In front of the safety", "")], ("Could you spot the hole before the snap?", ""))
    return E
