# O Come, All Ye Faithful (Adeste Fideles, 18th c., public domain): Guess the grade (A-D = Grade 1/3/5/8), plan phone + end card. G major 4/4, unit = 8th, bar = 8, pickup = 2.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
M = [("G4",0,2), ("G4",2,4),("D4",6,2),("G4",8,2), ("A4",10,4),("D4",14,4), ("B4",18,2),("A4",20,2),("B4",22,2),("C5",24,2), ("B4",26,4),("A4",30,2),("G4",32,2)]
HARM = [(2, 8, "G2", [0, 4, 7]), (10, 8, "D2", [0, 4, 7]), (18, 4, "G2", [0, 4, 7]), (22, 4, "C3", [0, 4, 7]), (26, 4, "G2", [0, 4, 7]), (30, 4, "D2", [0, 4, 7, 10])]
def mel(v, upto=99, oct=False, third=False):
    out = []
    for n, b, d in M:
        if b >= upto: continue
        m = P(n); out.append((m, b, d * 0.9, "R", v))
        if oct: out.append((m + 12 if m < 67 else m - 12, b, d * 0.9, "R", v - 0.2))
        if third and d >= 4: out.append((m - 4 if n[0] in "GC" else m - 3, b, d * 0.9, "R", v - 0.24))
    return out
# Grade 1: pickup + bars 1-2, one bass note per bar
A = mel(0.68, upto=18) + [(P("G3"), 2, 7.5, "L", 0.45), (P("D3"), 10, 7.5, "L", 0.45)]
# Grade 3: 4 bars, bass root + fifth in half notes
B = mel(0.72)
for b0, L, r, ch in HARM:
    r = P(r) + (12 if P(r) < 45 else 0); B += [(r, b0, L / 2 - 0.2 if L == 8 else L - 0.2, "L", 0.48)] + ([(r + 7, b0 + 4, 3.8, "L", 0.44)] if L == 8 else [])
# Grade 5: harmony third under long notes + broken chord 8ths
C = mel(0.76, third=True)
for b0, L, r, ch in HARM:
    r = P(r) + (12 if P(r) < 43 else 0); pat = [0, 7, 12, 7]
    C += [(r + pat[k % 4], b0 + k, 0.9, "L", 0.46) for k in range(L)]
# Grade 8: melody in octaves, stride LH (octave bass on 1 and 3, chord on 2 and 4), run into rolled G major
D = mel(0.86, oct=True)
for b0, L, r, ch in HARM:
    r = P(r)
    for k in range(0, L, 4): D += [(r, b0 + k, 1.8, "L", 0.62), (r + 12, b0 + k, 1.8, "L", 0.5)] + [(r + 12 + c, b0 + k + 2, 1.6, "L", 0.42) for c in ch[1:]]
RUN = ["D4", "E4", "F#4", "G4", "A4", "B4", "C5", "D5"]
D += [(P(n), 33 + j * 0.25, 0.25, "R", 0.6 + 0.03 * j) for j, n in enumerate(RUN)]
F = 35
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["G2", "D3", "G3", "B3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["D4", "G4", "B4", "D5", "G5"])]
make(HERE, [(A, 18, 300, None), (B, 34, 520, None), (C, 34, 540, None), (D, 35, 560, None)], F,
     {"piece": "Guess the grade: O Come All Ye Faithful", "q": "Grade 1? 5? <span class='hl'>8?</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60,
      "endq": "Which grade are <span class='hl'>you</span>? 🎹<div style='font-size:44px;font-weight:800;color:#F2C66B;margin-top:14px'>Type the piece in → free Day 1 plan</div>", "end2": ""},
     answers=True, kicks={3: [2, 10, 18, 26]}, tail=6.8, ec=3.8,
     plan={"at": 1.0, "top": 430, "day": "Week 1 · Day 1 · 20 min", "piece": "O Come, All Ye Faithful", "sub": "Adeste Fideles · your grade",
           "chips": ["Bars 1–8", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 40,
           "milestone": "Bars 1–8 hands together at 60%"})
