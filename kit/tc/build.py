# Bach Toccata in D minor BWV 565 opening (public domain): Grade 1 vs Grade 8 (levels Grade 1/3/5/8). Unit = 16th.
# Retention version: ~16 s, motif from frame 0, Grade 8 lands on the final D minor chord, plan phone during Grade 8, tail 1.4 s.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
def mot(top=5, o=0, v=0.8, h="R", hold=(4, 3, 5)):
    a, c, d = hold; A_, G_, F_, E_, D_, Cs = (f"A{top}", f"G{top}", f"F{top}", f"E{top}", f"D{top}", f"C#{top}")
    seq = [(A_, 0, 0.5), (G_, 0.5, 0.5), (A_, 1, a - 1)]; b = a
    for n in (G_, F_, E_, D_): seq.append((n, b, 1)); b += 1
    seq += [(Cs, b, c), (D_, b + c, d)]
    return [(P(n), x + o, dd * 0.95, h, v) for n, x, dd in seq], b + c + d
# Grade 1: plain line (no mordent), one bass note each
m, _ = mot(v=0.7); m = [x for x in m if x[1] >= 1]; m[0] = (m[0][0], 0, 2.9, "R", 0.7)
A = [(mm, b - 1 if b >= 1 else b, d, h, v) for mm, b, d, h, v in m]
A[0] = (P("A5"), 0, 2.9, "R", 0.7)
A += [(P("D3"), 0, 6.5, "L", 0.45), (P("A2"), 7, 2.8, "L", 0.45), (P("D3"), 10, 3.8, "L", 0.45)]
# Grade 3: with the mordent, left hand doubles an octave lower
B, nb = mot(v=0.78); B += mot(top=4, v=0.6, h="L")[0]
# Grade 5: octaves in the right hand, then the diminished chord and D minor
C, nc = mot(top=5, v=0.8, hold=(3, 2, 3)); C += mot(top=4, v=0.62, hold=(3, 2, 3))[0]
C += [(P(n), nc + j * 0.12, 5.6, "L" if P(n) < 60 else "R", 0.7) for j, n in enumerate(["C#3", "E3", "G3", "A#3", "C#4", "E4", "G4"])]
C += [(P(n), nc + 6 + j * 0.12, 5.6, "L" if P(n) < 60 else "R", 0.75) for j, n in enumerate(["D3", "A3", "D4", "F4", "A4"])]
# Grade 8: motif in octaves, answered an octave lower, dim7 arpeggio up the keyboard, rolled D minor
D, n1 = mot(top=5, v=0.88, hold=(3, 2, 3)); D += mot(top=4, v=0.7, hold=(3, 2, 3))[0]
D2, _ = mot(top=4, o=n1, v=0.85, hold=(3, 2, 3)); D += D2 + [(mm - 12, b, d, "L", 0.7) for mm, b, d, h, v in D2]
D += [(P("D2"), n1 * 2 - 3, 2.8, "L", 0.7), (P("A2"), n1 * 2 - 3, 2.8, "L", 0.6)]
RUN = ["C#3", "E3", "G3", "A#3", "C#4", "E4", "G4", "A#4", "C#5", "E5", "G5", "A#5"]
s = n1 * 2; D += [(P(n), s + j, 0.95, "L" if P(n) < 60 else "R", 0.6 + 0.025 * j) for j, n in enumerate(RUN)]
F = s + len(RUN)
D += [(P(n), F + j * 0.06, 30, "L", 0.92) for j, n in enumerate(["D2", "A2", "D3", "F3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["A4", "D5", "F5", "A5"])]
LV = [(A, 14, 280, None), (B, nb, 320, None), (C, nc + 12, 380, None), (D, F, 480, None)]
dsec = F * 60 / 480
print("units", nb, nc, n1, F)
make(HERE, LV, F,
     {"piece": "Toccata in D minor (Bach) 🦇", "q": "Grade 1 vs <span class='hl'>Grade 8</span>", "labels": ["1", "3", "5", "8"],
      "chips": ["Grade 1", "Grade 3", "Grade 5", "Grade 8 🔥"], "wait": "wait for Grade 8 🔥", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     kicks={3: [0, 3, n1, n1 + 3]}, tail=1.4,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Toccata in D minor", "sub": "Bach · your grade",
           "chips": ["Opening", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 32,
           "milestone": "Opening hands together at 50%"})
