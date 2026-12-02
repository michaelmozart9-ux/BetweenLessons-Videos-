# Greensleeves (traditional English, public domain): Guess the grade (A-D = Grade 1/3/5/8), plan phone + end card. A minor 6/8, unit = 16th, bar = 12.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
B1 = [("C5",0,4),("D5",4,2),("E5",6,3),("F5",9,1),("E5",10,2)]
B2 = [("D5",0,4),("B4",4,2),("G4",6,3),("A4",9,1),("B4",10,2)]
B3 = [("C5",0,4),("A4",4,2),("A4",6,3),("G#4",9,1),("A4",10,2)]
B4 = [("B4",0,4),("G#4",4,2),("E4",6,4),("A4",10,2)]
B7 = [("C5",0,3),("B4",3,1),("A4",4,2),("G#4",6,3),("F#4",9,1),("G#4",10,2)]
ROOT = {"Am": "A2", "G": "G2", "E": "E2"}; TRI = {"Am": [0, 7, 12, 15], "G": [0, 7, 12, 16], "E": [0, 7, 12, 16]}
def mel(bars, v, oct=False, third=False):
    out = []
    for b0, bar in bars:
        for n, b, d in bar:
            m = P(n); out.append((m, b0 + b, d * 0.92, "R", v))
            if oct: out.append((m - 12, b0 + b, d * 0.92, "R", v - 0.2))
            if third and d >= 3: out.append((m - (4 if n[0] in "CF" else 3), b0 + b, d * 0.92, "R", v - 0.24))
    return out
# Grade 1: pickup + bars 1-2, one bass note per bar
A = [(P("A4"), 0, 1.8, "R", 0.68)] + mel([(2, B1), (14, B2)], 0.68) + [(P("A2"), 2, 11, "L", 0.45), (P("G2"), 14, 11, "L", 0.45)]
# Grade 3: bars 3-4, bass on each dotted beat (root, fifth)
B = mel([(0, B3), (12, B4)], 0.72)
for b0, c in ((0, "Am"), (12, "E")): r = P(ROOT[c]); B += [(r + 12, b0, 5.5, "L", 0.48), (r + 19, b0 + 6, 5.5, "L", 0.44)]
# Grade 5: bars 1-2 again, harmony thirds + broken-chord 8ths
C = mel([(0, B1), (12, B2)], 0.76, third=True)
for b0, c in ((0, "Am"), (12, "G")):
    r = P(ROOT[c]); C += [(r + o, b0 + 2 * k, 1.8, "L", 0.46) for k, o in enumerate(TRI[c] + [12, 7])]
# Grade 8: bars 5-7 in octaves, 16th arpeggio LH, rolled A minor chord
D = mel([(0, B1), (12, B2), (24, B7)], 0.86, oct=True)
for b0, c in ((0, "Am"), (12, "G"), (24, "Am"), (30, "E")):
    r = P(ROOT[c]); pat = [0, 7, 12, TRI[c][3], 19, 24, 19, TRI[c][3], 12, 7, 12, TRI[c][3]]
    L = 6 if b0 >= 24 else 12
    D += [(r + pat[k], b0 + k, 0.95, "L", 0.5 + (0.1 if k == 0 else 0)) for k in range(L)] + [(r, b0, L - 0.5, "L", 0.55)]
F = 36
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["A2", "E3", "A3", "C4"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["E4", "A4", "C5", "E5", "A5"])]
make(HERE, [(A, 26, 430, None), (B, 24, 440, None), (C, 24, 450, None), (D, 36, 500, None)], F,
     {"piece": "Guess the grade: Greensleeves 🎄", "q": "Grade 1? 5? <span class='hl'>8?</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60,
      "endq": "Which grade are <span class='hl'>you</span>? 🎹<div style='font-size:44px;font-weight:800;color:#F2C66B;margin-top:14px'>Type the piece in → free Day 1 plan</div>", "end2": ""},
     answers=True, kicks={3: [0, 12, 24]}, tail=6.8, ec=3.8,
     plan={"at": 1.0, "top": 430, "day": "Week 1 · Day 1 · 20 min", "piece": "Greensleeves", "sub": "Traditional · your grade",
           "chips": ["Bars 1–8", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 24,
           "milestone": "Bars 1–8 hands together at 50%"})
