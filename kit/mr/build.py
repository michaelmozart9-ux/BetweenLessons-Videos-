# Retention version (~14.4 s): melody from frame 0, Grade 8 answer on the final chord, plan phone during D, tail 1.4 s.
# Guess the grade: In the Hall of the Mountain King (Grieg, d. 1907, public domain). B minor, unit = 8th. A-D = Grade 1/3/5/8.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
MEL = [("B3", 0, 1), ("C#4", 1, 1), ("D4", 2, 1), ("E4", 3, 1), ("F#4", 4, 1), ("D4", 5, 1), ("F#4", 6, 2),
       ("F4", 8, 1), ("C#4", 9, 1), ("F4", 10, 2), ("E4", 12, 1), ("C4", 13, 1), ("E4", 14, 2),
       ("B3", 16, 1), ("C#4", 17, 1), ("D4", 18, 1), ("E4", 19, 1), ("F#4", 20, 1), ("D4", 21, 1), ("F#4", 22, 1), ("B4", 23, 1),
       ("A4", 24, 1), ("F#4", 25, 1), ("D4", 26, 1), ("F#4", 27, 1), ("A4", 28, 4)]
def mel(a, b, sh=0, up=0, v=0.7, stac=0.6): return [(P(n) + up, t - sh, d * stac, "R", v) for n, t, d in MEL if a <= t < b]
def bass(hi, step=2, oct2=False, v=0.45, sh=0):
    out = []
    for b in range(0, hi, step):
        n = "F#2" if ((b + sh) // 2) % 2 else "B2"
        out.append((P(n), b, 0.5, "L", v))
        if oct2: out.append((P(n) + 12, b, 0.5, "L", v - 0.08))
    return out
# Grade 1: bars 1-2, melody up an octave, one held bass note per bar
A = mel(0, 16, up=12, v=0.68, stac=0.85) + [(P("B2"), 0, 7.6, "L", 0.42), (P("F#2"), 8, 7.6, "L", 0.42)]
# Grade 3: bars 3-4, staccato tune + bass on each beat
B = mel(16, 32, 16, up=12, v=0.72) + bass(16, 2, v=0.46)
# Grade 5: whole phrase, tune in octaves, bass every 8th
C = mel(0, 32, 0, 12, 0.76) + mel(0, 32, 0, 0, 0.56) + bass(32, 1, v=0.52)
# Grade 8: faster, octaves + fifths, octave bass, run up into a rolled B minor
D = mel(0, 32, 0, 12, 0.86, 0.65) + mel(0, 32, 0, 0, 0.66, 0.65) + bass(32, 1, oct2=True, v=0.6)
RUN = ["B4", "C#5", "D5", "E5", "F#5", "G5", "A#5", "B5"]
D += [(P(n), 32 + j * 0.5, 0.5, "R", 0.6 + 0.03 * j) for j, n in enumerate(RUN)] + [(P("F#2"), 32, 4, "L", 0.62), (P("F#3"), 32, 4, "L", 0.5)]
F = 36
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["B2", "F#3", "B3", "D4"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["F#4", "B4", "D5", "F#5", "B5"])]
dsec = F * 60 / 600
make(HERE, [(A, 16, 320, None), (B, 16, 400, None), (C, 32, 480, None), (D, 36, 600, None)], F,
     {"piece": "In the Hall of the Mountain King 👹", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={2: list(range(0, 32, 4)), 3: list(range(0, 32, 2))}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Mountain King", "sub": "Grieg · your grade",
           "chips": ["Bars 1–4", "Hands separate"], "mins": [5, 10, 5], "tempo": 40, "bpm": 48,
           "milestone": "Bars 1–8 hands together at 50%"})
