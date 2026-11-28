# God Rest Ye Merry Gentlemen (traditional English carol, public domain) but it gets HARDER. E minor, unit = 8th. First line.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
TUNE = ["E4", "E4", "B4", "B4", "A4", "G4", "F#4", "E4", "D4", "E4", "F#4", "G4", "A4"]
MEL = [(n, 2 * i, 2) for i, n in enumerate(TUNE)] + [("B4", 26, 6)]
def mel(lo, hi, sh=0, v=0.72, off=0): return [(P(n) + sh, b - off, d * 0.92, "R", v) for n, b, d in MEL if lo <= b < hi]
# harmony per 4 units: Em Em Am B7 G D Am B
HAR = [("E2", ["G3", "B3"]), ("E2", ["G3", "B3"]), ("A2", ["C3", "E3"]), ("B2", ["D#3", "A3"]), ("G2", ["B2", "D3"]), ("D2", ["F#3", "A3"]), ("A2", ["C3", "E3"]), ("B2", ["D#3", "F#3"])]
A = mel(0, 16, 0, 0.72) + [(P("E3"), 0, 7.8, "L", 0.45), (P("B2"), 8, 7.8, "L", 0.45)]          # 1: tune + held bass
B = mel(16, 32, 0, 0.74, off=16) + [(P(HAR[4 + k // 2][0]) + 12, 2 * k, 1.8, "L", 0.46) for k in range(8)]  # 2: bass on beats
C = mel(0, 32, 0, 0.78) + mel(0, 32, -12, 0.55)                                                 # 3: octaves + broken chords
for c, (r, ch) in enumerate(HAR):
    for j, n in enumerate([r] + ch + ch[:1]): C.append((P(n) if j else P(r) + 12, 4 * c + j, 0.9, "L", 0.42 + (0.06 if j == 0 else 0)))
D = mel(0, 32, 0, 0.86) + mel(0, 32, -12, 0.64)                                                 # 4: octaves + stride + fills
for c, (r, ch) in enumerate(HAR):
    for s in (0, 2):
        D += [(P(r), 4 * c + s, 0.9, "L", 0.62), (P(r) + 12, 4 * c + s, 0.9, "L", 0.5)] + [(P(n), 4 * c + s + 1, 0.8, "L", 0.42) for n in ch]
RUN = ["B3", "C#4", "D#4", "E4", "F#4", "G4", "A4", "B4"]
D += [(P(n), 32 + j * 0.5, 0.5, "R", 0.6 + 0.03 * j) for j, n in enumerate(RUN)] + [(P("B2"), 32, 4, "L", 0.62), (P("B3"), 32, 4, "L", 0.5)]
F = 36
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["E2", "B2", "E3", "G3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["B4", "E5", "G5", "B5"])]
make(HERE, [(A, 16, 300, None), (B, 16, 340, None), (C, 32, 440, None), (D, 36, 520, None)], F,
     {"piece": "God Rest Ye Merry Gentlemen 🎄", "q": "but it gets <span class='hl'>HARDER</span> 😳", "labels": ["1", "2", "3", "4"],
      "chips": ["Level 1 · beginner", "Level 2", "Level 3 · octaves", "Level 4 🔥"], "wait": "wait for level 4 🔥", "rows": [], "rowsize": 60,
      "endq": "Which level are <span class='hl'>you?</span> 👇<div style='font-size:44px;font-weight:800;color:#F2C66B;margin-top:14px'>Type the piece in → free Day 1 plan</div>", "end2": ""},
     kicks={3: list(range(0, 32, 4))}, tail=6.8, ec=3.8,
     plan={"at": 1.0, "top": 430, "day": "Week 1 · Day 1 · 20 min", "piece": "God Rest Ye Merry Gentlemen", "sub": "Traditional · your grade",
           "chips": ["Line 1", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 48,
           "milestone": "Verse hands together at 60%"})
