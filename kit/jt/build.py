# Retention version: melody from frame 0, Grade 8 answer on the final chord, plan phone during D, tail 1.4 s.
# Guess the grade: Joy to the World (tune Antioch, Lowell Mason 1839, public domain). D major 2/4, unit = 16th.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
JW = [("D5",0,4),("C#5",4,3),("B4",7,1),("A4",8,6),("G4",14,2),("F#4",16,4),("E4",20,4),("D4",24,6),("A4",30,2),
      ("B4",32,6),("B4",38,2),("C#5",40,6),("C#5",46,2),("D5",48,8)]
H = [(0,"D3",["F#3","A3"]),(8,"G2",["B3","D4"]),(16,"A2",["C#4","G3"]),(24,"D3",["F#3","A3"]),(32,"G2",["B3","D4"]),(40,"A2",["C#4","E4"]),(48,"D3",["F#3","A3"])]
def mel(sh=0, v=0.74, lo=0, d0=None, d1=None, octv=False):
    out = []
    for n, t, d in JW:
        if (d0 is not None and t < d0) or (d1 is not None and t >= d1): continue
        out.append((P(n) - lo, t - sh, d * 0.92, "R", v))
        if octv: out.append((P(n) - lo - 12, t - sh, d * 0.92, "R", v - 0.2))
    return out
# Grade 1: bars 1-2, melody + one bass note per bar
A = mel(d1=16) + [(P("D3"), 0, 7.8, "L", 0.45), (P("G2"), 8, 7.8, "L", 0.45)]
# Grade 3: bars 3-4, root/fifth in 8ths
B = mel(sh=16, d0=16, d1=32)
for b, r in [(16, "A2"), (24, "D3")]:
    for i in range(4): B.append((P(r) + (7 if i % 2 else 0), b - 16 + 2 * i, 1.8, "L", 0.44))
# Grade 5: bars 5-7, melody + broken-chord 8ths LH
C = mel(sh=32, d0=32)
for b, r, ch in H[4:]:
    for i, n in enumerate([r, ch[0], ch[1], ch[0]]): C.append((P(n), b - 32 + 2 * i, 1.8, "L", 0.48 if i == 0 else 0.4))
# Grade 8: whole phrase in octaves + 16th broken-chord LH, run, rolled D
D = mel(octv=True, v=0.86, d1=48)
for b, r, ch in H[:6]:
    pat = [r, ch[0], ch[1], ch[0]] * 2
    D += [(P(n), b + i, 0.95, "L", 0.56 if i % 4 == 0 else 0.44) for i, n in enumerate(pat)]
    D.append((P(r) - 12 if P(r) - 12 >= 36 else P(r), b, 7.5, "L", 0.55))
RUN = ["A4", "B4", "C#5", "D5", "E5", "F#5", "G5", "A5"]
D += [(P(n), 48 + j * 0.5, 0.5, "R", 0.6 + 0.03 * j) for j, n in enumerate(RUN)] + [(P("A2"), 48, 4, "L", 0.6), (P("A3"), 48, 4, "L", 0.5)]
F = 52
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["D2", "A2", "D3", "F#3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["F#4", "A4", "D5", "F#5", "A5"])]
dsec = F * 60 / 620
make(HERE, [(A, 16, 400, None), (B, 16, 400, None), (C, 24, 480, None), (D, 52, 620, None)], F,
     {"piece": "Joy to the World ⭐", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={3: [0, 8, 16, 24, 32, 40]}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Joy to the World", "sub": "Mason / Handel · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 40,
           "milestone": "Bars 1–8 hands together at 60%"})
