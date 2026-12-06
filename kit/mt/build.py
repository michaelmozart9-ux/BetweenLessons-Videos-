# Retention version: melody from frame 0, Grade 8 answer on the final chord, plan phone during D, tail 1.4 s.
# Guess the grade: Moonlight Sonata (Beethoven Op.27 No.2, public domain). A-C = 1st mvt (unit = triplet 8th), D = 3rd mvt Presto (unit = 16th).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
def trip(chords, v=0.5):  # chords: list of (start_unit, [3 notes]) each lasting 3 units (one beat)
    return [(P(n), s + i, 0.95, "R", v + (0.05 if i == 0 else 0)) for s, ch in chords for i, n in enumerate(ch)]
CM = ["G#3", "C#4", "E4"]
# Grade 1: bar 1, triplets + one held C#
A = trip([(b, CM) for b in range(0, 12, 3)], 0.52) + [(P("C#3"), 0, 11.8, "L", 0.48)]
# Grade 3: bars 3-4 (A, D, G#7 resolving) + bass
B = trip([(0, ["A3", "C#4", "E4"]), (3, ["A3", "C#4", "E4"]), (6, ["A3", "D4", "F#4"]), (9, ["A3", "D4", "F#4"]),
          (12, ["G#3", "B#3", "F#4"]), (15, ["G#3", "C#4", "E4"]), (18, ["G#3", "C#4", "D#4"]), (21, ["F#3", "B#3", "D#4"])], 0.5)
B += [(P("A2"), 0, 5.8, "L", 0.5), (P("F#2"), 6, 5.8, "L", 0.5), (P("G#2"), 12, 11.8, "L", 0.5)]
# Grade 5: bars 5-6, melody G#.G# | G# (half) G#.G# | over triplets + bass octaves
C = trip([(b, CM) for b in range(0, 24, 3)], 0.46)
C += [(P("G#4"), 9, 2.2, "R", 0.78), (P("G#4"), 11.25, 0.7, "R", 0.74), (P("G#4"), 12, 5.8, "R", 0.8), (P("G#4"), 21, 2.2, "R", 0.78), (P("G#4"), 23.25, 0.7, "R", 0.74)]
C += [(P("C#2"), 0, 11.8, "L", 0.5), (P("C#3"), 0, 11.8, "L", 0.42), (P("C#2"), 12, 11.8, "L", 0.5), (P("C#3"), 12, 11.8, "L", 0.42)]
# Grade 8: 3rd movement Presto agitato, rising 16th arpeggios + two stabs per bar, 8th-note bass
D = []
for bar, (arp, stab, bass) in enumerate([(["G#2", "C#3", "E3", "G#3", "C#4", "E4", "G#4", "C#5", "E5", "G#5"], ["C#5", "E5", "G#5"], "C#2"),
                                         (["G#2", "B#2", "D#3", "F#3", "G#3", "B#3", "D#4", "F#4", "G#4", "B#4"], ["B#4", "D#5", "F#5"], "B#1")]):
    o = 16 * bar
    D += [(P(n), o + 1 + j, 0.95, "R" if P(n) >= 60 else "L", 0.6 + 0.025 * j) for j, n in enumerate(arp)]
    D += [(P(n), o + s, 0.8, "R", 0.86) for s in (12, 14) for n in stab]
    D += [(P(bass), o + s, 0.9, "L", 0.6) for s in range(0, 16, 2)] + [(P(bass) + 12, o + s, 0.9, "L", 0.46) for s in (12, 14)]
RUN = ["G#3", "B#3", "D#4", "F#4", "G#4", "B#4", "D#5", "F#5"]
D += [(P(n), 32 + j * 0.5, 0.5, "R", 0.6 + 0.03 * j) for j, n in enumerate(RUN)] + [(P("G#2"), 32, 4, "L", 0.62)]
F = 36
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["C#2", "G#2", "C#3", "E3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["G#4", "C#5", "E5", "G#5"])]
dsec = F * 60 / 600
make(HERE, [(A, 12, 220, None), (B, 24, 330, None), (C, 24, 380, None), (D, 36, 600, None)], F,
     {"piece": "Moonlight Sonata 🌙", "q": "Guess the <span class='hl'>grade</span>", "labels": ["A", "B", "C", "D"],
      "chips": ["Grade ? 🤔", "Grade ? 🤔", "Grade ? 🤔", "Grade ? 🔥"], "answers": ["Grade 1 ✅", "Grade 3 ✅", "Grade 5 ✅", "Grade 8 ✅"],
      "wait": "comment your guess 👇", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     answers=True, kicks={3: [0, 12, 16, 28]}, tail=1.4, lastrev=0.0,
     plan={"at": -dsec + 0.6, "top": -30, "scale": 0.58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Moonlight Sonata", "sub": "Beethoven · your grade",
           "chips": ["Bars 1–4", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 24,
           "milestone": "Bars 1–9 hands together at 60%"})
