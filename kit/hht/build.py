# Hark! the Herald Angels Sing (Mendelssohn, d. 1847, public domain) guess the grade. Retention version: tune from frame 0, Grade 8 answer on final G chord, plan phone during D, tail 1.4 s. G major 4/4, unit = 8th. First line.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
MEL = [("D4", 0, 2), ("G4", 2, 2), ("G4", 4, 3), ("F#4", 7, 1), ("G4", 8, 2), ("B4", 10, 2), ("B4", 12, 2), ("A4", 14, 2),
       ("D5", 16, 2), ("D5", 18, 2), ("D5", 20, 3), ("C5", 23, 1), ("B4", 24, 2), ("A4", 26, 2), ("B4", 28, 4)]
def mel(lo, hi, sh=0, v=0.72, off=0): return [(P(n) + sh, b - off, d * 0.92, "R", v) for n, b, d in MEL if lo <= b < hi]
G, D, D7 = ("G2", ["B2", "D3"]), ("D2", ["F#3", "A3"]), ("D2", ["F#3", "C4"])
HAR = [G, G, G, D, G, D7, G, G]   # per 4 units
A = mel(0, 16, 0, 0.72) + [(P("G3"), 0, 11.8, "L", 0.45), (P("D3"), 12, 3.8, "L", 0.45)]          # 1: tune + held bass
B = mel(16, 32, 0, 0.74, off=16) + [(P(HAR[4 + k // 2][0]) + 12, 2 * k, 1.8, "L", 0.46) for k in range(8)]  # 2: bass on beats
C = mel(0, 32, 0, 0.78) + mel(0, 32, -12, 0.55)                                                 # 3: octaves + broken chords
for c, (r, ch) in enumerate(HAR):
    for j, n in enumerate([r] + ch + ch[:1]): C.append((P(n) if j else P(r) + 12, 4 * c + j, 0.9, "L", 0.42 + (0.06 if j == 0 else 0)))
D = mel(0, 32, 0, 0.86) + mel(0, 32, -12, 0.64)                                                 # 4: octaves + stride + run
for c, (r, ch) in enumerate(HAR):
    for s in (0, 2):
        D += [(P(r), 4 * c + s, 0.9, "L", 0.62), (P(r) + 12, 4 * c + s, 0.9, "L", 0.5)] + [(P(n), 4 * c + s + 1, 0.8, "L", 0.42) for n in ch]
RUN = ["D4", "E4", "F#4", "G4", "A4", "B4", "C5", "D5"]
D += [(P(n), 32 + j * 0.5, 0.5, "R", 0.6 + 0.03 * j) for j, n in enumerate(RUN)] + [(P("D2"), 32, 4, "L", 0.62), (P("D3"), 32, 4, "L", 0.5)]
F = 36
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["G2", "D3", "G3", "B3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["D4", "G4", "B4", "D5", "G5"])]
dsec = F * 60 / 520
make(HERE, [(A, 16, 300, None), (B, 16, 340, None), (C, 32, 440, None), (D, 36, 520, None)], F,
     {"piece": "Hark! the Herald Angels Sing 🎄", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={3: list(range(0, 32, 4))}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Hark! the Herald Angels Sing", "sub": "Mendelssohn · your grade",
           "chips": ["Line 1", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 44,
           "milestone": "Verse hands together at 60%"})
