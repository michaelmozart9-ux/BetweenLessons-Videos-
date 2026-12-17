# Carol of the Bells (Leontovych, 1916, d. 1921, public domain) but it gets EPIC: bells alone -> original -> faster -> EPIC. G minor 3/4, unit = 8th.
# Sneak-peek hook (1 s of EPIC first). Ends on a rolled G minor chord with Bb on top = first note of the tune (loops).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
OST = [("Bb4", 0, 2), ("A4", 2, 1), ("Bb4", 3, 1), ("G4", 4, 2)]
UP = [("D5", 0, 2), ("C5", 2, 1), ("D5", 3, 1), ("Bb4", 4, 2)]
def bar(fig, b0, v=.72, sh=0, st=.88): return [(P(n) + sh, b0 + b, d * st, "R", v) for n, b, d in fig]
BASS = ["G", "F", "Eb", "D"]
A = sum([bar(OST, 6 * i, .6, 0, .5) for i in range(4)], [])
B = sum([bar(OST, 6 * i, .74) for i in range(4)], []) + [(P(n + "3"), 6 * i, 5.8, "L", .52) for i, n in enumerate(BASS)]
C = []
for i, n in enumerate(BASS):
    C += bar(OST, 6 * i, .78) + (bar(UP, 6 * i, .78) if i >= 2 else bar(OST, 6 * i, .5, 12, .5))
    r = P(n + "2"); C += [(r, 6 * i, 1.8, "L", .6), (r + 12, 6 * i + 2, 1.6, "L", .46), (r + 12, 6 * i + 4, 1.6, "L", .46)]
CH = {"G": ["G", "Bb", "D"], "F": ["F", "Bb", "D"], "Eb": ["Eb", "G", "Bb"], "D": ["D", "G", "Bb"]}
D = []
for i in range(8):
    n = BASS[i % 4]; b = 6 * i; hi = i >= 4
    fig = UP if hi else OST
    D += bar(fig, b, .9) + (bar(UP, b, .6, -12) + bar(OST, b, .72, 12) if hi else bar(OST, b, .74, 12))
    r = P(n + "2"); D += [(r, b, 5.6, "L", .74), (r + 12, b, 1.8, "L", .58)]
    tones = [P(x + "3") for x in CH[n]]; tones = sorted(x if x > r + 12 else x + 12 for x in tones)
    for k in range(1, 6): D.append((([r + 12] + tones + tones[::-1])[k], b + k, .9, "L", .5))
    if hi:     # falling bells on top, 16ths
        pool = sorted([P(f"{x}{o}") for x in CH[n] for o in (5, 6) if 74 <= P(f"{x}{o}") <= 84], reverse=True)
        D += [(pool[k % len(pool)], b + k * .5 + .25, .4, "R", .44) for k in range(12)]
RUN = ["D4", "Eb4", "F#4", "G4", "A4", "Bb4", "C5", "D5", "Eb5", "F#5", "G5", "A5"]
D += [(P(n), 48 + j * .34, .4, "R", .62 + .02 * j) for j, n in enumerate(RUN)] + [(P("D2"), 48, 4, "L", .74), (P("D3"), 48, 4, "L", .6)]
F = 52.5
D += [(P(n), F + j * .06, 30, "L", .92) for j, n in enumerate(["G2", "D3", "G3", "Bb3"])]
D += [(P(n), F + .25 + j * .06, 30, "R", .84 + .02 * j) for j, n in enumerate(["D4", "G4", "Bb4", "D5", "G5", "Bb5"])]
dsec = F * 60 / 560
make(HERE, [(A, 24, 430, None), (B, 24, 450, 6), (C, 24, 490, None), (D, 52.5, 560, 6)], F,
     {"piece": "Carol of the Bells 🔔", "q": "but it gets <span class='hl'>EPIC</span> 😳", "labels": ["1", "2", "3", "4"],
      "chips": ["Just the bells", "Original", "Faster", "EPIC 🔥"], "wait": "wait for 4 🔥", "peekText": "wait for this one 👀", "rows": [], "rowsize": 60, "ret": True, "endqTop": 900,
      "endq": "Which grade are <span class='hl'>you</span>?<div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:14px'>Free Day 1 plan · betweenlessons.org</div>", "end2": ""},
     kicks={2: list(range(0, 24, 3)), 3: list(range(0, 48, 3))}, tail=1.4, peek=(24, 1.07),
     plan={"at": -dsec + 1.0, "top": -30, "scale": .58, "dx": 290, "day": "Week 1 · Day 1 · 20 min", "piece": "Carol of the Bells", "sub": "Leontovych · your grade",
           "chips": ["Bars 1–8", "Right hand"], "mins": [5, 10, 5], "tempo": 40, "bpm": 60, "milestone": "Bars 1–8 hands together at 50%"})
