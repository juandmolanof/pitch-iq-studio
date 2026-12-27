"""EP023 · american_football · The RPO: Read One Defender (2027-W01), multisport-en."""
from epkit import *

def build():
    E = Ep("EP023", "american_football", "2027-W01", "2027-01-07", variable=dict(actors=["D6"]),
      title=("The RPO: One Defender, Two Jobs",),
      brand="SPORT IQ · RPO",
      hook=("Run or pass? The quarterback lets one defender decide.",),
      cta=("Which read would you make?",),
      objective=("Understand a run-pass option: the quarterback reads one conflict defender after the snap",),
      problem="One linebacker is responsible for both the run and the short pass zone behind him.",
      solution="RPO: the offense runs inside zone and a quick slant together; the quarterback watches that linebacker and does the opposite of what he does.",
      takeaway="Read the defender with two jobs; whatever he picks, take the other.",
      fmt="two branches (rewind)", category="offensive concept", difficulty="intermediate", score=4.25,
      hypothesis="Read-one-defender explainer: does a single highlighted defender make a complex concept watchable for non-American audiences?",
      risk_notes="Linemen stay within 1 yd of the line of scrimmage on the pass branch (ineligible-downfield rules differ by level). No tackle, touchdown or interception shown.",
      key=["O1", "O2", "O8", "D6"],
      research=[
        "RPO (run-pass option): jugada que combina carrera y pase; el quarterback decide después del snap leyendo a un defensor en conflicto, a menudo un linebacker (fuente 1).",
        "NFL Analytic (fuente 2) lo explica igual: el defensor leído no puede defender la carrera y el pase a la vez.",
        "El video simplifica a una sola lectura (linebacker lado derecho) y dos ramas que empiezan del mismo estado.",
      ],
      sources=[("Coaching Football Insights — RPO football: the complete guide", "https://www.coachingfootballinsights.com/post/rpo-football-the-complete-guide-to", "Post-snap read of a conflict defender."),
               ("NFL Analytic — Explainer: run-pass option", "https://nflanalytic.com/explainer-rpo-run-pass-option.html", "The read defender can't defend both.")],
      assumptions=["11 contra 11 simplificado: se dibujan 11 ofensivos y 8 defensivos visibles.", "Sin equipos, logos ni jugadores reales."],
      glossary=[("RPO", "run-pass option: the QB chooses run or pass after the snap"), ("conflict defender", "a defender responsible for two things at once"),
                ("inside zone", "a basic run play between the tackles"), ("slant", "a quick route cutting inside")],
      vo_notes_en=["Say 'R-P-O' as letters."],
      handoff=["Ventana de 50 yardas. LOS en x 30. D6 es el ÚNICO defensor resaltado (anillo naranja) durante todo el video.",
               "S3: D6 sube a la carrera; el QB retira el balón y lanza el slant detrás de D6. Linieros nunca más allá de x 32 antes del pase.",
               "S5: mismo inicio; D6 retrocede a la zona del slant; el QB entrega al corredor. Congelar sin placaje."],
      qa=["Both branches start from the same state", "Pass branch: linemen at x <= 32 at the throw", "No tackle, touchdown or interception shown"],
      pub={"en": dict(titles=["The RPO: one defender, two jobs", "Run or pass? He lets one defender decide"],
                      desc="In an RPO the quarterback doesn't decide before the snap. He watches one defender who has two jobs: stop the run and cover the short pass. If he steps up, throw behind him. If he drops, hand it off.",
                      cover="RUN OR PASS? / *he decides*", tags=["#americanfootball", "#nfl", "#footballiq", "#rpo", "#sportsiq"])},
      social={"en": dict(ig="Run or pass? The quarterback lets one defender decide. 🏈\n\n👀 Watch the linebacker with two jobs\n➡️ He steps up for the run → throw behind him\n⬅️ He drops into coverage → hand it off\n\nWhatever he picks, take the other.",
                         tt="Run or pass? 🏈 One defender decides.", yt="The RPO: one defender, two jobs 🏈",
                         pin="Which read would you make? Run or pass? 👇")})
    p = E.p
    p("O1", "O", "Quarterback (shotgun)", 24, 50); p("O2", "O", "Running back", 24, 58)
    p("O3", "O", "Left tackle", 29, 42); p("O4", "O", "Left guard", 29, 46); p("O5", "O", "Center", 29, 50)
    p("O6", "O", "Right guard", 29, 54); p("O7", "O", "Right tackle", 29, 58)
    p("O8", "O", "Slot receiver (SLANT)", 29.5, 72); p("O9", "O", "Wide receiver right", 30, 88); p("O10", "O", "Wide receiver left", 30, 12); p("O11", "O", "Tight end left", 29, 37)
    p("D1", "D", "Defensive end", 31.5, 40); p("D2", "D", "Defensive tackle", 31.5, 47); p("D3", "D", "Defensive tackle", 31.5, 53); p("D4", "D", "Defensive end", 31.5, 60)
    p("D5", "D", "Middle linebacker", 39, 48); p("D6", "D", "Linebacker (THE READ)", 38, 66); p("D7", "D", "Cornerback right", 36, 88); p("D8", "D", "Safety", 52, 55)
    E.setup(holder="O5", ball=(29.5, 50), cam_target=(32, 58), fov=52, cam_type="all22_high",
            cam_desc="All-22 style: high behind the offense, ~20 m up, tilted 55 deg, looking toward +x; frame x 14-56")
    E.scene("Hook: one defender decides", 3.5, "RUN OR PASS?", ("Run or pass? The quarterback lets one defender decide.",),
            [hl(0.2, "D6", 3.3)], [o(0.6, 3.5, "label_chip_question", "HE DECIDES", "", "D6")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: two jobs", 4.0, "THE SETUP", ("This linebacker has two jobs: stop the run, and cover the slant.",),
            [hl(0.3, "D6", 3.5)], [o(0.3, 4.0, "split_arrows_orange", "RUN OR SLANT?", "", "D6"), o(0.8, 4.0, "label_chip_white", "SLANT", "", "O8")])
    E.scene("A · He steps up", 6.5, "A · HE STEPS UP", ("He steps up to stop the run. So the quarterback pulls it and throws behind him.",),
            [ball(0.2, "O5", "snap", "O1", 0.3), mv(0.3, "O2", (25, 52), 0.6, "mesh"), mv(0.3, "D6", (34, 58), 0.7, "fill_run"),
             mv(0.4, "O8", (37, 62), 1.2, "slant"), mv(0.9, "O2", (30, 47), 0.8, "fake_run", "No ball: the QB pulled it."),
             mv(0.4, "O6", (31.5, 54), 1.0, "run_block"), mv(0.4, "O7", (31.5, 58), 1.0, "run_block"), mv(0.4, "D3", (31, 53), 0.6, "engage"),
             ball(1.2, "O1", "throw", "O8", 0.4, notes="Quick throw behind D6."), freeze_at(1.8, 4.7, "Freeze on the catch, no tackle.")],
            [o(0.3, 1.0, "arrow_orange", "", "", "D6 -> run"), o(1.2, 1.6, "pass_line_solid_white", "", "", "O1->O8"),
             o(1.8, 6.5, "label_chip_green_check", "THROW BEHIND HIM", "", "O8")],
            transition="rewind_effect", sfx=[(0.2, "snap"), (1.2, "throw"), (1.8, "catch + freeze click")], risk="Linemen at x <= 32 at the throw.")
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · He drops", 7.0, "B · HE DROPS", ("Same play. This time he drops to cover the slant. So the quarterback hands it off.",),
            [ball(0.2, "O5", "snap", "O1", 0.3), mv(0.3, "O2", (25, 52), 0.6, "mesh"), mv(0.3, "D6", (40, 63), 0.7, "drop_to_slant"),
             mv(0.4, "O8", (37, 62), 1.2, "slant"), ball(0.9, "O1", "handoff", "O2", 0.2),
             mv(0.4, "O6", (31.5, 54), 1.0, "run_block"), mv(0.4, "O7", (31.5, 58), 1.0, "run_block"), mv(0.4, "D3", (31, 53), 0.6, "engage"),
             mv(1.1, "O2", (36, 56), 1.0, "inside_zone"), freeze_at(2.1, 4.9, "Freeze as the running back gets past the line, no tackle.")],
            [o(0.3, 1.0, "arrow_orange", "", "", "D6 -> slant"), o(2.1, 7.0, "label_chip_green_check", "HAND IT OFF", "", "O2")],
            transition="flash_to_freeze", sfx=[(0.2, "snap"), (0.9, "handoff"), (2.1, "freeze click")])
    E.still("Why: whatever he picks", 6.0, "WHY", ("One defender, two jobs. Whatever he picks, the quarterback takes the other.",),
            of=5, at=1.0, ghosts=((3, 1.0), ["D6"]), events=[hl(0.2, "D6", 5.5)],
            overlays=[o(0.2, 6.0, "split_arrows_orange", "RUN OR SLANT?", "", "D6")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Read the defender with two jobs. Which read would you make?",), ("THE RPO", ""),
           [("Read one defender", ""), ("He picks one, you take the other", "")], ("Which read would you make?", ""))
    return E
