# Guess the grade: Silent Night (Gruber, 1818, public domain). C major 6/8, unit = 8th. A-D = Grade 1/3/5/8.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
SN = [("G4",0,3),("A4",3,1),("G4",4,2),("E4",6,6),("G4",12,3),("A4",15,1),("G4",16,2),("E4",18,6),          # bars 1-4
      ("D5",24,4),("D5",28,2),("B4",30,6),("C5",36,4),("C5",40,2),("G4",42,6),                              # 5-8
      ("A4",48,4),("A4",52,2),("C5",54,3),("B4",57,1),("A4",58,2),("G4",60,3),("A4",63,1),("G4",64,2),("E4",66,6),  # 9-12
      ("D5",96,4),("D5",100,2),("F5",102,3),("D5",105,1),("B4",106,2),("C5",108,6),("E5",114,6),            # 17-20
      ("C5",120,3),("G4",123,1),("E4",124,2),("G4",126,3),("F4",129,1),("D4",130,2)]                        # 21-22 -> C at 132
TH = {0: 3, 2: 3, 4: 4, 5: 3, 7: 3, 9: 4, 11: 4}
def mel(a, b, sh, v=0.72, lo=0, octv=False, third=False):
    out = []
    for n, t, d in SN:
        if not (a <= t < b): continue
        m = P(n) + lo; out.append((m, t - sh, d * 0.92, "R", v))
        if octv: out.append((m - 12, t - sh, d * 0.92, "R", v - 0.16))
        if third: out.append((m - TH[m % 12], t - sh, d * 0.92, "R", v - 0.22))
    return out
PAT = {"C": ["C3","G3","C4","E4","C4","G3"], "G": ["G2","D3","G3","B3","G3","D3"], "F": ["F2","C3","F3","A3","F3","C3"]}
def rolling(harm, v=0.5):
    return [(P(PAT[c][u % 6]), u, 0.95, "L", v) for b0, b1, c in harm for u in range(b0, b1)]
# Grade 1: bars 1-2, melody + one held bass note
A = mel(0, 12, 0) + [(P("C3"), 0, 11.5, "L", 0.42)]
# Grade 3: bars 5-8, root + fifth on each dotted quarter
B = mel(24, 48, 24)
for b, r in [(0, "G2"), (6, "G2"), (12, "C3"), (18, "C3")]: B += [(P(r), b, 2.8, "L", 0.46), (P(r) + 7, b + 3, 2.6, "L", 0.4)]
# Grade 5: bars 9-12 + rolling 6/8 arpeggios
C = mel(48, 72, 48, 0.76) + rolling([(0, 12, "F"), (12, 24, "C")], 0.46)
# Grade 8: bars 17-22 in octaves + thirds, rolling LH + octave bass, rolled C major
D = mel(96, 132, 96, 0.86, octv=True, third=True) + rolling([(0, 12, "G"), (12, 30, "C"), (30, 36, "G")], 0.54)
D += [(P(n), b, 2.6, "L", 0.62) for b, n in [(0,"G2"),(3,"G2"),(6,"G2"),(9,"G2"),(12,"C2"),(18,"C2"),(24,"C2"),(30,"G2"),(33,"G2")]]
F = 36
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["C2", "G2", "C3", "E3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["E4", "G4", "C5", "E5", "G5"])]
make(HERE, [(A, 12, 320, 12), (B, 24, 420, None), (C, 24, 480, None), (D, 36, 520, None)], F,
     {"piece": "Guess the grade: Silent Night 🌟", "q": "Grade 1? 5? <span class='hl'>8?</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60,
      "endq": "Which one can <span class='hl'>you</span> play?<div style='font-size:44px;font-weight:800;color:#F2C66B;margin-top:14px'>Type the piece in → free Day 1 plan</div>", "end2": ""},
     answers=True, kicks={3: [0, 6, 12, 18, 24, 30]}, tail=6.8, ec=3.8,
     plan={"at": 1.0, "top": 430, "day": "Week 1 · Day 1 · 20 min", "piece": "Silent Night", "sub": "Gruber · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 32,
           "milestone": "Bars 1–8 hands together at 50%"})
