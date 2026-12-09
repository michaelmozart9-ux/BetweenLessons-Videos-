# Product-led stuck bar: The Entertainer (Joplin, 1902, public domain). Attempt #50 at full speed (wrong notes) -> right hand 50% -> hands together 70% -> full speed.
# Retention: ~17 s, melody from frame 0, clean full speed + final chord last, plan phone during D, tail 1.4 s. C major 2/4, unit = 16th.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
M = [("D4",0,1),("D#4",1,1), ("E4",2,1),("C5",3,2),("E4",5,1),("C5",6,2),("E4",8,1),("C5",9,5),
     ("C5",14,1),("D5",15,1),("D#5",16,1),("E5",17,1), ("C5",18,1),("D5",19,1),("E5",20,2),("B4",22,1),("D5",23,2),("C5",25,4)]
HARM = [(2, "C2", [16, 19, 24]), (10, "C2", [16, 19, 24]), (18, "C2", [16, 19, 24]), (22, "G2", [10, 12, 16])]
def rh(d0, d1, sh, v, octv=False, wrong=None):
    out = []
    for n, t, d in M:
        if d0 <= t < d1:
            m = P(n) + ((wrong or {}).get(t, 0)); out.append((m, t - sh, d * 0.9, "R", v))
            if octv and m >= 64: out.append((m - 12, t - sh, d * 0.9, "R", v - 0.2))
    return out
def stride(d0, d1, sh, v, octv=False, skip=()):
    out = []
    for i, (b, r, ch) in enumerate(HARM):
        L = (HARM[i + 1][0] if i + 1 < len(HARM) else 26) - b; r = P(r)
        for k in range(0, L, 4):
            t = b + k
            if not (d0 <= t < d1) or t in skip: continue
            bass = r + (7 if (k // 4) % 2 else 0) + 12
            out += [(bass, t - sh, 1.8, "L", v)] + ([(bass - 12, t - sh, 1.8, "L", v - 0.1)] if octv else [])
            out += [(r + c, t + 2 - sh, 1.6, "L", v - 0.12) for c in ch]
    return out
FULL = 340
A = rh(0, 14, 0, 0.7, wrong={6: 1, 8: -1, 9: 1}) + stride(0, 14, 0, 0.5, skip=(6,))   # attempt #50: wrong notes, LH drops out
B = rh(2, 14, 2, 0.66)                                                                 # right hand alone, 50%
C = rh(0, 14, 0, 0.72) + stride(0, 14, 0, 0.48)                                        # hands together, 70%
D = rh(0, 30, 0, 0.84, octv=True) + stride(0, 30, 0, 0.58, octv=True)                  # full speed, clean
F = 29
D += [(P(n), F + j * 0.06, 30, "L", 0.92) for j, n in enumerate(["C2", "G2", "C3", "E3", "G3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.84 + 0.02 * j) for j, n in enumerate(["C4", "E4", "G4", "C5", "E5"])]
make(HERE, [(A, 14, FULL, None), (B, 12, FULL * 0.5, None), (C, 14, FULL * 0.7, None), (D, 29, FULL, None)], F,
     {"piece": "The Entertainer 🎩", "q": "Stuck on <span class='hl'>this bar?</span>", "labels": ["❌", "RH", "2H", "✅"],
      "chips": ["Attempt #50, full speed ❌", "Right hand alone · 50% 🐢", "Hands together · 70%", "Full speed ✅"], "wait": "wait for full speed ✅", "rows": [], "rowsize": 60, "ret": True, "endqTop": 860,
      "endq": "Too hard? Next session <span class='hl'>5% slower</span><div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Which grade are you? · betweenlessons.org</div>", "end2": ""},
     kicks={3: [2, 10, 18, 22]}, tail=1.4, lastrev=0.0,
     sfx=[("buzz", 0, 6, 0.05), ("buzz", 0, 9, 0.06), ("scratch", 0, 13, 0.05)],
     plan={"at": -(F * 60 / FULL) + 0.7, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "The Entertainer", "sub": "Joplin · your grade",
           "chips": ["Bars 1–4", "Hands separate"], "mins": [5, 10, 5], "tempo": 50, "bpm": 40,
           "milestone": "Bars 1–8 hands together at 70%"})
