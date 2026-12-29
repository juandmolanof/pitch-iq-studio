import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docslib import build_docs
HDR = {"en": dict(title="EP006 — The Undercut: Pass Without Overtaking on Track · script_EN.md",
  lang="English (international), F1 vocabulary: 'pit', 'pit lane', 'tyres' (UK spelling), 'out-lap', 'dirty air', 'clean air', 'cover'.",
  hook="Both cars pit. The one behind comes out ahead. How? (adapted from Codex hook 'How can the car behind emerge ahead after both cars pit?' to fit 3.5 s)",
  cta="Spoken + on-screen: 'When would you cover the undercut?' (Codex W51 CTA; VO says 'When would you cover it?').",
  notes=["Tone: calm race strategist.",
         "Every number on screen is ILLUSTRATIVE; the VO never says a number.",
         "Pronunciation: 'undercut' = UN-der-cut.",
         "F1 logic only: no ball, no possession, no 'pass the ball'. Overtaking means car position."])}
risks = {"S2": "Dirty-air ripples must read as turbulence behind CB, not as speed lines.",
 "S3": "Pit sequence order: entry → lane → stop → lane → exit. Cars never leave the polyline or pit lane.",
 "S4": "Map speeds are schematic; the time-gain counter carries the story. Keep the ILLUSTRATIVE tag visible.",
 "S5": "CA must cross the pit-exit point just before CB rejoins (28.4 s) so the swap is unambiguous.",
 "S6": "Equation: GAIN 2.0 s > GAP 1.5 s → +0.5 s. Pit-loss bars equal length.",
 "S7": "No logos, liveries, real circuit or driver names anywhere."}
build_docs(sys.argv[1], HDR, risks, ["CA", "CB"], "# EP006 — The Undercut: Pass Without Overtaking on Track",
           coord_note="Schematic circuit map, not to scale. Positions are on the track polyline in production.json → coordinate_system_detail.")
print("ok")
