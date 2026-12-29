"""EP035 · basketball · Beat the 2-3 Zone: Flash the High Post (2027-W03), multisport-en."""
from epkit import *

def build():
    E = Ep("EP035", "basketball", "2027-W03", "2027-01-21",
      title=("Beat the 2-3 Zone: Get to the Middle",),
      brand="SPORT IQ · ZONE OFFENSE",
      hook=("They pass it around the zone for twenty seconds. Then take a bad shot.",),
      cta=("Against a zone: swing it outside or get to the middle?",),
      objective=("Against a 2-3 zone, flash a player into the high post (free-throw line) so the zone has to react from the middle",),
      problem="The offense passes the ball around the outside; the zone just shifts with every pass and nothing opens.",
      solution="A player flashes into the free-throw line between the zone's lines; when the middle defender steps up, the baseline opens.",
      takeaway="Against a zone, the ball in the middle makes everyone move.",
      fmt="error / rewind / solution", category="offense vs zone", difficulty="intermediate", score=4.15,
      hypothesis="Youth and amateur coaches face zones every week: does a zone-buster get saved by coaches?",
      risk_notes="Freeze on the pass to the open player; no score shown.",
      key=["O5", "X4", "O4"],
      research=[
        "Basketball HQ, 'How to score against a 2-3 zone' (fuente 1): la mejor forma es con movimiento del balón y de jugadores a través de la zona; quedarse quieto en el perímetro no funciona.",
        "Ron Sen, 'Attacking the 2-3 zone' (fuente 2): la regla 'DR FlaPS' de Duke incluye penetrar huecos, invertir el balón y 'flash' a los espacios abiertos.",
        "Deducción didáctica: el poste alto (línea de tiros libres) está entre las dos líneas de la zona; si el central sube, queda libre la línea de fondo.",
      ],
      sources=[("Basketball HQ — How to score against a 2-3 zone", "https://www.basketballhq.com/how-to-score-against-a-2-3-zone-in-basketball-2", "Ball movement and player movement through the zone; standing around the perimeter doesn't work."),
               ("Ron Sen Basketball — Attacking the 2-3 zone", "https://ronsenbasketball.blogspot.com/2022/06/attacking-2-3-zone.html", "Duke's DR FlaPS: drive gaps, reverse the ball, flash to open spaces.")],
      assumptions=["Media cancha genérica (adaptador de EP004). Sin equipos ni jugadores reales."],
      glossary=[("2-3 zone", "two defenders up top, three along the baseline, each guarding an area"), ("high post", "the area around the free-throw line"), ("flash", "cut quickly into an open space to receive")],
      vo_notes_en=["S1 slightly exasperated."],
      handoff=["Media cancha. Zona 2-3 dibujada con áreas naranjas en S2.",
               "S3: pases por fuera O1 -> O2 -> O1 -> O3; la zona se desplaza; tiro forzado. Congelar antes del tiro.",
               "S5: O5 se cuela al tiro libre; O1 le pasa; X4 sube; O5 pasa a O4 libre en la línea de fondo. Congelar en la recepción."],
      qa=["Same start in A and B", "No score shown", "Zone shape readable at a glance"],
      pub={"en": dict(titles=["Beat the 2-3 zone: get to the middle", "20 seconds of passing outside, then a bad shot"],
                      desc="Passing around the outside of a 2-3 zone just makes it shift. Flash a player into the free-throw line, between its lines: when the middle defender steps up, the baseline opens.",
                      cover="ZONE? / *get to the middle*", tags=["#basketball", "#zonedefense", "#hoops", "#basketballcoach", "#sportsiq"])},
      social={"en": dict(ig="They pass it around the zone for twenty seconds. Then take a bad shot. 🏀\n\n🔴 Pass around the outside → the zone just shifts\n🟢 Flash to the free-throw line → the middle steps up → baseline open\n\nAgainst a zone, get the ball to the middle.",
                         tt="Stuck against a zone? 🏀 Get to the middle.", yt="Beat the 2-3 zone: get to the middle 🏀",
                         pin="Against a zone: swing it or get to the middle? 👇")})
    p = E.p
    p("O1", "O", "Point guard", 50, 50); p("O2", "O", "Wing left", 66, 12); p("O3", "O", "Wing right", 66, 88)
    p("O4", "O", "Forward (baseline left)", 90, 22); p("O5", "O", "Forward (THE FLASH)", 88, 76)
    p("X1", "X", "Zone top left", 62, 40); p("X2", "X", "Zone top right", 62, 60); p("X3", "X", "Zone baseline left", 80, 24)
    p("X4", "X", "Zone middle", 82, 50); p("X5", "X", "Zone baseline right", 80, 76)
    E.setup(holder="O1", ball=(50.5, 50), cam_target=(72, 50), fov=54, cam_type="overhead_tilted", cam_desc="Overhead tilted from the top of the key, ~11 m high, whole half court in frame")
    E.scene("Hook: twenty seconds", 3.5, "WHY?", ("They pass it around the zone. Then take a bad shot.",),
            [hl(0.2, "O1", 3.3)], [o(0.6, 3.5, "label_chip_question", "THEN WHAT?", "", "screen")], move="slow push-in 5%", sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the 2-3", 3.5, "THE SETUP", ("A 2-3 zone. Two up top, three along the baseline.",),
            [hl(0.3, "X4", 3.0)], [o(0.0, 3.5, "zone_areas_orange", "2-3", "", "defense")])
    E.scene("A · Around the outside", 7.0, "A · OUTSIDE", ("They swing it around the outside. The zone just shifts with every pass.",),
            [ball(0.3, "O1", "chest_pass", "O2", 0.5), mv(0.3, "X1", (66, 22), 0.6, "shift"), mv(0.3, "X3", (82, 16), 0.6, "shift"),
             ball(1.1, "O2", "chest_pass", "O1", 0.5), mv(1.1, "X1", (62, 40), 0.6, "shift"), mv(1.1, "X3", (80, 24), 0.6, "shift"),
             ball(1.9, "O1", "chest_pass", "O3", 0.5), mv(1.9, "X2", (66, 78), 0.6, "shift"), mv(1.9, "X5", (82, 84), 0.6, "shift"),
             freeze_at(2.6, 4.4, "O3 contested, nothing open.")],
            [o(2.6, 7.0, "red_x_icon_and_ring", "NOTHING OPEN", "", "O3")],
            transition="rewind_effect", sfx=[(0.3, "pass"), (1.1, "pass"), (1.9, "pass"), (2.6, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Flash the middle", 8.0, "B · THE MIDDLE", ("Now one player flashes to the free-throw line. The middle defender steps up, and the baseline opens.",),
            [mv(0.2, "O5", (62, 52), 1.0, "flash_high_post"), ball(1.2, "O1", "chest_pass", "O5", 0.4), mv(1.4, "X4", (70, 51), 0.5, "step_up"),
             mv(1.4, "O4", (88, 34), 0.5, "slide_baseline"), ball(2.0, "O5", "bounce_pass", "O4", 0.5), freeze_at(2.6, 5.4, "O4 open under the rim.")],
            [o(0.2, 1.2, "run_line_dashed_blue", "FLASH", "", "O5 path"), o(1.2, 1.6, "pass_line_solid_white", "", "", "O1->O5"), o(2.0, 2.5, "pass_line_solid_white", "", "", "O5->O4"),
             o(2.6, 8.0, "label_chip_green_check", "BASELINE OPEN", "", "O4")],
            transition="flash_to_freeze", sfx=[(1.2, "pass"), (2.0, "pass"), (2.6, "freeze click")])
    E.still("Why: the middle moves everyone", 6.0, "WHY", ("A ball in the middle forces the zone to choose. Whoever steps up leaves someone behind.",),
            of=5, at=1.6, events=[hl(0.2, "X4", 5.5)], overlays=[o(0.2, 6.0, "arrow_orange", "STEPS UP", "", "X4"), o(1.0, 6.0, "label_chip_white", "LEFT BEHIND", "", "O4")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Against a zone, get the ball to the middle. Swing it or flash?",), ("BEAT THE ZONE", ""),
           [("Flash to the free-throw line", ""), ("Make the middle step up", "")], ("Against a zone: swing it outside or get to the middle?", ""))
    return E
