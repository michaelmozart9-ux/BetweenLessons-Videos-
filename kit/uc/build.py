# PRODUCT USE CASES: 3 reasons people stop practising piano, each fixed by a real feature (20-min sessions, missed day waits, Too hard = 5% slower).
# Gymnopedie No.1 (Satie, 1888, public domain). D major-ish 3/4, unit = quarter. Melody from frame 0, plan phone during D, tail 1.4 s.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
MEL = [("F#5",0,1),("A5",1,1),("G5",2,1),("F#5",3,1),("C#5",4,1),("B4",5,1),("C#5",6,1),("D5",7,1),("A4",8,3),("F#4",11,6)]
CH = {"G": ("G2", ["B3","D4","F#4"]), "D": ("D2", ["A3","C#4","F#4"])}
BARS = [(-1,"G"),(2,"D"),(5,"G"),(8,"D"),(11,"G"),(14,"D")]
def lh(t0, t1, sh, v=0.42, octv=False):
    out = []
    for b, c in BARS:
        bass, ch = CH[c]
        if t0 <= b < t1 or (b < t0 < b + 3 and b == -1):
            bb = max(b, t0)
            if b >= t0: out += [(P(bass), b - sh, 0.95, "L", v)] + ([(P(bass) - 12 + 12, b - sh, 0.95, "L", v - 0.1)] if octv else [])
            out += [(P(n), b + 1 - sh, 1.9, "L", v - 0.08) for n in ch if b + 1 >= t0]
    return out
def mel(t0, t1, sh, v=0.66, octv=False):
    out = []
    for n, t, d in MEL:
        if t0 <= t < t1:
            out.append((P(n), t - sh, d * 0.95, "R", v))
            if octv: out.append((P(n) - 12, t - sh, d * 0.95, "R", v - 0.2))
    return out
A = mel(0, 5, 0) + [(P("G2"), 0, 1.9, "L", 0.42)] + lh(0, 5, 0)                 # No time
B = mel(5, 11, 5) + lh(5, 11, 5)                                                  # Missed a day
C = mel(0, 5, 0, 0.7) + [(P("G2"), 0, 1.9, "L", 0.45)] + lh(0, 5, 0, 0.45)        # Stuck
D = mel(5, 11, 5, 0.78, octv=True) + lh(5, 11, 5, 0.5) + [(P("D2"), 0, 2.8, "L", 0.42)]
F = 6
D += [(P(n), F + j * 0.07, 30, "L", 0.8) for j, n in enumerate(["D2", "A2", "D3", "A3"])]
D += [(P(n), F + 0.3 + j * 0.07, 30, "R", 0.72 + 0.02 * j) for j, n in enumerate(["F#4", "A4", "D5", "F#5"])]
make(HERE, [(A, 5, 92, None), (B, 6, 105, None), (C, 5, 105, None), (D, F, 105, None)], F,
     {"piece": "Why you stop practising piano 😩", "q": "<span class='hl'>3 fixes</span>", "labels": ["⏱️", "📅", "🐢", "✅"],
      "chips": ["No time? Pick 20-min sessions", "Missed a day? It just waits", "Stuck? Too hard = 5% slower", "Your plan for today"], "wait": "keep watching 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900, "badgeShift": 170,
      "endq": "Free <span class='hl'>Day 1</span> plan<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Which grade are you? · betweenlessons.org</div>", "end2": ""},
     tail=1.4, lastrev=0.0,
     plan={"at": -(F * 60 / 105) + 0.5, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Gymnopédie No. 1", "sub": "Satie · your grade",
           "chips": ["Bars 1–8", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 28,
           "milestone": "Bars 1–8 hands together at 50%"})
