# Comment reply (EXAMPLE comment, labelled on screen): "Grade 6, 30 min a day, 5 days a week. Can I learn Clair de Lune?" -> the real example plan (W1 D1 opening theme left hand 40% / 36 BPM).
# Clair de Lune (Debussy, public domain): opening theme, simplified transcription. Db major 9/8, unit = 8th. ~17 s, plan phone during D, tail 1.4 s.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
# (lower, upper, start, dur): the descending thirds of the opening
TH = [("F4", "Ab4", 1, 9), ("Eb4", "Gb4", 10, 1), ("F4", "Ab4", 11, 1), ("Eb4", "Gb4", 12, 6),
      ("Db4", "F4", 19, 9), ("C4", "Eb4", 28, 1), ("Db4", "F4", 29, 1), ("C4", "Eb4", 30, 6)]
def lo(hi, v=0.6, sh=0): return [(P(a), s - sh, d * 0.95, "L", v) for a, b, s, d in TH if s < hi]
def up(hi, v=0.62, sh=0): return [(P(b) + 12, s - sh, d * 0.95, "R", v) for a, b, s, d in TH if s < hi]
A = lo(12, 0.58, sh=1)                       # Week 1 Day 1: opening theme, left hand
B = up(12, 0.6, sh=1)                        # right hand
C = lo(18, 0.6, sh=1) + up(18, 0.64, sh=1)   # hands together, bars 1-2
D = lo(36, 0.68, sh=19) + up(36, 0.74, sh=19)  # bars 3-4, fuller
D = [(m, b, d, h, v) for m, b, d, h, v in D if b >= 0] + [(P("Db3"), 0, 16, "L", 0.42), (P("Ab2"), 8, 8, "L", 0.4)]
F = 17
ARP = ["Db3", "Ab3", "Db4", "F4", "Ab4", "Db5", "F5", "Ab5"]
D += [(P(n), F - 2 + j * 0.25, 4, "R" if P(n) >= 60 else "L", 0.5 + 0.03 * j) for j, n in enumerate(ARP)]
D += [(P(n), F + j * 0.08, 30, "L", 0.75) for j, n in enumerate(["Db2", "Ab2", "Db3", "F3"])]
D += [(P(n), F + 0.3 + j * 0.08, 30, "R", 0.7 + 0.02 * j) for j, n in enumerate(["Ab3", "Db4", "F4", "Ab4", "Db5", "F5"])]
make(HERE, [(A, 11, 165, 9), (B, 11, 195, 9), (C, 17, 290, 9), (D, F, 270, 9)], F,
     {"piece": "Example comment 💬", "q": "“Grade 6, 30 min a day, 5 days a week. Can I learn <span class='hl'>Clair de Lune</span>?”", "labels": ["LH", "RH", "2H", "🌙"],
      "chips": ["Day 1 · left hand · 40% 🐢", "Right hand", "Hands together", "The goal 🌙"], "wait": "here's your Day 1 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 1010,
      "endq": "Yes. Start <span class='hl'>slow</span> 🌙<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Which grade are you? · betweenlessons.org</div>", "end2": ""},
     tail=1.4, lastrev=0.0,
     plan={"at": -(F * 60 / 270) + 0.7, "top": 110, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 30 min", "piece": "Clair de Lune", "sub": "Debussy · Grade 6 · 5 days/week",
           "chips": ["Opening theme", "Left hand"], "mins": [5, 20, 5], "tempo": 40, "bpm": 36,
           "milestone": "Opening theme hands together"})
