# Swan Lake theme (Tchaikovsky, public domain) Guess the grade: levels A-D = Grade 1/3/5/8 (sw notes), answers revealed per level. B minor 4/4, unit = 8th.
# Retention: ~14.5 s, theme from frame 0, EPIC + final chord last, plan phone during EPIC, tail 1.4 s, ends B minor (loops).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
T1 = [("F#5",0,4),("B4",4,1),("C#5",5,1),("D5",6,1),("E5",7,1),("F#5",8,4)]
T2 = [("F#5",0,3),("D5",3,1),("F#5",4,3),("D5",7,1),("F#5",8,3),("B4",11,1),("D5",12,1),("B4",13,1),("G4",14,1),("D5",15,1)]
def mel(ph, o=0, v=0.7, h="R", sh=0, k=0.92): return [(P(n) + sh, b + o, d * k, h, v) for n, b, d in ph]
# Calm
A = mel(T1, v=0.68) + [(P("B2"), 0, 7.6, "L", 0.45), (P("F#2"), 8, 3.8, "L", 0.45)]
# Brighter, bass root + fifth per half bar
B = mel(T2, v=0.72)
for b0, c in ((0, ("B2","F#3")), (4, ("D3","F#3")), (8, ("B2","F#3")), (12, ("G2","D3"))): B += [(P(n), b0, 3.7, "L", 0.45) for n in c]
# Bigger: opening again, harmony under the long notes + broken-chord 8ths
C = mel(T1, v=0.76) + [(P("D5"), 0, 3.6, "R", 0.5), (P("D5"), 8, 3.6, "R", 0.5)]
C += [(P(n), j, 0.9, "L", 0.46) for j, n in enumerate(["B2","F#3","D3","F#3","B2","F#3","D3","F#3","F#2","C#3","A#2","C#3"])]
# EPIC: whole theme, melody in octaves, 16th arpeggio LH, rolled B minor
D = mel(T1, v=0.86) + mel(T1, sh=-12, v=0.66) + mel(T2, o=8, v=0.86) + mel(T2, o=8, sh=-12, v=0.66)
ARP = {"Bm": ["B2","F#3","B3","D4","B3","F#3","D3","F#3"], "G": ["G2","D3","G3","B3","G3","D3","B2","D3"], "F#": ["F#2","C#3","F#3","A#3","F#3","C#3","A#2","C#3"]}
for b0, c in ((0, "Bm"), (4, "Bm"), (8, "Bm"), (12, "Bm"), (16, "Bm"), (20, "G"), (22, "F#")):
    L = 4 if b0 < 20 else 2
    D += [(P(ARP[c][j]), b0 + j * 0.5, 0.45, "L", 0.5 + (0.1 if j == 0 else 0)) for j in range(L * 2)]
    D += [(P(ARP[c][0]), b0, L - 0.2, "L", 0.55)]
F = 24
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["B2", "F#3", "B3", "D4"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["F#4", "B4", "D5", "F#5", "B5"])]
A = [(m, b, d, h, v * 0.8) for m, b, d, h, v in A]
D += [(P(n), b, 3.6, "L", 0.62) for b, n in [(0, "B2"), (4, "B2"), (8, "B2"), (12, "B2"), (16, "B2"), (20, "G2"), (22, "F#2")]]
dsec = F * 60 / 340
make(HERE, [(A, 12, 230, None), (B, 16, 280, None), (C, 12, 300, None), (D, 24, 340, None)], F,
     {"piece": "Swan Lake 🦢", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"], "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, lastrev=0.0, kicks={3: [0, 4, 8, 12, 16, 20, 22]}, tail=1.4,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Swan Lake theme", "sub": "Tchaikovsky · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 32,
           "milestone": "Bars 1–8 hands together at 50%"})
