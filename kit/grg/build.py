# Guess the grade: God Rest Ye Merry Gentlemen (traditional English carol, public domain). E minor, unit = 8th, opening pickup counted as beat 1.
# A-D = Grade 1/3/5/8. Sneak-peek hook: 1 s of D first (question only, no answer). Ends on rolled E minor (loops to the first E).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
M = [("E4",0,2),("E4",2,2),("B4",4,2),("B4",6,2),("A4",8,2),("G4",10,2),("F#4",12,2),("E4",14,2),
     ("D4",16,2),("E4",18,2),("F#4",20,2),("G4",22,2),("A4",24,2),("B4",26,6)]
H = ["Em", "Em", "Am", "B7", "G", "Em", "B7", "B7"]
CH = {"Em": ("E3", ["G3", "B3"], "B2"), "Am": ("A2", ["E3", "C4"], "E3"), "B7": ("B2", ["D#3", "A3"], "F#2"), "G": ("G2", ["D3", "B3"], "D3")}
def mel(d0, d1, v, k=.85): return [(P(n), t - d0, d * k, "R", v) for n, t, d in M if d0 <= t < d1]
def oom(d0, d1, v, full=False):
    out = []
    for b in range(d0, d1, 4):
        r, c, alt = CH[H[b // 4]]
        for j, x in ((0, r), (2, alt)):
            out += [(P(x), b - d0 + j, .9, "L", v)] + [(P(y), b - d0 + j + 1, .7, "L", v - .08) for y in c]
            if full and P(x) - 12 >= 36: out.append((P(x) - 12, b - d0 + j, .9, "L", v - .04))
    return out
A = mel(0, 16, .72) + [(P("E3"), 0, 7.6, "L", .42), (P("A2"), 8, 3.8, "L", .42), (P("B2"), 12, 3.8, "L", .42)]            # G1: tune + one held note
B = mel(16, 32, .74)                                                                                                         # G3: tune + bass on each half bar
for b in range(16, 32, 4): r, c, alt = CH[H[b // 4]]; B += [(P(r), b - 16, 1.7, "L", .48), (P(alt), b - 14, 1.7, "L", .44)]
C = mel(0, 32, .78) + [(m - 12, b, d, h, v - .2) for m, b, d, h, v in mel(0, 32, .78)] + oom(0, 32, .5)                       # G5: octaves + chords
D = []                                                                                                                       # G8: broken octaves in 16ths + octave stride
for n, t, d in M:
    m = P(n)
    for k in range(int(d * 2)): D.append((m - 12 if k % 2 == 0 else m, t + k * .5, .42, "R", .84 if k % 2 == 0 else .8))
D += oom(0, 32, .62, full=True)
RUN = ["E4","F#4","G4","A4","B4","C5","D#5","E5","F#5","G5"]
D += [(P(n), 32 + j * .4, .4, "R", .62 + .025 * j) for j, n in enumerate(RUN)] + [(P("B2"), 32, 4, "L", .66), (P("B3"), 32, 4, "L", .54)]
F = 36
D += [(P(n), F + j * .06, 30, "L", .92) for j, n in enumerate(["E2", "B2", "E3", "G3", "B3"])]
D += [(P(n), F + .25 + j * .06, 30, "R", .84 + .02 * j) for j, n in enumerate(["E4", "G4", "B4", "E5", "G5", "B5"])]
dsec = F * 60 / 480
make(HERE, [(A, 16, 320, None), (B, 16, 340, None), (C, 32, 420, None), (D, 36, 480, None)], F,
     {"piece": "God Rest Ye Merry Gentlemen 🎄", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"], "wait": "comment your guess 👇", "peekText": "wait for D 👀", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, lastrev=0.0, kicks={2: list(range(0, 32, 4)), 3: list(range(0, 32, 2))}, tail=1.4, peek=(8, 1.0),
     plan={"at": -dsec + .6, "top": -30, "scale": .58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "God Rest Ye Merry", "sub": "Traditional · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 40, "milestone": "Bars 1–8 hands together at 50%"})
