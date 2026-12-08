# Guess the song #9 (retention cut ~14 s): Für Elise (Beethoven), Swan Lake (Tchaikovsky), Turkish March (Mozart), Hall of the Mountain King (Grieg, in A minor). All public domain.
# Starts on E5 (Für Elise), ends on rolled A minor with E on top -> loops.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
# 1 Für Elise (unit = 16th)
FE = [("E5", 0, 1), ("D#5", 1, 1), ("E5", 2, 1), ("D#5", 3, 1), ("E5", 4, 1), ("B4", 5, 1), ("D5", 6, 1), ("C5", 7, 1),
      ("A4", 8, 3), ("C4", 11, 1), ("E4", 12, 1), ("A4", 13, 1), ("B4", 14, 3), ("E4", 17, 1), ("G#4", 18, 1), ("B4", 19, 1), ("C5", 20, 3)]
A = [(P(n), b, d, "R", 0.72) for n, b, d in FE] + N(("A2", 8, 0.9), ("E3", 9, 0.9), ("A3", 10, 0.9), ("E2", 14, 0.9), ("E3", 15, 0.9), ("G#3", 16, 0.9), ("A2", 20, 0.9), ("E3", 21, 0.9), ("A3", 22, 2), h="L", v=0.44)
# 2 Swan Lake theme (unit = 8th)
SL = [("F#5", 0, 4), ("B4", 4, 1), ("C#5", 5, 1), ("D5", 6, 1), ("E5", 7, 1), ("F#5", 8, 4)]
B = [(P(n), b, d * 0.92, "R", 0.74) for n, b, d in SL] + N(("B2", 0, 7.6), ("F#3", 0, 7.6), ("D3", 8, 3.8), ("F#3", 8, 3.8), h="L", v=0.44)
# 3 Turkish March (unit = 16th), oom-pah left hand
TM = [("B4", 0, 1), ("A4", 1, 1), ("G#4", 2, 1), ("A4", 3, 1), ("C5", 4, 2), ("D5", 8, 1), ("C5", 9, 1), ("B4", 10, 1), ("C5", 11, 1), ("E5", 12, 2),
      ("F5", 16, 1), ("E5", 17, 1), ("D#5", 18, 1), ("E5", 19, 1), ("B5", 20, 1), ("A5", 21, 1), ("G#5", 22, 1), ("A5", 23, 1),
      ("B5", 24, 1), ("A5", 25, 1), ("G#5", 26, 1), ("A5", 27, 1), ("C6", 28, 4)]
C = [(P(n), b, d, "R", 0.76) for n, b, d in TM]
for r, b, ch in [("A2", 4, ["C3", "E3"]), ("A2", 8, ["C3", "E3"]), ("A2", 12, ["C3", "E3"]), ("E2", 16, ["B2", "E3"]), ("A2", 20, ["C3", "E3"]), ("E2", 24, ["B2", "E3"]), ("A2", 28, ["C3", "E3"])]:
    C += [(P(r), b, 1.6, "L", 0.5)] + [(P(x), b + 2, 1.4, "L", 0.42) for x in ch]
# 4 Mountain King, transposed to A minor (unit = 8th), fast, octaves + driving bass
MK = [("B3", 0, 1), ("C#4", 1, 1), ("D4", 2, 1), ("E4", 3, 1), ("F#4", 4, 1), ("D4", 5, 1), ("F#4", 6, 2),
      ("F4", 8, 1), ("C#4", 9, 1), ("F4", 10, 2), ("E4", 12, 1), ("C4", 13, 1), ("E4", 14, 2),
      ("B3", 16, 1), ("C#4", 17, 1), ("D4", 18, 1), ("E4", 19, 1), ("F#4", 20, 1), ("D4", 21, 1), ("F#4", 22, 1), ("B4", 23, 1),
      ("A4", 24, 1), ("F#4", 25, 1), ("D4", 26, 1), ("F#4", 27, 1)]
D = []
for n, b, d in MK: D += [(P(n) + 10, b, d * 0.6, "R", 0.84), (P(n) - 2, b, d * 0.6, "R", 0.6)]
for b in range(0, 28):
    r = P("E2") if (b // 2) % 2 else P("A2")
    D.append((r, b, 0.45, "L", 0.56)); D.append((r + 12, b, 0.45, "L", 0.44))
F = 28
D += [(P(n), F + j * 0.06, 26, "L", 0.9) for j, n in enumerate(["A2", "E3", "A3", "C4"])]
D += [(P(n), F + 0.25 + j * 0.06, 26, "R", 0.84 + 0.02 * j) for j, n in enumerate(["E4", "A4", "C5", "E5"])]
dsec = F * 60 / 480
make(HERE, [(A, 24, 440, None), (B, 12, 230, None), (C, 32, 640, None), (D, 28, 480, None)], F,
     {"piece": "Guess the song #9 🎵", "q": "Easy → <span class='hl'>Impossible</span> 💀", "labels": ["#1", "#2", "#3", "#4"],
      "chips": ["Easy", "Medium", "Hard", "Impossible 💀"], "answers": ["Für Elise ✅", "Swan Lake ✅", "Turkish March ✅", "Mountain King 👹 ✅"],
      "wait": "#4 is IMPOSSIBLE 💀", "rows": [], "rowsize": 52, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={3: [0, 4, 8, 12, 16, 20, 24]}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.5, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "In the Hall of the Mountain King", "sub": "Grieg · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 56,
           "milestone": "Bars 1–8 hands together at 60%"})
