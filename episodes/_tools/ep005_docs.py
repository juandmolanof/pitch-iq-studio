import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docslib import build_docs
HDR = {"en": dict(title="EP005 — Play-Action: One Step That Opens a Window · script_EN.md",
  lang="English (international), American football vocabulary: 'snap', 'handoff', 'linebacker', 'play-action', 'crosser', 'window'.",
  hook="Why did the linebacker step forward when the ball went backward? (Codex W51 hook, verbatim)", cta="Spoken + on-screen: 'Would you bite on the run fake?' (Codex W51 CTA).",
  notes=["Tone: calm analyst. 'Good defense.' in S3 is sincere: on a real run, filling the gap is correct.",
         "S5 'Run or pass? Decide now.' is followed by a 1.6 s silent prediction pause (19.4–21.0 s). Do not fill it.",
         "Pronunciation: 'play-action' = PLAY-AK-shun (stress on PLAY).",
         "American football logic only: no 'pitch', 'striker', 'offside trap'."])}
risks = {"S1": "Hook freeze = still of S6 at 19.0 s, LBs stepping forward and the ball still with the QB.",
 "S3": "Handoff at 9.2 s is a hand-to-hand exchange in the backfield, not a pass.",
 "S4": "Rewind must end in the exact S2 pre-snap state.",
 "S5": "Same handoff look as S3; the QB keeps the ball (fake). Prediction pause card stays on screen until 21.0.",
 "S6": "Throw 21.8 → catch 22.6 behind the LBs at (43.4,58.5); window highlight between LBs and safeties. No touchdown shown.",
 "S7": "Must state the limit: a disciplined linebacker may not bite; protection and coverage still matter."}
build_docs(sys.argv[1], HDR, risks, ["QB", "RB", "Z", "M", "W"], "# EP005 — Play-Action: One Step That Opens a Window")
print("ok")
