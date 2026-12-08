# Retention version: melody from frame 0, Grade 8 answer on the final chord, plan phone during D, tail 1.4 s.
# Guess the grade: Beethoven Symphony No.5 opening (public domain). C minor, unit = 8th. Motif: (rest) G G G Eb~ | (rest) F F F D~
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
MOT = [("G4", 1, 1), ("G4", 2, 1), ("G4", 3, 1), ("Eb4", 4, 4), ("F4", 9, 1), ("F4", 10, 1), ("F4", 11, 1), ("D4", 12, 4)]
def mot(sh=0, o=0, v=0.75, h="R", stac=0.85):
    return [(P(n) + sh, b + o, d * (0.97 if d > 1 else stac), h, v) for n, b, d in MOT]
# Grade 1: motif, one hand, one bass note under each long note
A = mot(o=-1) + [(P("C3"), 3, 3.8, "L", 0.45), (P("G2"), 11, 3.8, "L", 0.45)]  # shifted: first G at frame 0
# Grade 3: unison octaves, both hands (like the orchestra)
B = mot(v=0.78) + mot(-12, v=0.62, h="L")
# Grade 5: RH octaves + LH chords, then again with LH tremolo
C = mot(v=0.8) + mot(12, v=0.6) + mot(0, 16, v=0.8) + mot(12, 16, v=0.6)
C += [(P(n), 4, 3.8, "L", 0.45) for n in ["C3", "Eb3", "G3"]] + [(P(n), 12, 3.8, "L", 0.45) for n in ["B2", "D3", "G3"]]
for k in range(16):
    lo, hi = (("C3", "G3") if k < 8 else ("B2", "G3")); s = 20 + k * 0.5 if k < 8 else 20 + k * 0.5 + 4
    C.append((P(lo if k % 2 == 0 else hi), s, 0.45, "L", 0.42))
# Grade 8: octaves + chords, stride octave bass, motif repeated an octave up, run, rolled C minor
D = mot(v=0.86) + mot(-12, v=0.66, h="L") + mot(12, 16, v=0.86) + mot(0, 16, v=0.66)
D += [(P(n), 4, 3.8, "R", 0.5) for n in ["C5", "Eb5"]] + [(P(n), 12, 3.8, "R", 0.5) for n in ["B4", "D5"]]
for k in range(16):  # 16th tremolo bass under the long notes, 2nd pass
    base = ("C2", "C3") if k < 8 else ("G2", "G3"); s = 20 + k * 0.5 if k < 8 else 28 + (k - 8) * 0.5
    D.append((P(base[k % 2]), s, 0.45, "L", 0.55))
for n in ["C3", "Eb3", "G3"]: D.append((P(n), 21, 2.8, "L", 0.42))
for n in ["B2", "D3", "G3"]: D.append((P(n), 29, 2.8, "L", 0.42))
RUN = ["G4", "Ab4", "B4", "C5", "D5", "Eb5", "F5", "G5"]
D += [(P(n), 32 + j * 0.5, 0.5, "R", 0.6 + 0.03 * j) for j, n in enumerate(RUN)] + [(P("G2"), 32, 4, "L", 0.62), (P("G3"), 32, 4, "L", 0.5)]
F = 36
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["C2", "G2", "C3", "Eb3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["G4", "C5", "Eb5", "G5"])]
dsec = F * 60 / 520
make(HERE, [(A, 15, 340, None), (B, 16, 380, None), (C, 32, 440, None), (D, 36, 520, None)], F,
     {"piece": "Beethoven's 5th ⚡", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={3: [1, 2, 3, 4, 9, 10, 11, 12]}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Beethoven's 5th", "sub": "Beethoven · your grade",
           "chips": ["Opening motif", "Hands separate"], "mins": [5, 10, 5], "tempo": 40, "bpm": 64,
           "milestone": "Opening hands together at 60%"})
