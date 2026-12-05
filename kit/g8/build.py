# Guess the song #8 (retention cut ~14 s): Ode to Joy (Beethoven), Beethoven's 5th, The Entertainer (Joplin, d. 1917), Flight of the Bumblebee (Rimsky-Korsakov, d. 1908). All public domain.
# Starts on E5 (Ode to Joy), ends on rolled A minor with E on top -> loops.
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
# 2 Beethoven 5: two motifs, melody + octave below (unit = 8th)
M5 = [("r", 1), ("G4", 1), ("G4", 1), ("G4", 1), ("Eb4", 4), ("r", 1), ("F4", 1), ("F4", 1), ("F4", 1), ("D4", 6)]
B = seq(M5, v=0.82, stac=0.8) + seq(M5, v=0.62, stac=0.8, h="L", sh=-12)
# 3 The Entertainer (unit = 16th), ragtime oom-pah left hand
ENT = [("D4", 1), ("D#4", 1), ("E4", 2), ("C5", 2), ("E4", 2), ("C5", 2), ("E4", 2), ("C5", 6),
       ("C5", 1), ("D5", 1), ("D#5", 1), ("E5", 1), ("C5", 1), ("D5", 1), ("E5", 2), ("B4", 1), ("D5", 2), ("C5", 5)]
C = seq(ENT, v=0.78, stac=0.85)
for b in range(2, 36, 4):
    root, ch = ("G2", ["F3", "B3"]) if 26 <= b < 30 else ("C3", ["E3", "G3"])
    C += [(P(root), b, 1.6, "L", 0.5)] + [(P(x), b + 2, 1.4, "L", 0.42) for x in ch]
# 4 Flight of the Bumblebee (16ths, chromatic descent, then an octave down)
FB = ["E5", "D#5", "D5", "C#5", "D5", "C#5", "C5", "B4", "C5", "B4", "A#4", "A4", "G#4", "G4", "F#4", "F4"]
D = []
for k, sh in enumerate([0, -12]): D += [(P(n) + sh, k * 16 + i, 0.9, "A", 0.78) for i, n in enumerate(FB)]
D += N(("A2", 0, 2), ("A2", 8, 2), ("A2", 16, 2), ("E2", 24, 2), h="L", v=0.6)
F = 34
D += [(P(n), F + j * 0.06, 26, "L", 0.9) for j, n in enumerate(["A2", "E3", "A3", "C4"])]
D += [(P(n), F + 0.25 + j * 0.06, 26, "R", 0.84 + 0.02 * j) for j, n in enumerate(["E4", "A4", "C5", "E5"])]
dsec = F * 60 / 680
make(HERE, [(A, 16, 300, None), (B, 18, 420, None), (C, 36, 540, None), (D, 34, 680, None)], F,
     {"piece": "Guess the song #8 🎵", "q": "Easy → <span class='hl'>Impossible</span> 💀", "labels": ["#1", "#2", "#3", "#4"],
      "chips": ["Easy", "Medium", "Hard", "Impossible 💀"], "answers": ["Ode to Joy ✅", "Beethoven's 5th ✅", "The Entertainer ✅", "Bumblebee 🐝 ✅"],
      "wait": "#4 is IMPOSSIBLE 💀", "rows": [], "rowsize": 52, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={3: [0, 8, 16, 24]}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.5, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Flight of the Bumblebee", "sub": "Rimsky-Korsakov · your grade",
           "chips": ["Bars 1–2", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 64,
           "milestone": "Bars 1–4 hands separate at 50%"})
