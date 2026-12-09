# Retention version. Guess the grade: Ode to Joy (Beethoven 9, public domain). A-D = Grade 1/3/5/8, answer on final C chord, plan phone during D, tail 1.4 s. C major 4/4, unit = 8th.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
P1 = [("E5", 0, 2), ("E5", 2, 2), ("F5", 4, 2), ("G5", 6, 2), ("G5", 8, 2), ("F5", 10, 2), ("E5", 12, 2), ("D5", 14, 2)]
P2 = [("C5", 0, 2), ("C5", 2, 2), ("D5", 4, 2), ("E5", 6, 2), ("E5", 8, 3), ("D5", 11, 1), ("D5", 12, 4)]
P4 = [("C5", 0, 2), ("C5", 2, 2), ("D5", 4, 2), ("E5", 6, 2), ("D5", 8, 3), ("C5", 11, 1)]
def mel(seq, v=0.74, octv=False, third=False):
    TH = {0: 3, 2: 3, 4: 4, 5: 3, 7: 3, 9: 4, 11: 4}; out = []
    for n, b, d in seq:
        m = P(n); out.append((m, b, d * 0.9, "R", v))
        if octv: out.append((m - 12, b, d * 0.9, "R", v - 0.16))
        if third: out.append((m - TH[m % 12], b, d * 0.9, "R", v - 0.22))
    return out
CH = {"C": ["C3", "E3", "G3"], "G": ["G2", "B2", "D3"]}
L = lambda n, b, d, v=0.48: (P(n), b, d, "L", v)
sh = lambda seq, k: [(n, b + k, d) for n, b, d in seq]
# Grade 1: one long bass note per bar
A = mel(P1, 0.72) + [L("C3", 0, 8), L("G2", 8, 8)]
# Grade 3: root + fifth, half notes
B = mel(P2, 0.72)
for b, c in [(0, "C"), (8, "G")]: r, _, f = CH[c]; B += [L(r, b, 3.8, 0.5), L(f, b + 4, 3.8, 0.44)]
# Grade 5: both phrases, Alberti bass in 8ths
C = mel(P1 + sh(P2, 16), 0.76)
for b, c in [(0, "C"), (8, "G"), (16, "C"), (24, "G")]:
    r, t, f = CH[c]; C += [L(n, b + i, 0.95, 0.42) for i, n in enumerate([r, f, t, f] * 2)]
# Grade 8: tune in octaves + thirds, octave bass + rolling 8ths, final rolled C chord on the last note
D = mel(P1 + sh(P4, 16), 0.86, octv=True, third=True)
for b, c in [(0, "C"), (8, "G"), (16, "C"), (24, "G")]:
    r, t, f = CH[c]; lo = (P(r) - 12 if P(r) >= 48 else P(r) + 12)
    D += [L(r, b, 3.5, 0.62), (lo, b, 3.5, "L", 0.55), L(r, b + 4, 3.5, 0.58), (lo, b + 4, 3.5, "L", 0.5)]
    D += [(P(n) + 12, b + i, 0.9, "L", 0.4) for i, n in enumerate([r, f, t, f, r, f, t, f]) if b + i < 28]
F = 28
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["C2", "G2", "C3", "E3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["E4", "G4", "C5", "E5", "G5"])]
dsec = F * 60 / 480
make(HERE, [(A, 16, 300, None), (B, 16, 320, None), (C, 32, 420, None), (D, 28, 480, None)], F,
     {"piece": "Ode to Joy (Beethoven) 🎶", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={3: [0, 8, 16, 24]}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Ode to Joy", "sub": "Beethoven · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 48,
           "milestone": "Bars 1–8 hands together at 60%"})
