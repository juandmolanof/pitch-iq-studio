import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docslib import build_docs
HDR = {"en": dict(title="EP004 — The Second Defender Decides the Pick-and-Roll · script_EN.md",
  lang="English (international), basketball vocabulary: 'ball handler', 'screener', 'drop', 'step up', 'roll', 'pull-up'.",
  hook="The screen worked. Why is the shot still wrong? (Codex W51 hook, verbatim)", cta="Spoken + on-screen: 'Which defender would you read first?' (Codex W51 CTA).",
  notes=["Tone: calm coach. Branch A and branch B must sound equally positive: neither defense is 'wrong', the offense just reads it.",
         "Pace ~150 wpm. Short beat after 'Rewind.' and 'Same screen.'.",
         "'The second defender' = X5, the screener's defender. Stress 'second' in S2 and S8.",
         "Basketball logic only: no 'pitch', 'pass and move', 'press' or other football words."])}
risks = {"S1": "Hook freeze is a still of S3 at 9.6 s: the shooter's contest must be readable at thumbnail size.",
 "S3": "X5 must clearly show both hands up at the handler (hedge/step up) before the shot. No made or missed shot shown.",
 "S4": "Rewind must end in the exact S2 state (screen set at (36,55.5)).",
 "S5": "X5 drops toward the rim; the pull-up space in front of him must be the green zone. Do not show the shot result.",
 "S7": "Bounce pass passes under X5's hands; O5 rolls to the rim. The screen must look legal: screener stationary from 5.2 s.",
 "S8": "Rule card two lines max."}
build_docs(sys.argv[1], HDR, risks, ["O1", "O5", "X1", "X5"], "# EP004 — The Second Defender Decides the Pick-and-Roll")
print("ok")
