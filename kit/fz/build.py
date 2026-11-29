# Für Elise (Beethoven WoO 59, public domain) but it gets EPIC: calm -> brighter -> bigger -> EPIC, plan phone + grade end card. A minor 3/8, unit = 16th.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
TURN = ["E5", "D#5", "E5", "B4", "D5", "C5"]
RH = [("E5",0,1),("D#5",1,1)] + [(n, 2 + i, 1) for i, n in enumerate(TURN)]
RH += [("A4",8,3),("C4",11,1),("E4",12,1),("A4",13,1), ("B4",14,3),("E4",17,1),("G#4",18,1),("B4",19,1),
       ("C5",20,3),("E4",23,1),("E5",24,1),("D#5",25,1)] + [(n, 26 + i, 1) for i, n in enumerate(TURN)]
RH += [("A4",32,3),("C4",35,1),("E4",36,1),("A4",37,1), ("B4",38,3),("E4",41,1),("C5",42,1),("B4",43,1)]
LHB = {8: ["A2","E3","A3"], 14: ["E2","E3","G#3"], 20: ["A2","E3","A3"], 32: ["A2","E3","A3"], 38: ["E2","E3","G#3"]}
ROOT = {2: "A2", 8: "A2", 14: "E2", 20: "A2", 26: "A2", 32: "A2", 38: "E2"}
CH = {"A2": ["A3", "C4", "E4"], "E2": ["G#3", "B3", "E4"]}
def rh(d0, d1, sh, v, octv=False, top=False):
    out = []
    for n, t, d in RH:
        if d0 <= t < d1:
            m = P(n); out.append((m, t - sh, d * 0.92, "R", v))
            if octv and m >= 64: out.append((m - 12, t - sh, d * 0.92, "R", v - 0.2))
            if top and m <= 72: out.append((m + 12, t - sh, d * 0.92, "R", v - 0.22))
    return out
def lh(d0, d1, sh, v):
    return [(P(n), b + i - sh, 0.95, "L", v) for b, ns in LHB.items() if d0 <= b < d1 for i, n in enumerate(ns)]
# 🌙 calm: pickup + bars 1-2, as written, soft
A = rh(0, 14, 0, 0.5) + lh(0, 14, 0, 0.36)
# ✨ brighter: bars 3-5 + upper octave sparkle on the melody, LH as written
B = rh(14, 32, 14, 0.64, top=True) + lh(14, 32, 14, 0.44)
# 😳 bigger: bars 6-7 + pickup turn, melody in octaves, LH bass octaves + chords
C = rh(26, 44, 26, 0.74, octv=True) + lh(26, 44, 26, 0.5)
for b in (26, 32, 38): C += [(P(ROOT[b]), b - 26, 5.5, "L", 0.5)] + [(P(n), b - 26 + 3, 2.5, "L", 0.38) for n in CH[ROOT[b]]]
# 🔥 EPIC: whole phrase, octaves, 8th-note bass octaves + chord stabs, kicks
D = rh(0, 44, 0, 0.86, octv=True)
for b, r in ROOT.items():
    for k in range(0, 6, 2): D += [(P(r), b + k, 1.8, "L", 0.62), (P(r) + 12, b + k, 1.8, "L", 0.5)]
    D += [(P(n), b, 1.8, "L", 0.5) for n in CH[r]]
F = 44
D += [(P(n), F + j * 0.06, 30, "L", 0.92) for j, n in enumerate(["A2", "E3", "A3", "C4"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.84 + 0.02 * j) for j, n in enumerate(["E4", "A4", "C5", "E5", "A5"])]
make(HERE, [(A, 14, 360, None), (B, 18, 400, None), (C, 18, 440, None), (D, 44, 520, None)], F,
     {"piece": "Für Elise 🎹", "q": "but it gets <span class='hl'>EPIC</span> 😳", "labels": ["🌙", "✨", "😳", "🔥"],
      "chips": ["Calm", "Brighter", "Bigger", "EPIC"], "wait": "wait for 🔥", "rows": [], "rowsize": 60,
      "endq": "Which grade are <span class='hl'>you</span>? 🎹<div style='font-size:44px;font-weight:800;color:#F2C66B;margin-top:14px'>Type the piece in → free Day 1 plan</div>", "end2": ""},
     kicks={3: [2, 8, 14, 20, 26, 32, 38]}, tail=6.8, ec=3.8,
     plan={"at": 1.0, "top": 430, "day": "Week 1 · Day 1 · 20 min", "piece": "Für Elise", "sub": "Beethoven · your grade",
           "chips": ["Bars 1–8", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 28,
           "milestone": "Bars 1–8 hands together at 60%"})
