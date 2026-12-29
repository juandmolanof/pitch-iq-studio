"""EP018 · basketball · Beat the Denial: the Backdoor Cut (W53), multisport-en."""
from epkit import *

def build():
    E = Ep("EP018", "basketball", "2026-W53", "2027-01-02", variable=dict(actors=["O2"]),
      title=("Beat the Denial: the Backdoor Cut",),
      brand="SPORT IQ · BACKDOOR CUT",
      hook=("He's denied every time. So stop fighting for the ball.",),
      cta=("Fight for the ball or go backdoor?",),
      objective=("When a defender overplays the passing lane, cut behind him to the basket",),
      problem="The wing keeps popping out further to get the ball while his defender overplays; the pass is deflected.",
      solution="Take one step out to sell it; when the defender jumps the lane, cut behind him (backdoor) for a bounce pass at the rim.",
      takeaway="The harder he denies, the more space he leaves behind him.",
      fmt="error / rewind / solution", category="off-ball offense", difficulty="beginner", score=4.3,
      hypothesis="Offensive counter to a defensive tactic: does a 'stop fighting' hook increase shares?",
      risk_notes="Needs an empty baseline area; other offensive players spaced. No made layup shown.",
      key=["O1", "O2", "X2"],
      research=[
        "Corte por la puerta de atrás (backdoor cut): cuando un defensor sobremarca al alero para negarle el pase, el alero corta por detrás de la defensa hacia el aro (fuente 1, Princeton).",
        "Fuente 2 (ejercicio de Scholar Basketball) lo resume en tres pasos: si te niegan el pase, da un paso afuera; si el defensor salta la línea de pase, corta por detrás; recibe el pase picado.",
        "Se necesita espacio en la línea de fondo; por eso el resto del ataque está abierto. No se muestra la bandeja anotada.",
      ],
      sources=[("Coach Princeton Basketball — Backdoor cut basketball drills", "https://coachprincetonbasketball.com/backdoor-cut-basketball-drill/", "When a defender overplays the wing to deny the pass, the wing cuts behind the defense to the basket."),
               ("Scholar Basketball — Backdoor cut drill (social post)", "https://www.facebook.com/scholarbasketball/posts/backdoor-cut-1-defender-denies-the-pass-take-one-step-out2-defender-jumps-the-pa/1819072859946162/", "Step out, defender jumps the pass, cut behind, bounce pass.")],
      assumptions=["Media cancha 5 contra 5 simplificada; espaciado ilustrativo."],
      glossary=[("backdoor cut", "a cut behind an overplaying defender toward the basket"), ("deny / overplay", "defending the passing lane between the ball and your player"),
                ("bounce pass", "a pass that hits the floor once before the receiver")],
      vo_notes_en=["Basketball words only."],
      handoff=["Media cancha (adaptador de EP004).", "S3: O2 se aleja más y X2 desvía el pase (sin robo completo, sin contraataque).",
               "S5: paso afuera de O2, X2 salta la línea, corte por detrás; pase picado de O1. Congelar en la recepción, antes de la bandeja."],
      qa=["X2 clearly between O1 and O2 (denial stance) at the start", "S5 cut passes behind X2 (baseline side)", "No made basket shown"],
      pub={"en": dict(titles=["Beat the denial: the backdoor cut", "Denied every time? Stop fighting for the ball"],
                      desc="Your defender overplays the pass. If you keep popping out further, the pass gets deflected. Take one step out, let him jump it, then cut behind him to the rim for a bounce pass.",
                      cover="DENIED? / *go behind him*", tags=["#basketball", "#hoops", "#basketballtips", "#basketballiq", "#sportsiq"])},
      social={"en": dict(ig="He's denied every time. So stop fighting for the ball. 🏀\n\n🔴 Keep popping out → pass deflected\n🟢 One step out → defender jumps it → cut behind him → bounce pass at the rim\n\nThe harder he denies, the more space behind him.",
                         tt="Denied? Go backdoor 🏀", yt="Beat the denial: the backdoor cut 🏀",
                         pin="Who's the best backdoor cutter you've played with? 👇")})
    p = E.p
    p("O1", "O", "Ball handler at the top", 36, 50); p("O2", "O", "Right wing (DENIED)", 60, 84)
    p("O3", "O", "Left wing (spacing)", 60, 16); p("O4", "O", "Left corner (spacing)", 92, 6); p("O5", "O", "Big at the left block", 86, 30)
    p("X1", "X", "Guards O1", 42, 50); p("X2", "X", "Overplays O2 (DENIAL)", 58, 78)
    p("X3", "X", "Guards O3", 62, 26); p("X4", "X", "Guards O4", 86, 12); p("X5", "X", "Guards O5", 84, 38)
    E.setup(holder="O1", ball=(36.6, 50), cam_target=(64, 60), fov=50, cam_type="overhead_tilted",
            cam_desc="High behind the offense at half court, tilted ~55 deg, looking toward the basket; frame x 30-100")
    E.scene("Hook: denied", 3.5, "DENIED", ("He's denied every time. So stop fighting for the ball.",), [hl(0.2, "X2", 3.3)],
            [o(0.6, 3.5, "label_chip_question", "STOP FIGHTING?", "", "O2")], move="slow push-in 5%", sfx=[(0.0, "gym ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the overplay", 4.0, "THE SETUP", ("His defender is in the passing lane, a hand in the way.",),
            [hl(0.3, "X2", 3.5)], [o(0.3, 4.0, "label_chip_orange_ring", "OVERPLAY", "", "X2"), o(1.0, 4.0, "ground_zone_green_translucent", "EMPTY BEHIND", "", "polygon:(70,56)(92,56)(92,76)(70,76)")])
    E.scene("A · Keeps popping out", 6.5, "A · FIGHT FOR IT",
            ("He keeps popping out further. The defender stays in the lane, and the pass gets deflected.",),
            [mv(0.2, "O2", (52, 92), 1.0, "pop_out"), mv(0.2, "X2", (51, 86), 1.0, "deny_stay_in_lane"),
             ball(1.0, "O1", "chest_pass", "X2", 0.5, notes="Pass to O2 is deflected by X2."), act(1.5, "deflection", "X2", 0.0, "Deflection; ball loose (no fast break shown)."),
             freeze_at(1.7, 4.8)],
            [o(1.7, 6.5, "red_x_icon_and_ring", "DEFLECTED", "", "X2")], transition="rewind_effect",
            sfx=[(1.0, "pass"), (1.5, "slap"), (1.7, "freeze click + short negative tone")])
    E.rewind(vo=("Same denial.",), section="RESET", label=("SAME DENIAL", ""), risk="Must end in the exact S2 state.")
    E.scene("B · Step out, then backdoor", 8.0, "B · BACKDOOR",
            ("Now he takes one step out. The defender jumps it, and he cuts right behind him. Bounce pass. Open at the rim.",),
            [mv(0.0, "O2", (57, 88), 0.5, "jab_step_out", "Sells the pop-out."), mv(0.1, "X2", (55, 85), 0.5, "jump_the_lane", "X2 bites."),
             mv(0.7, "O2", (84, 60), 1.2, "backdoor_cut", "Hard cut behind X2, baseline side, to the rim."), mv(0.9, "X2", (66, 74), 1.0, "turn_and_chase", "Late."),
             ball(1.3, "O1", "bounce_pass", "O2", 0.6, notes="Bounce pass leading O2 to the rim."), freeze_at(2.0, 6.0, "Freeze on the catch. No layup shown.")],
            [o(0.7, 8.0, "run_line_dashed_green", "", "", "O2 cut"), o(1.3, 1.9, "pass_line_solid_white", "", "", "O1->O2 bounce"),
             o(2.0, 8.0, "label_chip_green_check", "OPEN AT THE RIM", "", "O2")],
            transition="flash_to_freeze", sfx=[(1.3, "bounce pass"), (2.0, "freeze click")])
    E.still("Why: denial leaves space behind", 6.0, "WHY",
            ("The harder he denies the pass, the more space he leaves behind him.",),
            of=5, at=0.6, events=[hl(0.2, "X2", 5.5)],
            overlays=[o(0.2, 6.0, "label_chip_orange", "FACING THE BALL", "", "X2"), o(1.2, 6.0, "ground_zone_green_translucent", "SPACE BEHIND", "", "polygon:(66,58)(90,58)(90,80)(66,80)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Overplayed? Go backdoor. Would you fight for the ball, or go behind him?",), ("BACKDOOR CUT", ""),
           [("Overplayed? Go backdoor", ""), ("Step out, then cut behind", "")], ("Fight for the ball or go backdoor?", ""))
    return E
