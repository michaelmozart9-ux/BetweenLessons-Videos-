# Dance of the Sugar Plum Fairy (Tchaikovsky, The Nutcracker, 1892, public domain) Guess the grade: A-D = Grade 1/3/5/8, answers per level. E minor 2/4, unit = 16th.
# Retention: ~16.5 s, tune from frame 0, Grade 8 + final E minor chord last, plan phone during D, tail 1.4 s.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
M = [("G5",0,1),("E5",1,1),("G5",2,2),("F#5",4,2),("D#5",6,2),("E5",8,2),("D5",10,1),("D5",11,1),("D5",12,2),("C#5",14,1),("C#5",15,1),("C#5",16,2),
     ("C5",18,1),("C5",19,1),("C5",20,2),("B4",22,1),("E5",23,1),("C5",24,1),("E5",25,1),("B4",26,4)]
# harmony: E-G held while the inner line falls D - C# - C - B (start, end, colour note)
HARM = [(0, 10, "B3"), (10, 14, "D4"), (14, 18, "C#4"), (18, 22, "C4"), (22, 30, "B3")]
TH = {79: 76, 78: 75, 75: 71, 76: 71, 74: 71, 73: 67, 72: 67}   # inner chord note under the tune
col = lambda b: next(P(c) for a, z, c in HARM if a <= b < z)
def rh(d0, d1, v, octv=False, third=False, k=0.8):
    out = []
    for n, t, d in M:
        if d0 <= t < d1:
            m = P(n); out.append((m, t - d0, d * k, "R", v))
            if octv: out.append((m - 12, t - d0, d * k, "R", v - 0.16))
            if third and d >= 2 and m in TH: out.append((TH[m], t - d0, d * k, "R", v - 0.2))
    return out
def oompah(d0, d1, v, full=False, low=False):     # bass on the beat, pizzicato chord off the beat (beats fall on 2, 6, 10 ... after the 2-unit rest)
    out = []
    for b in range(d0 + (2 - d0) % 4, d1, 4):
        r = P("E3") if (b // 4) % 2 == 0 else P("B2"); out.append((r, b - d0, 1.5, "L", v))
        if low: out.append((max(40, r - 12) if r != P("B2") else P("B2"), b - d0, 1.5, "L", v - 0.05))
        if b + 2 < d1: out += [(x, b + 2 - d0, 1.3, "L", v - 0.08) for x in ([P("G3"), col(b + 2)] + ([P("E3")] if full else []))]
    return out
A = rh(0, 14, 0.62) + [(P("E3"), 2, 7.5, "L", 0.4), (P("G3"), 10, 3.6, "L", 0.4)]
B = rh(14, 30, 0.68) + oompah(14, 30, 0.42)
C = rh(0, 14, 0.76, octv=True) + oompah(0, 14, 0.5, full=True, low=True)
D = rh(0, 30, 0.86, octv=True, third=True)
for b in range(2, 30, 4):                        # Grade 8 left hand: low octave + 32nd-feel broken chords
    r = P("E2") if (b // 4) % 2 == 0 else P("B2") if b < 10 else P("G2"); c = col(b)
    D += [(r, b, 3.6, "L", 0.62)] + [(x, b + j * 0.5, 0.46, "L", 0.46 + (0.1 if j == 0 else 0)) for j, x in enumerate([r + 12, P("G3"), c, P("G3"), P("E3"), P("G3"), c, P("G3")])]
D += [(P(n), 27 + j * 0.25, 0.3, "R", 0.6 + 0.015 * j) for j, n in enumerate(["E4","F#4","G4","A4","C5","D#5","E5","F#5","G5","A5","B5","C6"])]   # run up into the last chord
F = 30
D += [(P(n), F + j * 0.06, 30, "L", 0.92) for j, n in enumerate(["E2", "B2", "E3", "G3", "B3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.84 + 0.02 * j) for j, n in enumerate(["E4", "G4", "B4", "E5", "G5", "B5"])]
dsec = F * 60 / 325
make(HERE, [(A, 14, 250, None), (B, 16, 275, None), (C, 14, 290, None), (D, 30, 325, None)], F,
     {"piece": "Dance of the Sugar Plum Fairy ✨", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"], "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, lastrev=0.0, kicks={3: [2, 6, 10, 14, 18, 22, 26]}, tail=1.4,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Sugar Plum Fairy", "sub": "Tchaikovsky · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 26,
           "milestone": "Bars 1–8 hands together at 50%"})
