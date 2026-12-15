# The Entertainer (Scott Joplin, 1902, public domain) Guess the grade: levels A-D = Grade 1/3/5/8 (te notes), answers revealed per level. C major 2/4, unit = 16th.
# Retention: ~15 s, tune from frame 0, Grade 8 + final C chord last, plan phone during D, tail 1.4 s.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
M = [("D4",0,1),("D#4",1,1), ("E4",2,1),("C5",3,2),("E4",5,1),("C5",6,2),("E4",8,1),("C5",9,5),
     ("C5",14,1),("D5",15,1),("D#5",16,1),("E5",17,1), ("C5",18,1),("D5",19,1),("E5",20,2),("B4",22,1),("D5",23,2),("C5",25,4)]
HARM = [(2, "C2", [16, 19, 24]), (10, "C2", [16, 19, 24]), (18, "C2", [16, 19, 24]), (22, "G2", [10, 12, 16])]   # (start, bass, chord offsets above bass)
def rh(d0, d1, sh, v, octv=False, top=False):
    out = []
    for n, t, d in M:
        if d0 <= t < d1:
            m = P(n); out.append((m, t - sh, d * 0.9, "R", v))
            if octv and m >= 64: out.append((m - 12, t - sh, d * 0.9, "R", v - 0.2))
            if top and m <= 72: out.append((m + 12, t - sh, d * 0.9, "R", v - 0.22))
    return out
def stride(d0, d1, sh, v, octv=False):
    out = []
    for i, (b, r, ch) in enumerate(HARM):
        L = (HARM[i + 1][0] if i + 1 < len(HARM) else 26) - b; r = P(r)
        for k in range(0, L, 4):
            t = b + k
            if not (d0 <= t < d1): continue
            bass = r + (7 if (k // 4) % 2 else 0) + 12
            out += [(bass, t - sh, 1.8, "L", v)] + ([(bass - 12, t - sh, 1.8, "L", v - 0.1)] if octv else [])
            out += [(r + c, t + 2 - sh, 1.6, "L", v - 0.12) for c in ch]
    return out
# A Grade 1: tune + one bass note. B Grade 3: run + light single-bass stride. C Grade 5: octaves + full stride. D Grade 8: whole phrase, octaves + top, octave stride, rolled C major
A = rh(0, 14, 0, 0.6) + [(P("C3"), 2, 7.6, "L", 0.4), (P("C3"), 10, 3.8, "L", 0.4)]
B = rh(14, 30, 14, 0.68) + stride(14, 30, 14, 0.42)
C = rh(0, 18, 0, 0.76, octv=True) + stride(0, 18, 0, 0.5)
D = rh(0, 30, 0, 0.86, octv=True, top=True) + stride(0, 30, 0, 0.6, octv=True)
F = 29
D += [(P(n), F + j * 0.06, 30, "L", 0.92) for j, n in enumerate(["C2", "G2", "C3", "E3", "G3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.84 + 0.02 * j) for j, n in enumerate(["C4", "E4", "G4", "C5", "E5"])]
dsec = F * 60 / 370
make(HERE, [(A, 14, 290, None), (B, 16, 310, None), (C, 18, 340, None), (D, 29, 370, None)], F,
     {"piece": "The Entertainer 🎩", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"], "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, lastrev=0.0, kicks={3: [2, 6, 10, 14, 18, 22]}, tail=1.4,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "The Entertainer", "sub": "Joplin · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 30,
           "milestone": "Bars 1–8 hands together at 50%"})
