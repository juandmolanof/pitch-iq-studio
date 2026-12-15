"""EP042 · rugby_union · The Grubber Behind a Rush Defence (2027-W04), multisport-en."""
from epkit import *

def build():
    E = Ep("EP042", "rugby_union", "2027-W04", "2027-01-30",
      title=("Rugby: Kick Behind a Rushing Line",),
      brand="SPORT IQ · GRUBBER KICK",
      hook=("The defence rushes up flat. Why kick instead of pass?",),
      cta=("Pass or kick: what's your call against a rush?",),
      objective=("Use a low grubber kick into the space behind a flat, rushing defensive line",),
      problem="Against a fast, flat rush defence, passing along the line gets the receiver tackled behind the gain line.",
      solution="The fly-half rolls a grubber through the line into the space behind; an onside chaser runs onto it while the rushers have to turn.",
      takeaway="If they rush up flat, the space is behind them.",
      fmt="error / rewind / solution", category="attack / kicking", difficulty="intermediate", score=4.1,
      hypothesis="Kicking as attack: does a non-obvious 'why kick?' hook work for rugby newcomers?",
      risk_notes="The chaser is behind the kicker when the ball is kicked (onside). No try shown; freeze as the chaser gathers.",
      key=["A10", "A13", "D12"],
      research=[
        "Ratel Rugby (fuente 1): un buen grubber ataca el espacio detrás de los defensores; requiere una línea defensiva plana o que sube rápido, espacio claro detrás del primer defensor y un golpe bajo y controlado.",
        "Rugby Coach Weekly (fuente 2): técnica del grubber en video.",
        "Ley del fuera de juego en el pie: el perseguidor está detrás del pateador en el momento de la patada.",
      ],
      sources=[("Ratel Rugby — Kicking in rugby, day 5: the grubber kick (post)", "https://www.facebook.com/ratelrugby/posts/-kicking-in-rugby-day-5-the-grubber-kickthe-grubber-kick-attacks-the-space-defen/1798517674911766/", "Grubber attacks the space behind a flat or rushing line."),
               ("Rugby Coach Weekly — Video: the grubber kick", "https://www.rugbycoachweekly.net/rugby-drills-and-skills/kicking-catching/video-grubber-kick/", "Grubber kick technique.")],
      assumptions=["Se muestran 3 atacantes, 3 defensores en línea y el fullback.", "Sin equipos, escudos ni jugadores reales."],
      glossary=[("grubber", "a low kick that bounces along the ground"), ("rush defence", "defenders sprinting up together to tackle early"), ("gain line", "the line the attack must cross to go forward"), ("onside", "behind the kicker when the ball is kicked")],
      vo_notes_en=["S1 curious tone."],
      handoff=["S3: la línea rival sube plana; pase a A12, que queda frenado detrás de la línea de ventaja. Congelar antes del placaje.",
               "S5: A10 patea un grubber entre D10 y D12; A13 (detrás de A10 al patear) persigue; los defensores giran. Congelar cuando A13 recoge, sin try."],
      qa=["A13 behind A10 at the kick", "No try or tackle impact shown"],
      pub={"en": dict(titles=["Rugby: kick behind a rushing line", "They rush up flat. Why kick instead of pass?"],
                      desc="Against a flat, fast rush defence, passing along the line gets your receiver smashed behind the gain line. Roll a grubber through instead: the space is behind them, and they have to turn.",
                      cover="THEY RUSH? / *kick behind*", tags=["#rugby", "#rugbyunion", "#rugbytactics", "#sportsiq", "#rugbycoaching"])},
      social={"en": dict(ig="The defence rushes up flat. Why kick instead of pass? 🏉\n\n🔴 Pass along the line → tackled behind the gain line\n🟢 Grubber through the line → onside chaser runs onto it, rushers have to turn\n\nIf they rush up flat, the space is behind them.",
                         tt="They rush up? 🏉 Kick behind them.", yt="Rugby: kick behind a rushing line 🏉",
                         pin="Pass or kick against a rush? 👇")})
    p = E.p
    p("A10", "A", "Fly-half (ON THE BALL)", 60, 45); p("A12", "A", "Inside centre", 57, 55); p("A13", "A", "Outside centre (THE CHASER)", 54, 65)
    p("D10", "D", "Rushing defender", 68, 44); p("D12", "D", "Rushing defender", 68, 55); p("D13", "D", "Rushing defender", 68, 66); p("D15", "D", "Fullback (deep)", 92, 50)
    E.setup(holder="A10", ball=(60.6, 45.5), cam_target=(72, 52), fov=56, cam_desc="High behind the attack, ~26 m behind target, 24 m high, looking toward +x (try line)")
    E.scene("Hook: why kick?", 3.5, "WHY KICK?", ("The defence rushes up flat. Why kick instead of pass?",),
            [hl(0.2, "D12", 3.3)], [o(0.6, 3.5, "line_band_orange", "FLAT LINE", "", "D10-D12-D13")], move="slow push-in 5%", sfx=[(0.0, "stadium ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: the rush", 3.5, "THE SETUP", ("Their line rushes up together. One man stays deep.",),
            [hl(0.3, "D15", 3.0)], [o(0.0, 3.5, "label_chip_orange", "RUSH", "", "D12"), o(0.6, 3.5, "label_chip_white", "ONE DEEP", "", "D15")])
    E.scene("A · Pass into the rush", 6.5, "A · PASS", ("He passes along the line. The rush arrives first, and the receiver is stopped behind the gain line.",),
            [mv(0.0, "D10", (63, 44), 0.8, "rush"), mv(0.0, "D12", (62, 55), 0.8, "rush"), mv(0.0, "D13", (63, 66), 0.8, "rush"),
             ball(0.4, "A10", "spin_pass", "A12", 0.4), mv(0.8, "D12", (60, 55), 0.4, "close"), freeze_at(1.2, 5.3, "Freeze before the tackle, behind the gain line.")],
            [o(0.0, 6.5, "gain_line_white", "GAIN LINE", "", "x 60"), o(1.2, 6.5, "red_x_icon_and_ring", "STOPPED", "", "A12")],
            transition="rewind_effect", sfx=[(0.4, "pass"), (1.2, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Grubber", 8.0, "B · GRUBBER", ("Now he rolls a grubber through the gap. His chaser runs onto it, and the rushers have to turn.",),
            [mv(0.0, "D10", (63, 44), 0.8, "rush"), mv(0.0, "D12", (63, 55), 0.8, "rush"), mv(0.0, "D13", (63, 66), 0.8, "rush"),
             ball(0.5, "A10", "grubber_kick", "A13", 1.7, notes="Low kick between D10 and D12; A13 is behind A10 at the kick."),
             mv(0.5, "A13", (79, 52), 1.7, "chase_kick"), mv(0.9, "D12", (66, 54), 0.8, "turn"), mv(0.5, "D15", (86, 50), 1.6, "come_up"),
             freeze_at(2.3, 5.7, "A13 gathers, no try.")],
            [o(0.5, 2.2, "kick_path_white", "", "", "A10->A13"), o(0.0, 8.0, "ground_zone_green_translucent", "SPACE BEHIND", "", "polygon:(68,40)(84,40)(84,62)(68,62)"),
             o(2.3, 8.0, "label_chip_green_check", "BEHIND THEM", "", "A13")],
            transition="flash_to_freeze", sfx=[(0.5, "grubber kick"), (2.3, "freeze click")])
    E.still("Why: the rush can't turn", 6.0, "WHY", ("The faster they rush up, the bigger the space behind them, and the harder it is to turn.",),
            of=5, at=0.9, events=[hl(0.2, "D12", 5.5)], overlays=[o(0.2, 6.0, "ground_zone_green_translucent", "SPACE BEHIND", "", "polygon:(68,40)(84,40)(84,62)(68,62)")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("If they rush up flat, kick behind them. Pass or kick?",), ("THE GRUBBER", ""),
           [("Flat, rushing line?", ""), ("The space is behind it", "")], ("Pass or kick: what's your call against a rush?", ""))
    return E
