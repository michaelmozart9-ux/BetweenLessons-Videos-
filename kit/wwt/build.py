# Retention version: melody from frame 0, Grade 8 answer on the final G chord, plan phone during D, tail 1.4 s.
# Guess the grade: We Wish You a Merry Christmas (traditional English carol, public domain). G major 3/4, unit = 8th.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
WW = [("D5",0,2),
      ("G5",2,2),("G5",4,1),("A5",5,1),("G5",6,1),("F#5",7,1),
      ("E5",8,2),("E5",10,2),("E5",12,2),
      ("A5",14,2),("A5",16,1),("B5",17,1),("A5",18,1),("G5",19,1),
      ("F#5",20,2),("D5",22,2),("D5",24,2),
      ("B5",26,2),("B5",28,1),("C6",29,1),("B5",30,1),("A5",31,1),
      ("G5",32,2),("E5",34,2),("D5",36,1),("D5",37,1),
      ("E5",38,2),("A5",40,2),("F#5",42,2),
      ("G5",44,6)]
# bar harmony: (start, root, off-beat chord, chord beats)
H = [(2,"G2",["B3","D4"],[2,4]),(8,"C3",["E3","G3"],[2,4]),(14,"A2",["C#4","G3"],[2,4]),(20,"D3",["F#3","A3"],[2,4]),
     (26,"B2",["D#4","A3"],[2,4]),(32,"E3",["G3","B3"],[2,4]),(38,"C3",["E3","G3"],[2]),(42,"D3",["F#3","A3"],[]),(44,"G2",["B3","D4"],[2,4])]
def mel(sh=0, v=0.72, lo=0, d0=None, d1=None, octv=False):
    out = []
    for n, t, d in WW:
        if (d0 is not None and t < d0) or (d1 is not None and t >= d1): continue
        out.append((P(n) - lo, t - sh, d * 0.92, "R", v))
        if octv: out.append((P(n) - lo - 12, t - sh, d * 0.92, "R", v - 0.2))
    return out
def waltz(sh, d0, d1, v=0.5, stride=False):
    out = []
    for b, r, ch, offs in H:
        if not (d0 <= b < d1): continue
        out.append((P(r), b - sh, 1.8, "L", v))
        if stride: out.append((P(r) - 12 if P(r) - 12 >= 36 else P(r) + 12, b - sh, 1.8, "L", v - 0.1))
        for o in offs: out += [(P(n), b - sh + o, 1.6, "L", v - 0.1) for n in ch]
    return out
# Grade 1: pickup + bars 1-2, melody an octave down, one bass note per bar
A = mel(lo=12, d1=14) + [(P("G2"), 2, 5.8, "L", 0.45), (P("C3"), 8, 5.8, "L", 0.45)]
# Grade 3: bars 3-4 + pickup to 5, octave down, root on beats 1 and 3
B = mel(sh=14, lo=12, d0=14, d1=26)
for b, r in [(14, "A2"), (20, "D3")]: B += [(P(r), b - 14, 1.8, "L", 0.46), (P(r) + 7, b - 14 + 2, 1.8, "L", 0.4), (P(r), b - 14 + 4, 1.8, "L", 0.42)]
# Grade 5: bars 5-8 at pitch + oom-pah-pah waltz LH
C = mel(sh=26, d0=26, v=0.74) + waltz(26, 26, 50)
# Grade 8: whole tune in octaves + stride waltz bass + run + rolled G
D = mel(octv=True, v=0.86, d1=44) + waltz(0, 0, 44, 0.58, stride=True)
RUN = ["D5", "E5", "F#5", "G5", "A5", "B5", "C6", "B5"]
D += [(P(n), 44 + j * 0.5, 0.5, "R", 0.6 + 0.03 * j) for j, n in enumerate(RUN)] + [(P("D3"), 44, 4, "L", 0.6), (P("D2"), 44, 4, "L", 0.55)]
F = 48
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["G2", "D3", "G3", "B3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["D4", "G4", "B4", "D5", "G5"])]
dsec = F * 60 / 540
make(HERE, [(A, 14, 300, None), (B, 12, 330, None), (C, 24, 400, None), (D, 48, 540, None)], F,
     {"piece": "We Wish You a Merry Christmas 🎄", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={3: [2, 8, 14, 20, 26, 32, 38]}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "We Wish You a Merry Christmas", "sub": "Traditional · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 56,
           "milestone": "Bars 1–8 hands together at 60%"})
