"""EP024 · tennis · The Split Step (2027-W01), multisport-en."""
from epkit import *

def build():
    E = Ep("EP024", "tennis", "2027-W01", "2027-01-09",
      title=("The Split Step: Why You're Always Late",),
      brand="SPORT IQ · SPLIT STEP",
      hook=("You're fast. So why are you always late to the ball?",),
      cta=("Do you split step on every shot?",),
      objective=("Time a split step just before the opponent hits, so the first step starts on time",),
      problem="The player is still walking back to the middle when the opponent hits, so the first step toward the ball starts late.",
      solution="Recover, then do a small split step just before the opponent makes contact, landing ready to push off toward the ball.",
      takeaway="Split step just before they hit; land ready to go either way.",
      fmt="error / rewind / solution", category="footwork / timing", difficulty="beginner", score=4.1,
      hypothesis="Timing-only lesson with little movement: does a slow-motion timing bar keep viewers as well as a tactical episode?",
      risk_notes="Timing is shown with a contact-synced bar, not a number of milliseconds. No point won or lost shown.",
      key=["PA", "PB"],
      research=[
        "Feel Tennis (fuente 1): el split step empieza una fracción de segundo antes de que el rival golpee la pelota, para aterrizar listo para salir hacia el lado correcto.",
        "No se da una cifra en milisegundos: la sincronía se muestra con una barra de tiempo ligada al golpe del rival.",
      ],
      sources=[("Feel Tennis — Timing of the split step", "https://www.feeltennis.net/split-step/", "The split step begins a split second before the opponent makes contact.")],
      assumptions=["Individuales en pista dura genérica. Sin jugadores, marcas ni torneos reales."],
      glossary=[("split step", "a small hop that lands both feet as the opponent hits"), ("first step", "the first push toward the ball"), ("recover", "move back toward the middle after your shot")],
      vo_notes_en=["S5: sync 'just before he hits' with the opponent's contact."],
      handoff=["Cámara detrás de nuestro jugador (PA). Barra de tiempo inferior: marca naranja en el golpe del rival.",
               "S3: PA sigue caminando cuando PB golpea; llega tarde. S5: split step 0,1 s antes del golpe de PB; aterriza y sale.",
               "Sin punto ganado ni perdido: congelar antes."],
      qa=["S5 split step lands as PB hits", "Ball crosses the net in both branches", "No point outcome shown"],
      pub={"en": dict(titles=["The split step: why you're always late", "You're fast. So why are you late?"],
                      desc="Being late to the ball is often a timing problem, not a speed problem. Recover, then do a small split step just before your opponent hits, and land ready to push off either way.",
                      cover="NOT SLOW / *just late*", tags=["#tennis", "#tennistips", "#tennistraining", "#sportsiq", "#tenniscoach"])},
      social={"en": dict(ig="You're fast. So why are you always late to the ball? 🎾\n\n🔴 Still walking when they hit → late first step\n🟢 Small split step just before they hit → land ready → go\n\nIt's not speed. It's timing.",
                         tt="Not slow, just late 🎾 The split step.", yt="The split step: why you're always late 🎾",
                         pin="Honest answer: do you split step on every shot? 👇")})
    p = E.p
    p("PA", "PA", "Our player", 12, 36); p("PB", "PB", "Opponent (about to hit)", 88, 40)
    E.setup(holder="PB", ball=(87.5, 41), cam_target=(40, 50), fov=50, cam_type="behind_baseline_high",
            cam_desc="Behind our player's baseline, ~6 m behind, 7 m high, looking toward +x across the net")
    E.scene("Hook: always late", 3.5, "WHY LATE?", ("You're fast. So why are you always late to the ball?",),
            [hl(0.2, "PA", 3.3)], [o(0.6, 3.5, "label_chip_question", "LATE?", "", "PA")], move="slow push-in 5%", sfx=[(0.0, "court ambience"), (3.2, "short riser 0.3 s")])
    E.scene("Setup: recovering", 3.5, "THE SETUP", ("You've just hit. Your opponent is about to hit back.",),
            [hl(0.3, "PB", 3.0)], [o(0.0, 3.5, "timing_bar", "OPPONENT HITS", "", "screen")])
    E.scene("A · Still walking", 6.5, "A · STILL WALKING", ("You're still walking when he hits. Your first step starts late, and the ball gets past you.",),
            [mv(0.0, "PA", (11, 45), 1.2, "recover_walk", "Still walking at the opponent's contact (0.6)."),
             ball(0.6, "PB", "groundstroke", None, 1.1, to=(16, 74), notes="Cross-court groundstroke."),
             mv(1.2, "PA", (13, 66), 0.8, "late_first_step"), freeze_at(2.0, 4.5, "Freeze: ball past, PA short.")],
            [o(0.6, 6.5, "timing_bar_marker_red", "STILL MOVING", "", "screen"), o(2.0, 6.5, "red_x_icon_and_ring", "LATE", "", "PA")],
            transition="rewind_effect", sfx=[(0.6, "racquet hit"), (2.0, "freeze click + short negative tone")])
    E.rewind(risk="Must end in the exact S2 state.")
    E.scene("B · Split step", 7.5, "B · SPLIT STEP", ("Now you recover, then split step just before he hits. You land ready, and your first step is on time.",),
            [mv(0.0, "PA", (11, 48), 0.4, "recover"), act(0.45, "split_step", "PA", 0.2, "Lands as PB makes contact."),
             ball(0.6, "PB", "groundstroke", "PA", 1.1, notes="Same cross-court groundstroke."),
             mv(0.7, "PA", (14, 70), 0.9, "first_step_explosive"), freeze_at(1.8, 5.7, "Freeze with PA set to hit.")],
            [o(0.45, 7.5, "timing_bar_marker_green", "SPLIT STEP", "", "screen"), o(1.8, 7.5, "label_chip_green_check", "ON TIME", "", "PA")],
            transition="flash_to_freeze", sfx=[(0.45, "soft hop"), (0.6, "racquet hit"), (1.8, "freeze click")])
    E.still("Why: timing, not speed", 6.0, "WHY", ("Same speed, same shot. The only difference is when your first step starts.",),
            of=5, at=0.7, ghosts=((3, 0.7), ["PA"]), events=[hl(0.2, "PA", 5.5)],
            overlays=[o(0.2, 6.0, "timing_bar_compare", "SAME SPEED, EARLIER START", "", "screen")],
            transition="dark_dissolve_0.4s", sfx=[(0.0, "freeze click + ambience ducks -12 dB")])
    E.rule(5.0, ("Split step just before they hit. Do you do it on every shot?",), ("THE SPLIT STEP", ""),
           [("Recover first", ""), ("Split step just before they hit", "")], ("Do you split step on every shot?", ""))
    return E
