# God Rest Ye Merry Gentlemen (traditional English carol, public domain): Guess the grade (A-D = Grade 1/3/5/8). E minor 4/4, unit = 8th.
# Retention version: ~17 s, melody from frame 0, Grade 8 answer on the final chord, plan phone during D, tail 1.4 s.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
PA = [("E4",0,2),("E4",2,2),("B4",4,2),("B4",6,2),("A4",8,2),("G4",10,2),("F#4",12,2),("E4",14,2)]   # God rest ye merry gentlemen
PB = [("D4",0,2),("E4",2,2),("F#4",4,2),("G4",6,2),("A4",8,2),("B4",10,6)]                             # let nothing you dismay
def mel(ph, o=0, v=0.7, h="R", sh=0, k=0.92): return [(P(n) + sh, b + o, d * k, h, v) for n, b, d in ph]
# Grade 1: melody + one bass note per chord
A = mel(PA, v=0.68) + [(P("E3"), 2, 5.8, "L", 0.45), (P("C3"), 8, 3.8, "L", 0.45), (P("B2"), 12, 3.8, "L", 0.45)]
# Grade 3: second half of the phrase, root + fifth
B = mel(PB, v=0.72) + [(P(a), 2, 3.8, "L", 0.46) for a in ("E3", "B3")] + [(P(a), 6, 3.8, "L", 0.44) for a in ("C3", "G3")] + [(P(a), 10, 5.6, "L", 0.46) for a in ("B2", "F#3")]
# Grade 5: first half again, harmony note under each melody note + broken-chord 8ths
H = ["B3","B3","G4","G4","E4","E4","D#4","B3"]
C = mel(PA, v=0.76) + [(P(H[i]), b, d * 0.9, "R", 0.5) for i, (n, b, d) in enumerate(PA)]
for b0, ns in ((2, ["E2","B2","E3","G3","B3","G3"]), (8, ["C3","G3","C4","G3"]), (12, ["B2","F#3","B3","D#4"])):
    C += [(P(n), b0 + j, 0.9, "L", 0.46) for j, n in enumerate(ns)]
C += [(P("E3"), 0, 1.8, "L", 0.44)]
# Grade 8: whole phrase, melody in octaves, stride LH (low octave on the beat, chord off the beat), run up, rolled E minor
D = mel(PA, v=0.86) + mel(PA, sh=12, v=0.7) + mel(PB, o=16, v=0.86) + mel(PB[:-1], o=16, sh=12, v=0.7) + [(P("B5"), 26, 1.9, "R", 0.7)]
HAR = [(0, "Em"), (2, "Em"), (4, "Em"), (6, "Em"), (8, "C"), (10, "C"), (12, "B"), (14, "B"), (16, "G"), (18, "Em"), (20, "Em"), (22, "C"), (24, "C"), (26, "B")]
LOW = {"Em": ("E2","E3"), "C": ("C2","C3"), "B": ("B2","B3"), "G": ("G2","G3")}
CH = {"Em": ["G3","B3","E4"], "C": ["G3","C4","E4"], "B": ["F#3","B3","D#4"], "G": ["G3","B3","D4"]}
for b, c in HAR:
    D += [(P(n), b, 0.9, "L", 0.6) for n in LOW[c]] + [(P(n), b + 1, 0.8, "L", 0.42) for n in CH[c]]
RUN = ["B4","C5","D#5","E5","F#5","G5","A5","B5"]
D += [(P(n), 28 + j * 0.5, 0.5, "R", 0.62 + 0.03 * j) for j, n in enumerate(RUN)] + [(P("B2"), 28, 3.8, "L", 0.6), (P("B1") + 12, 28, 3.8, "L", 0.0)]
F = 32
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["E2", "B2", "E3", "G3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["B4", "E5", "G5", "B5"])]
D = [x for x in D if x[4] > 0]
LV = [(A, 16, 250, None), (B, 16, 270, None), (C, 16, 300, None), (D, 32, 360, None)]
dsec = F * 60 / 360
make(HERE, LV, F,
     {"piece": "God Rest Ye Merry Gentlemen 🎄", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={3: [2, 10, 18, 26]}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.7, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "God Rest Ye Merry Gentlemen", "sub": "Traditional · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 48,
           "milestone": "Bars 1–8 hands together at 50%"})
