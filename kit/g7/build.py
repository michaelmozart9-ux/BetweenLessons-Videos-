# Guess the song #7: Ode to Joy (Beethoven), Canon in D (Pachelbel), Spring (Vivaldi), Turkish March (Mozart). All public domain.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
def seq(spec, b=0, v=0.74, stac=0.9, h="R", sh=0):
    out = []
    for n, d in spec:
        if n != "r": out.append((P(n) + sh, b, d * stac, h, v))
        b += d
    return out
# 1 Ode to Joy (unit = quarter), C major
OJ = [("E5",1),("E5",1),("F5",1),("G5",1),("G5",1),("F5",1),("E5",1),("D5",1),("C5",1),("C5",1),("D5",1),("E5",1),("E5",1.5),("D5",0.5),("D5",2)]
A = seq(OJ, v=0.72) + N(("C3", 0, 3.8), ("G2", 4, 3.8), ("C3", 8, 3.8), ("G2", 12, 3.8), h="L", v=0.44)
# 2 Canon in D (unit = 8th), the famous 8th-note line over the ground bass
EI = ["D5","F#5","A5","G5","F#5","D5","F#5","E5","D5","B4","D5","A4","G4","B4","A4","G4"]
B = [(P(n), 2 * i, 1.8, "R", 0.76) for i, n in enumerate(EI[:8])]
for i, n in enumerate(["D3","A2","B2","F#2"]):
    r = P(n) if P(n) >= 40 else P(n) + 12; B += [(r, 4 * i, 1.8, "L", 0.46), (r + 7, 4 * i + 2, 1.6, "L", 0.4)]
# 3 Vivaldi Spring (unit = 16th), E major, theme + held chords
SP = [("E5",2),("G#5",2),("G#5",2),("G#5",2),("F#5",1),("E5",1),("B5",6),("B5",1),("A5",1),
      ("G#5",2),("G#5",2),("G#5",2),("F#5",1),("E5",1),("B5",6),("B5",1),("A5",1)]
C = seq(SP, 0, 0.78) + [(P(n) - 4 if n in ("G#5",) else P(n) - 3 if n in ("B5",) else P(n) - 12, b, d, "R", 0.4) for n, b, d in [("B5", 10, 6), ("B5", 26, 6)]]
for b0, ch in [(0, ["E3","B3","E4"]), (8, ["E3","B3","E4"]), (16, ["E3","B3","E4"]), (24, ["E3","B3","E4"])]:
    C += [(P(n), b0, 3.6, "L", 0.42) for n in ch] + [(P(ch[0]), b0 + 4, 3.6, "L", 0.4)]
# 4 Turkish March (unit = 16th) FAST in octaves with oom-pah LH, run, rolled A minor
TM = [("B4",1),("A4",1),("G#4",1),("A4",1),("C5",4),("D5",1),("C5",1),("B4",1),("C5",1),("E5",4),
      ("F5",1),("E5",1),("D#5",1),("E5",1),("B5",1),("A5",1),("G#5",1),("A5",1),("B5",1),("A5",1),("G#5",1),("A5",1),("C6",4)]
D = seq(TM, 0, 0.86, 0.9) + seq(TM, 0, 0.64, 0.9, sh=-12)
for n, b, ch in [("A2",4,["C3","E3"]),("A2",8,["C3","E3"]),("A2",12,["C3","E3"]),("E2",16,["B2","E3"]),("A2",20,["C3","E3"]),("E2",24,["B2","E3"]),("A2",28,["C3","E3"])]:
    D += [(P(n), b, 1.8, "L", 0.6), (P(n) + 12, b, 1.8, "L", 0.48)] + [(P(c), b + 2, 1.6, "L", 0.5) for c in ch]
RUN = ["A4","B4","C5","D5","E5","F5","G#5","A5"]
D += [(P(n), 32 + j * 0.5, 0.5, "R", 0.62 + 0.03 * j) for j, n in enumerate(RUN)] + [(P("E2"), 32, 4, "L", 0.62), (P("E3"), 32, 4, "L", 0.5)]
F = 36
D += [(P(n), F + j * 0.06, 30, "L", 0.92) for j, n in enumerate(["A2", "E3", "A3", "C4"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.84 + 0.02 * j) for j, n in enumerate(["E4", "A4", "C5", "E5", "A5"])]
make(HERE, [(A, 16, 320, None), (B, 16, 400, None), (C, 32, 560, None), (D, 36, 720, None)], F,
     {"piece": "Guess the song #7 🎵", "q": "Easy → <span class='hl'>Impossible</span> 💀", "labels": ["#1", "#2", "#3", "#4"],
      "chips": ["Easy", "Medium", "Hard", "Impossible 💀"], "answers": ["Ode to Joy ✅", "Canon in D ✅", "Vivaldi Spring ✅", "Turkish March ✅"],
      "wait": "#4 is IMPOSSIBLE 💀", "rows": [], "rowsize": 52,
      "endq": "How many did <span class='hl'>you</span> get?<div style='font-size:44px;font-weight:800;color:#F2C66B;margin-top:14px'>Want to play one? Type it in → free Day 1 plan</div>", "end2": ""},
     answers=True, kicks={3: [0, 4, 8, 12, 16, 20, 24, 28]}, tail=6.8, ec=3.8,
     plan={"at": 1.0, "top": 430, "day": "Week 1 · Day 1 · 20 min", "piece": "Turkish March", "sub": "Mozart · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 48,
           "milestone": "Bars 1–8 hands together at 60%"})
