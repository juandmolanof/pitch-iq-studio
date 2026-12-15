"""EP041 · formula_1 · The Safety Car Pit Stop (2027-W04), multisport-en. Schematic, no numbers."""
from epkit import *

def build():
    E = Ep("EP041", "formula_1", "2027-W04", "2027-01-28",
      title=("F1: Why Everyone Pits Under the Safety Car",),
      brand="SPORT IQ · F1 SAFETY CAR",
      hook=("The safety car comes out. Why does everyone dive into the pits?",),
      cta=("Pit or stay out: what would you call?",),
      objective=("Understand why a pit stop under the safety car costs less time relative to cars on track",),
      problem="Under green flag, the car that pits drives the pit lane at limited speed while rivals race at full speed; it rejoins far behind.",
      solution="Under the safety car, rivals on track are slow too, while the pit lane takes about the same time; the relative loss is much smaller.",
      takeaway="A pit stop costs less when everyone else is slow.",
      fmt="comparison A/B", category="race strategy", difficulty="beginner", score=4.2, illustrative=True,
      hypothesis="Strategy explainer with two bars: does a relative 'time lost' bar work without numbers?",
      risk_notes="No real numbers: the time-lost bars are proportional sketches with a visible ILLUSTRATIVE tag. The pit lane stays open when the safety car is deployed (sources); the exact gain varies by race.",
      key=["CA", "CB"],
      research=[
        "Formula 1, 'Anatomy of a pit stop' (fuente 1): cada equipo calcula su 'pit-loss time' (tiempo perdido al entrar a boxes) en los libres.",
        "Video explicativo 'How do you get a free pit stop under the Safety Car' (fuente 2): con safety car o VSC los coches en pista van más lento, así que la parada cuesta menos tiempo relativo.",
        "Las barras de tiempo perdido son ILUSTRATIVAS (sin cifras) y llevan esa etiqueta en pantalla (regla de Juan).",
      ],
      sources=[("Formula 1 — Anatomy of a pit stop", "https://www.formula1.com/en/latest/article/anatomy-of-a-pit-stop-how-do-f1-teams-service-their-cars-in-less-than-two.5p9LNdd8XJdvP4mRsXoGsB", "Teams calculate their pit-loss time in practice."),
               ("How do you get a 'free pit stop' under the Safety Car in F1? (video)", "https://www.youtube.com/watch?v=YWE85TuXf5I", "Under SC/VSC a stop costs less time relative to the field.")],
      assumptions=["Mapa esquemático: recta principal y carril de boxes paralelos; no es un circuito real.", "Dos coches genéricos; el safety car se muestra como un chip, no como coche."],
      glossary=[("safety car", "a car that leads the field at reduced speed after an incident"), ("pit lane", "the lane where cars stop for tyres; it has a speed limit"), ("pit loss", "the time a stop costs compared with staying on track")],
      vo_notes_en=["Calm; stress 'everyone else is slow'."],
      handoff=["Mapa: recta principal en y 70 (x 10-95), carril de boxes en y 80 (x 20-80).",
               "Barras de 'TIME LOST' con etiqueta ILLUSTRATIVE en S3, S5 y S6; sin números.",
               "S5: chip amarillo 'SAFETY CAR' y CB lento en pista; CA hace la misma parada y vuelve delante de CB (caso ilustrativo)."],
      qa=["Time-lost bars carry the ILLUSTRATIVE tag", "Pit lane sequence identical in A and B", "No real teams or circuit"],
      pub={"en": dict(titles=["F1: why everyone pits under the safety car", "Safety car out: why does everyone dive into the pits?"],
                      desc="A pit stop costs roughly the same time in the pit lane. Under green flag, your rivals race at full speed meanwhile; under the safety car, they're slow too. So the stop costs much less relative to the field.",
                      cover="SAFETY CAR / *cheap stop*", tags=["#f1", "#formula1", "#f1strategy", "#motorsport", "#sportsiq"])},
      social={"en": dict(ig="The safety car comes out. Why does everyone dive into the pits? 🟡\n\n🔴 Green flag: you crawl down the pit lane, rivals race at full speed → big loss\n🟢 Safety car: rivals are slow too → much smaller loss\n\nA stop costs less when everyone else is slow. (Bars are illustrative.)",
                         tt="Safety car = cheap pit stop 🟡 Here's why.", yt="F1: why everyone pits under the safety car 🏎️",
                         pin="Pit or stay out: what would you call? 👇")})
    p = E.p
    p("CA", "TA", "Car A: the car that pits (blue)", 25, 70); p("CB", "TB", "Car B: stays out (orange)", 15, 70)
    E.setup(cam_target=(50, 70), fov=0, cam_type="schematic_topdown", cam_desc="Top-down schematic: main straight and pit lane; time-lost bar below")
    E.scene("Hook: everyone pits", 3.5, "WHY?", ("Safety car out. Why does everyone dive into the pits?",),
            [hl(0.2, "CA", 3.3)], [o(0.6, 3.5, "flag_chip_yellow", "SAFETY CAR", "", "screen")], move="static", sfx=[(0.0, "minimal electronic pulse"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: pit lane", 3.5, "THE SETUP", ("The pit lane has a speed limit. Stops cost time.",),
            [hl(0.3, "CA", 3.0)], [o(0.0, 3.5, "pit_lane_highlight", "PIT LANE", "", "y 80")])
    E.scene("A · Green flag", 7.5, "A · GREEN FLAG", ("Under green flag, he crawls down the pit lane while his rival races. He rejoins far behind.",),
            [mv(0.2, "CA", (30, 80), 0.4, "pit_entry"), mv(0.6, "CA", (50, 80), 1.2, "pit_lane_limit"), act(1.8, "pit_stop", "CA", 0.6),
             mv(2.4, "CA", (75, 80), 1.4, "pit_lane_limit"), mv(3.8, "CA", (80, 70), 0.4, "pit_exit"), mv(0.2, "CB", (95, 70), 3.2, "race_speed"),
             freeze_at(4.3, 3.2, "CA rejoins far behind CB.")],
            [o(0.2, 7.5, "time_lost_bar_red", "TIME LOST · ILLUSTRATIVE", "", "screen"), o(4.3, 7.5, "red_x_icon_and_ring", "FAR BEHIND", "", "CA")],
            transition="rewind_effect", sfx=[(1.8, "air guns"), (4.3, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Safety car", 8.0, "B · SAFETY CAR", ("Under the safety car, everyone else is slow too. Same stop, much less lost, and here he rejoins ahead.",),
            [mv(0.2, "CA", (30, 80), 0.4, "pit_entry"), mv(0.6, "CA", (50, 80), 1.2, "pit_lane_limit"), act(1.8, "pit_stop", "CA", 0.6),
             mv(2.4, "CA", (75, 80), 1.4, "pit_lane_limit"), mv(3.8, "CA", (80, 70), 0.4, "pit_exit"), mv(0.2, "CB", (72, 70), 4.0, "safety_car_speed"),
             freeze_at(4.3, 3.7, "CA rejoins just ahead of CB (illustrative case).")],
            [o(0.0, 8.0, "flag_chip_yellow", "SAFETY CAR", "", "screen"), o(0.2, 8.0, "time_lost_bar_green", "TIME LOST · ILLUSTRATIVE", "", "screen"),
             o(4.3, 8.0, "label_chip_green_check", "STILL AHEAD", "", "CA")],
            transition="flash_to_freeze", sfx=[(1.8, "air guns"), (4.3, "freeze click")])
    E.still("Why: relative time", 6.0, "WHY", ("The stop takes the same time. What changes is how far everyone else goes meanwhile.",),
            of=5, at=4.2, ghosts=((3, 4.2), ["CB"]), events=[hl(0.2, "CB", 5.5)],
            overlays=[o(0.2, 6.0, "two_bars_compare", "GREEN vs SAFETY CAR · ILLUSTRATIVE", "", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + music ducks -12 dB")])
    E.rule(5.0, ("A stop costs less when everyone else is slow. Pit or stay out?",), ("SAFETY CAR STOP", ""),
           [("Same time in the pit lane", ""), ("Rivals slow = smaller loss", "")], ("Pit or stay out: what would you call?", ""))
    return E
