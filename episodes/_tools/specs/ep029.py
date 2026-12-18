"""EP029 · american_football · Outside Zone: Press, Then Cut Back (2027-W02), multisport-en."""
from epkit import *

def build():
    E = Ep("EP029", "american_football", "2027-W02", "2027-01-14",
      title=("Outside Zone: Why He Cuts Back",),
      brand="SPORT IQ · OUTSIDE ZONE",
      hook=("The whole defense runs one way. So why run with them?",),
      cta=("Running backs: bounce it or cut it back?",),
      objective=("On outside zone, the running back presses the edge to make the defense flow, then cuts back into the lane they leave behind",),
      problem="The whole defense flows toward the play side and the running back keeps running wide into the pursuit and the edge defender.",
      solution="The back presses the edge, sees the defenders overflow, plants and cuts back through the backside lane.",
      takeaway="Press the edge; if they all flow, the space is behind them.",
      fmt="error / rewind / solution", category="offense / run game", difficulty="intermediate", score=4.2,
      hypothesis="Run-game episode: do AF viewers engage with a running back decision as much as with passing concepts?",
      risk_notes="No tackle or touchdown shown; freeze in the open lane. Blocks are simplified.",
      key=["O2", "D4", "D6"],
      research=[
        "CFB Track, 'Outside zone / stretch' (fuente 1): la zona exterior estira el frente defensivo, crea carriles de corte hacia atrás y exige disciplina en el borde.",
        "1footballgeek, 'The basics (running game)' (fuente 2): las dos variantes de zona son la interior y la exterior ('stretch').",
        "Deducción didáctica: si toda la defensa persigue hacia el lado de la jugada, el espacio queda detrás de ella.",
      ],
      sources=[("CFB Track — Outside zone / stretch play guide", "https://cfbtrack.com/football-plays/run-plays/outside-zone-stretch", "Outside zone stretches the front and creates cutback lanes."),
               ("1footballgeek — The basics (running game)", "https://1footballgeek.wordpress.com/2012/03/26/the-basics-running-game/", "Inside zone and outside zone ('stretch') as the main zone runs.")],
      assumptions=["11 contra 11 simplificado; bloqueos de zona esquematizados. Sin equipos, logos ni jugadores reales."],
      glossary=[("outside zone", "a run where the whole line steps the same way to stretch the defense sideways"), ("cutback", "the runner plants and cuts back against the flow"), ("press the edge", "run at the outside to make defenders commit")],
      vo_notes_en=["S5: 'plants, and cuts back' with a beat on 'plants'."],
      handoff=["LOS en x 30. Flechas grises de flujo defensivo hacia la derecha en S3 y S5.",
               "S3: O2 sigue por fuera hacia D4 y la persecución. Congelar antes del contacto.",
               "S5: O2 aprieta el borde, planta y corta hacia atrás por el carril abierto. Congelar en el carril."],
      qa=["Same snap, handoff and flow in A and B", "No tackle shown", "Blocks simplified but plausible"],
      pub={"en": dict(titles=["Outside zone: why he cuts back", "The whole defense runs one way. Why run with them?"],
                      desc="Outside zone stretches the defense sideways. If the running back keeps going wide, he runs into the pursuit. Press the edge, and when everyone flows, plant and cut back into the space they left.",
                      cover="THEY ALL FLOW / *cut back*", tags=["#americanfootball", "#nfl", "#footballiq", "#runningback", "#sportsiq"])},
      social={"en": dict(ig="The whole defense runs one way. So why run with them? 🏈\n\n🔴 Keep running wide → straight into the pursuit\n🟢 Press the edge, plant, cut back → into the lane they left\n\nIf they all flow, the space is behind them.",
                         tt="They all flow? 🏈 Cut back.", yt="Outside zone: why he cuts back 🏈",
                         pin="Running backs: bounce it or cut it back? 👇")})
    p = E.p
    p("O1", "O", "Quarterback (under center)", 27, 50); p("O2", "O", "Running back (YOU)", 22, 50)
    for i, y in zip(range(3, 8), (42, 46, 50, 54, 58)): p(f"O{i}", "O", ["Left tackle", "Left guard", "Center", "Right guard", "Right tackle"][i-3], 29, y)
    p("O8", "O", "Wide receiver left", 30, 10); p("O9", "O", "Wide receiver right", 30, 90); p("O11", "O", "Tight end right", 29, 62)
    p("D1", "D", "Backside defensive end", 31.5, 38); p("D2", "D", "Defensive tackle", 31.5, 46); p("D3", "D", "Defensive tackle", 31.5, 54); p("D4", "D", "Edge defender", 31.5, 66)
    p("D5", "D", "Linebacker", 37, 46); p("D6", "D", "Linebacker", 37, 58); p("D7", "D", "Cornerback left", 36, 10); p("D8", "D", "Cornerback right", 36, 90); p("D9", "D", "Safety", 48, 52)
    E.setup(holder="O5", ball=(29.5, 50), cam_target=(32, 54), fov=54, cam_type="all22_high", cam_desc="All-22 style: high behind the offense, ~20 m up, tilted 55 deg; frame x 15-50")
    def start():
        ev = [ball(0.2, "O5", "snap", "O1", 0.2), mv(0.3, "O1", (26, 55), 0.4, "reverse_pivot"), mv(0.2, "O2", (26, 57), 0.6, "aim_outside"),
              ball(0.7, "O1", "handoff", "O2", 0.2)]
        for i, y in zip(range(3, 8), (42, 46, 50, 54, 58)): ev.append(mv(0.2, f"O{i}", (30, y + 6), 0.8, "zone_step"))
        ev += [mv(0.2, "O11", (30, 68), 0.8, "reach_block"), mv(0.3, "D2", (31, 57), 1.0, "flow"), mv(0.3, "D3", (31, 63), 1.0, "flow"),
               mv(0.3, "D5", (36, 60), 1.2, "flow"), mv(0.3, "D6", (35, 70), 1.2, "flow"), mv(0.3, "D4", (31, 72), 0.8, "set_edge"), mv(0.3, "D1", (31, 44), 1.0, "chase")]
        return ev
    E.scene("Hook: everyone one way", 3.5, "WHY?", ("The whole defense runs one way. So why run with them?",),
            [hl(0.2, "O2", 3.3)], [o(0.6, 3.5, "arrow_orange", "FLOW", "", "defense")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: outside zone", 3.5, "THE SETUP", ("Outside zone: the whole line steps right together.",),
            [hl(0.3, "O2", 3.0)], [o(0.3, 3.5, "arrow_blue", "STRETCH", "", "line")])
    E.scene("A · Keeps going wide", 7.0, "A · WIDE", ("Everyone flows, and he keeps going wide. Straight into the pursuit.",),
            start() + [mv(0.9, "O2", (33, 74), 1.1, "bounce_outside"), freeze_at(2.1, 4.9, "O2 meets the edge and the flow.")],
            [o(0.3, 1.5, "flow_arrows_grey", "", "", "defense"), o(2.1, 7.0, "red_x_icon_and_ring", "INTO THE PURSUIT", "", "O2")],
            transition="rewind_effect", sfx=[(0.2, "snap"), (2.1, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Press, then cut back", 7.5, "B · CUT BACK", ("Now he presses the edge, sees them overflow, plants, and cuts back into the lane they left.",),
            start() + [mv(0.9, "O2", (29, 62), 0.5, "press_edge"), mv(1.4, "O2", (36, 47), 1.0, "plant_and_cutback"), mv(1.0, "O3", (31, 42), 0.8, "cut_off_block"),
                       freeze_at(2.5, 5.0, "O2 in the backside lane.")],
            [o(0.3, 1.5, "flow_arrows_grey", "", "", "defense"), o(1.4, 2.4, "run_line_dashed_blue", "", "", "O2 path"), o(2.5, 7.5, "label_chip_green_check", "THE LANE THEY LEFT", "", "O2")],
            transition="flash_to_freeze", sfx=[(0.2, "snap"), (2.5, "freeze click")])
    E.still("Why: the space is behind them", 6.0, "WHY", ("Pressing the edge makes them commit. Once they all flow, the space is behind them.",),
            of=5, at=1.4, events=[hl(0.2, "O2", 5.5)], overlays=[o(0.2, 6.0, "ground_zone_green_translucent", "CUTBACK LANE", "", "polygon:(32,42)(40,42)(40,54)(32,54)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Press the edge, then read the flow. Bounce it or cut it back?",), ("CUT IT BACK", ""),
           [("Press the edge first", ""), ("They all flow? Cut back", "")], ("Running backs: bounce it or cut it back?", ""))
    return E
