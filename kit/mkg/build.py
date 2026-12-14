# Guess the grade: In the Hall of the Mountain King (Grieg, 1875, public domain). Grades 1/3/5/8 hidden, revealed per level.
# Retention: tune from frame 0 (B3), Grade 8 answer on final B minor chord (loops to B3 start), plan phone during D, tail 1.4 s. B minor, unit = 8th.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
MEL = [("B3", 0, 1), ("C#4", 1, 1), ("D4", 2, 1), ("E4", 3, 1), ("F#4", 4, 1), ("D4", 5, 1), ("F#4", 6, 2),
       ("F4", 8, 1), ("C#4", 9, 1), ("F4", 10, 2), ("E4", 12, 1), ("C4", 13, 1), ("E4", 14, 2),
       ("B3", 16, 1), ("C#4", 17, 1), ("D4", 18, 1), ("E4", 19, 1), ("F#4", 20, 1), ("D4", 21, 1), ("F#4", 22, 1), ("B4", 23, 1),
       ("A4", 24, 1), ("F#4", 25, 1), ("D4", 26, 1), ("F#4", 27, 1), ("A4", 28, 4)]
def mel(hi, sh=0, v=0.6, stac=0.55): return [(P(n) + sh, b, d * stac, "R", v) for n, b, d in MEL if b < hi]
def bass(hi, step=2, oct2=False, v=0.45, lo=0):
    out = []
    for b in range(0, hi, step):
        n = "F#2" if (b // 2) % 2 else "B2"
        if b >= 24: n = "D3" if (b // 2) % 2 else "A2"
        out.append((P(n) + lo, b, 0.5, "L", v))
        if oct2: out.append((P(n) + lo + 12, b, 0.5, "L", v - 0.08))
    return out
# Grade 1: tune, one hand + one long B per bar
A = mel(16, 12, 0.62, 0.8) + [(P("B2"), 0, 7.6, "L", 0.42), (P("B2"), 8, 7.6, "L", 0.42)]
# Grade 3: tune + bass B / F# on every quarter
B = mel(16, 12, 0.68, 0.6) + bass(16, 2, v=0.44)
# Grade 5: longer phrase in octaves + driving 8th bass
C = mel(24, 12, 0.74, 0.6) + mel(24, 0, 0.56, 0.6) + bass(24, 1, v=0.5)
# Grade 8: full phrase, octaves + off-beat chord stabs + octave bass, run into rolled B minor
D = mel(32, 12, 0.86, 0.7) + mel(32, 0, 0.66, 0.7) + bass(32, 1, oct2=True, v=0.6)
for b in range(1, 28, 2): D.append((P("F#4") if (b // 2) % 2 == 0 else P("D4"), b, 0.4, "R", 0.36))
F = 32
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["B2", "F#3", "B3", "D4"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["F#4", "B4", "D5", "F#5", "B5"])]
dsec = F * 60 / 520
make(HERE, [(A, 16, 280, None), (B, 16, 340, None), (C, 24, 430, None), (D, 32, 520, None)], F,
     {"piece": "In the Hall of the Mountain King 👹", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={2: list(range(0, 24, 4)), 3: list(range(0, 32, 2))}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Mountain King", "sub": "Grieg · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 48,
           "milestone": "Bars 1–8 hands together at 50%"})
