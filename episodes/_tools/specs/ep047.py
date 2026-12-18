"""EP047 · american_football · Four Verticals vs Cover 3 (2027-W05), multisport-en."""
from epkit import *

def build():
    E = Ep("EP047", "american_football", "2027-W05", "2027-02-04",
      title=("Four Verticals: Four Runners, Three Deep",),
      brand="SPORT IQ · FOUR VERTS",
      hook=("Three defenders deep. Four receivers running at them. Do the math.",),
      cta=("Which seam would you throw?",),
      objective=("Against Cover 3, send four receivers deep so the three deep defenders cannot cover them all; throw to the seam the middle safety leaves",),
      problem="Only the two outside receivers go deep; three deep defenders cover two routes easily and nothing is open.",
      solution="All four receivers go vertical; the middle safety can only take one seam, so the quarterback throws to the other.",
      takeaway="Three deep can't cover four: watch the middle safety and throw away from him.",
      fmt="error / rewind / solution", category="offense vs zone", difficulty="intermediate", score=4.2,
      hypothesis="'Do the math' hooks: does a numbers framing make a coverage concept easy for casual fans?",
      risk_notes="Freeze as the ball arrives; no catch-and-hit or touchdown shown.",
      key=["O10", "D9", "O1"],
      research=[
        "BlitzPlaybook, 'Football coverages explained' (fuente 1): en Cover 3 hay tres defensores profundos y cada uno cubre un tercio del campo.",
        "Discusión de conceptos de pase (fuente 2): el 'four verts' (cuatro verticales) se usa contra Cover 3, el mesh contra marca personal y el smash contra Cover 2.",
        "Deducción didáctica: cuatro rutas profundas contra tres defensores profundos; el safety del medio solo puede tomar una de las dos rutas interiores.",
      ],
      sources=[("BlitzPlaybook — Football coverages explained", "https://blitzplaybook.com/coverages", "Cover 3: three deep defenders, each covering a third."),
               ("r/MaddenUltimateTeam — Passing concepts vs coverages", "https://www.reddit.com/r/MaddenUltimateTeam/comments/vxpmy7/looking_to_better_understand_what_passing/", "Community summary: four verts against Cover 3 (community source).")],
      assumptions=["Cover 3 genérica con dos defensores de zona curl/flat. Sin equipos, logos ni jugadores reales."],
      glossary=[("Cover 3", "zone defense with three deep defenders, each guarding a third"), ("four verticals", "four receivers running straight deep routes"), ("seam", "the gap between two deep zones")],
      vo_notes_en=["S1 'do the math' with a small smile."],
      handoff=["LOS en x 30. Tercios profundos dibujados en S2 (tres franjas).",
               "S3: solo O8 y O9 van profundo; O10 y O11 hacen rutas cortas; todo cubierto. Congelar.",
               "S5: cuatro verticales; D9 se inclina hacia O11; balón a O10 por la costura. Congelar con el balón llegando."],
      qa=["Same snap and coverage in A and B", "Ball in the air at the freeze, no catch outcome", "Three deep defenders visible"],
      pub={"en": dict(titles=["Four verticals: four runners, three deep", "Three deep defenders. Four receivers. Do the math."],
                      desc="Cover 3 has three deep defenders. Send only two receivers deep and they cover them easily. Send four and the middle safety can only take one seam: throw to the other.",
                      cover="3 DEEP v 4 / *do the math*", tags=["#americanfootball", "#nfl", "#footballiq", "#quarterback", "#sportsiq"])},
      social={"en": dict(ig="Three defenders deep. Four receivers running at them. Do the math. 🏈\n\n🔴 Only two go deep → three defenders cover them easily\n🟢 All four go deep → the middle safety picks one seam → throw the other\n\nThree can't cover four.",
                         tt="3 deep v 4 receivers 🏈 Do the math.", yt="Four verticals: four runners, three deep 🏈",
                         pin="Which seam would you throw? 👇")})
    p = E.p
    p("O1", "O", "Quarterback (shotgun)", 20, 50); p("O2", "O", "Running back", 20, 57)
    for i, y in zip(range(3, 8), (42, 46, 50, 54, 58)): p(f"O{i}", "O", ["Left tackle", "Left guard", "Center", "Right guard", "Right tackle"][i-3], 29, y)
    p("O8", "O", "Wide receiver left", 30, 10); p("O11", "O", "Slot left", 29.5, 28); p("O10", "O", "Slot right", 29.5, 72); p("O9", "O", "Wide receiver right", 30, 90)
    p("D1", "D", "Defensive end", 31.5, 40); p("D2", "D", "Defensive tackle", 31.5, 47); p("D3", "D", "Defensive tackle", 31.5, 53); p("D4", "D", "Defensive end", 31.5, 60)
    p("D5", "D", "Linebacker (hook)", 38, 50); p("D10", "D", "Curl/flat left", 36, 24); p("D11", "D", "Curl/flat right", 36, 76)
    p("D7", "D", "Cornerback (deep third left)", 37, 10); p("D8", "D", "Cornerback (deep third right)", 37, 90); p("D9", "D", "Safety (deep middle third)", 55, 50)
    E.setup(holder="O5", ball=(29.5, 50), cam_target=(45, 50), fov=60, cam_type="all22_high", cam_desc="All-22 style: high behind the offense, ~24 m up; frame x 15-70, all four routes visible")
    base = lambda: [ball(0.2, "O5", "snap", "O1", 0.3), mv(0.5, "O1", (16, 50), 0.6, "drop"), mv(0.3, "O8", (60, 10), 1.8, "go_route"), mv(0.3, "O9", (60, 90), 1.8, "go_route"),
                    mv(0.3, "D7", (62, 12), 1.8, "bail_deep_third"), mv(0.3, "D8", (62, 88), 1.8, "bail_deep_third")]
    E.scene("Hook: do the math", 3.5, "DO THE MATH", ("Three defenders deep. Four receivers running at them.",),
            [hl(0.2, "D9", 3.3)], [o(0.6, 3.5, "count_chip_white", "3 v 4", "", "screen")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: Cover 3", 3.5, "THE SETUP", ("Cover 3: three defenders, each guarding a deep third.",),
            [hl(0.3, "D9", 3.0)], [o(0.0, 3.5, "deep_thirds_orange", "THIRD · THIRD · THIRD", "", "x 55-80")])
    E.scene("A · Two deep", 6.5, "A · TWO DEEP", ("Only two receivers go deep. Three defenders cover them easily.",),
            base() + [mv(0.3, "O11", (40, 18), 1.0, "out_route"), mv(0.3, "O10", (40, 82), 1.0, "out_route"), mv(0.3, "D10", (40, 20), 1.0, "flat"),
                      mv(0.3, "D11", (40, 80), 1.0, "flat"), mv(0.3, "D9", (58, 50), 1.2, "deep_middle"), freeze_at(2.2, 4.3, "Every route covered.")],
            [o(2.2, 6.5, "red_x_icon_and_ring", "ALL COVERED", "", "screen")],
            transition="rewind_effect", sfx=[(0.2, "snap"), (2.2, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Four deep", 7.5, "B · FOUR DEEP", ("Now all four go deep. The middle safety can only take one seam, so the ball goes to the other.",),
            base() + [mv(0.3, "O11", (62, 30), 1.9, "seam"), mv(0.3, "O10", (62, 70), 1.9, "seam"), mv(0.3, "D9", (60, 40), 1.5, "lean_to_seam"),
                      mv(0.3, "D10", (42, 26), 1.0, "curl_drop"), mv(0.3, "D11", (42, 74), 1.0, "curl_drop"), ball(1.9, "O1", "throw", "O10", 1.0),
                      freeze_at(2.7, 4.8, "Ball arriving in the right seam.")],
            [o(1.0, 7.5, "deep_thirds_orange", "", "", "x 55-80"), o(1.9, 2.9, "pass_arc_white", "", "", "O1->O10"), o(2.7, 7.5, "label_chip_green_check", "OPEN SEAM", "", "O10")],
            transition="flash_to_freeze", sfx=[(0.2, "snap"), (1.9, "throw"), (2.7, "freeze click")])
    E.still("Why: three can't cover four", 6.0, "WHY", ("Three can't cover four. Watch the middle safety, and throw away from him.",),
            of=5, at=1.8, events=[hl(0.2, "D9", 5.5)], overlays=[o(0.2, 6.0, "split_arrows_orange", "ONE SEAM ONLY", "", "D9")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Four deep against three. Which seam would you throw?",), ("FOUR VERTICALS", ""),
           [("Send four deep", ""), ("Throw away from the safety", "")], ("Which seam would you throw?", ""))
    return E
