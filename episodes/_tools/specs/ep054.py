"""EP054 · tennis · Serve +1 (2027-W06), multisport-en."""
from epkit import *

def build():
    E = Ep("EP054", "tennis", "2027-W06", "2027-02-13",
      title=("Serve +1: Plan Your Next Shot",),
      brand="SPORT IQ · SERVE +1",
      hook=("Great serve. And then he hits it right back to him. Why?",),
      cta=("Do you plan your next shot before you serve?",),
      objective=("Use the serve to open the court and plan the first shot after it (the +1) into the open space",),
      problem="After a wide serve pulls the returner out of court, the server hits his next shot back to where the returner already is.",
      solution="Plan the +1 before serving: wide serve, then the first groundstroke into the open court, away from the returner.",
      takeaway="The serve opens the court; the +1 goes where he isn't.",
      fmt="error / rewind / solution", category="singles patterns", difficulty="intermediate", score=4.1,
      hypothesis="Pattern-planning lesson: does 'plan your next shot' work as a series format for tennis?",
      risk_notes="No point outcome shown; freeze as the opponent stretches. No statistics on screen.",
      key=["PA", "PB"],
      research=[
        "Targetbound Sports (fuente 1): la idea del Serve +1 es usar el saque para preparar un golpe agresivo inmediato (el '+1') y tomar el control del punto.",
        "Brain Game Tennis (fuente 2) presenta el patrón saque + derecha como un patrón central de los primeros golpes.",
        "No se muestran porcentajes ni datos de duración de punto en pantalla.",
      ],
      sources=[("Targetbound Sports — Unlock the serve +1 advantage", "https://targetboundsports.com/en/unlock-the-serve-1-advantage-research-insights", "Use the serve to set up an aggressive follow-up shot."),
               ("Brain Game Tennis — The serve plus one", "https://braingametennis.com/courses/the-serve-plus-one/", "Serve plus one forehand as a key first-four-shots pattern.")],
      assumptions=["Individuales, saque desde el lado de iguales (deuce). Sin jugadores, marcas ni torneos reales."],
      glossary=[("serve +1", "the first shot after the serve"), ("open court", "the side of the court the opponent has left"), ("wide serve", "a serve aimed toward the sideline")],
      vo_notes_en=["S6: 'where he isn't' slowly."],
      handoff=["S3: saque abierto, resto al centro, +1 de vuelta hacia PB. Congelar.",
               "S5: mismo saque y resto; +1 a la pista abierta; PB estirado. Congelar sin punto.",
               "Zona verde de 'pista abierta' en S5 y S6."],
      qa=["Same serve and return in A and B", "Ball clears the net in every shot", "No point outcome shown"],
      pub={"en": dict(titles=["Serve +1: plan your next shot", "Great serve, then right back to him. Why?"],
                      desc="A wide serve pulls the returner out of court. If your next shot goes back to where he is, the advantage is gone. Plan the +1 before you serve: wide serve, then the first shot into the open court.",
                      cover="GREAT SERVE / *then what?*", tags=["#tennis", "#tennistips", "#tennisstrategy", "#sportsiq", "#tenniscoach"])},
      social={"en": dict(ig="Great serve. And then he hits it right back to him. Why? 🎾\n\n🔴 Wide serve → next shot back to the returner → advantage gone\n🟢 Wide serve → next shot into the open court → he's stretched\n\nThe serve opens the court. The +1 goes where he isn't.",
                         tt="Great serve, then what? 🎾 Serve +1.", yt="Serve +1: plan your next shot 🎾",
                         pin="Do you plan your +1 before you serve? 👇")})
    p = E.p
    p("PA", "PA", "Our server", 10, 53); p("PB", "PB", "Returner", 89, 35)
    E.setup(holder="PA", ball=(10.5, 53), cam_target=(50, 50), fov=50, cam_type="behind_baseline_high", cam_desc="Behind the server's baseline, ~6 m behind, 8 m high, looking toward +x")
    E.scene("Hook: right back to him", 3.5, "WHY?", ("Great serve. Then he hits it right back to him.",),
            [hl(0.2, "PA", 3.3)], [o(0.6, 3.5, "label_chip_question", "THEN WHAT?", "", "PA")], move="slow push-in 5%", sfx=[(0.0, "court ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the plan", 3.5, "THE SETUP", ("A wide serve pulls him out of the court.",),
            [hl(0.3, "PB", 3.0)], [o(0.0, 3.5, "target_zone_white", "WIDE", "", "(66,24)")])
    E.scene("A · Back to him", 7.0, "A · BACK TO HIM", ("Wide serve, good return. Then he hits it right back to the returner, and the advantage is gone.",),
            [ball(0.3, "PA", "serve", "PB", 0.7), mv(0.2, "PB", (72, 18), 0.8, "stretch_wide"), mv(0.3, "PA", (12, 50), 0.7, "recover"),
             ball(1.1, "PB", "return", "PA", 0.9), mv(1.2, "PB", (84, 30), 0.9, "recover"), ball(2.1, "PA", "groundstroke", "PB", 0.9),
             freeze_at(3.0, 4.0, "PB balanced, rally neutral.")],
            [o(2.1, 3.0, "shot_line_white", "", "", "PA->PB"), o(3.0, 7.0, "red_x_icon_and_ring", "BACK TO HIM", "", "PB")],
            transition="rewind_effect", sfx=[(0.3, "serve"), (1.1, "racquet hit"), (2.1, "racquet hit"), (3.0, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Into the open court", 7.5, "B · OPEN COURT", ("Same serve, same return. Now the next shot goes into the open court, and he's stretched.",),
            [ball(0.3, "PA", "serve", "PB", 0.7), mv(0.2, "PB", (72, 18), 0.8, "stretch_wide"), mv(0.3, "PA", (12, 50), 0.7, "recover"),
             ball(1.1, "PB", "return", "PA", 0.9), mv(1.2, "PB", (82, 40), 0.9, "recover"), ball(2.1, "PA", "groundstroke", None, 0.9, to=(80, 74)),
             mv(2.2, "PB", (84, 58), 0.8, "chase"), freeze_at(3.0, 4.5, "PB stretched toward the open court.")],
            [o(1.2, 7.5, "ground_zone_green_translucent", "OPEN COURT", "", "polygon:(70,55)(90,55)(90,78)(70,78)"), o(2.1, 3.0, "shot_line_white", "", "", "PA->(80,74)"),
             o(3.0, 7.5, "label_chip_green_check", "STRETCHED", "", "PB")],
            transition="flash_to_freeze", sfx=[(0.3, "serve"), (1.1, "racquet hit"), (2.1, "racquet hit"), (3.0, "freeze click")])
    E.still("Why: plan two shots", 6.0, "WHY", ("The serve opens the court. The plus one goes where he isn't. Plan both before you serve.",),
            of=5, at=2.1, events=[hl(0.2, "PB", 5.5)], overlays=[o(0.2, 6.0, "two_step_panel", "SERVE → +1", "", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("The serve opens it, the plus one goes where he isn't. Do you plan it?",), ("SERVE +1", ""),
           [("Serve to open the court", ""), ("+1 where he isn't", "")], ("Do you plan your next shot before you serve?", ""))
    return E
