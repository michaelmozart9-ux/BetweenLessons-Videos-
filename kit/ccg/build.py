# Guess the grade: the Can-Can (Galop infernal, Offenbach, Orpheus in the Underworld, 1858, public domain). C major 2/4, unit = 8th. A-D = Grade 1/3/5/8.
# Sneak-peek hook: 1 s of D first (question only, no answer). Ends on rolled C major (loops to the first C).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
M = [("C5",0,4), ("D5",4,1),("F5",5,1),("E5",6,1),("D5",7,1), ("G5",8,2),("G5",10,2), ("G5",12,1),("A5",13,1),("E5",14,1),("F5",15,1),
     ("D5",16,2),("D5",18,2), ("D5",20,1),("F5",21,1),("E5",22,1),("D5",23,1), ("C5",24,1),("C6",25,1),("B5",26,1),("A5",27,1), ("G5",28,1),("F5",29,1),("E5",30,1),("D5",31,1)]
H = ["C", "G7", "C", "C", "G7", "G7", "C", "G7"]
CH = {"C": ("C3", ["E3", "G3"], "G2"), "G7": ("G2", ["F3", "B3"], "D3")}
def mel(d0, d1, v, k=.82, lo=0): return [(P(n) - lo, t - d0, d * k, "R", v) for n, t, d in M if d0 <= t < d1]
def oom(d0, d1, v, full=False):
    out = []
    for b in range(d0, d1, 4):
        r, c, alt = CH[H[b // 4]]
        for j, x in ((0, r), (2, alt)):
            out += [(P(x), b - d0 + j, .9, "L", v)] + [(P(y), b - d0 + j + 1, .7, "L", v - .08) for y in c]
            if full and P(x) - 12 >= 36: out.append((P(x) - 12, b - d0 + j, .9, "L", v - .04))
    return out
A = mel(0, 16, .72, lo=0) + [(P("C3"), 0, 3.8, "L", .42), (P("G2"), 4, 3.8, "L", .42), (P("C3"), 8, 7.6, "L", .42)]            # G1: tune + one held note
B = mel(16, 32, .74)                                                                                                         # G3: tune + bass on each beat
for b in range(16, 32, 4): r, c, alt = CH[H[b // 4]]; B += [(P(r), b - 16, 1.7, "L", .48), (P(alt), b - 14, 1.7, "L", .44)]
C = mel(0, 32, .78) + [(m - 12, b, d, h, v - .2) for m, b, d, h, v in mel(0, 32, .78) if d > 1] + oom(0, 32, .5)                  # G5: oom-pah chords + octaves on long notes
D = []                                                                                                                       # G8: broken octaves in 16ths + octave stride
for n, t, d in M:
    m = P(n)
    for k in range(int(d * 2)): D.append((m - 12 if k % 2 == 0 else m, t + k * .5, .42, "R", .84 if k % 2 == 0 else .8))
D += oom(0, 32, .62, full=True)
RUN = ["G4","A4","B4","C5","D5","E5","F5","G5","A5","B5"]
D += [(P(n), 32 + j * .4, .4, "R", .62 + .025 * j) for j, n in enumerate(RUN)] + [(P("G2"), 32, 4, "L", .66), (P("G3"), 32, 4, "L", .54)]
F = 36
D += [(P(n), F + j * .06, 30, "L", .92) for j, n in enumerate(["C2", "G2", "C3", "E3", "G3"])]
D += [(P(n), F + .25 + j * .06, 30, "R", .84 + .02 * j) for j, n in enumerate(["C4", "E4", "G4", "C5", "E5", "G5", "C6"])]
dsec = F * 60 / 480
make(HERE, [(A, 16, 310, None), (B, 16, 340, None), (C, 32, 420, None), (D, 36, 480, None)], F,
     {"piece": "The Can-Can 💃", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"], "wait": "comment your guess 👇", "peekText": "wait for D 👀", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, lastrev=0.0, kicks={2: list(range(0, 32, 4)), 3: list(range(0, 32, 2))}, tail=1.4, peek=(8, 1.0),
     plan={"at": -dsec + .6, "top": -30, "scale": .58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Can-Can", "sub": "Offenbach · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 64, "milestone": "Bars 1–8 hands together at 50%"})
