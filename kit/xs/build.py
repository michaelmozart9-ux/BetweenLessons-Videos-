# SALE video: Christmas bundle 20% off (EUR 17 -> 13.60, ends 20 Dec). Carol of the Bells (public domain) builds while the 3 real bundle items appear (site images).
# Retention: ~17 s, melody from frame 0, full speed + final chord last, plan phone during 100%, tail 1.4 s. G minor 3/4, unit = 8th.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from lv import *
OST = [("Bb4", 0, 2), ("A4", 2, 1), ("Bb4", 3, 1), ("G4", 4, 2)]
UP = [("D5", 0, 2), ("C5", 2, 1), ("D5", 3, 1), ("Bb4", 4, 2)]
def bar(fig, b0, v=0.72, sh=0, stac=0.85, h="R"): return [(P(n) + sh, b0 + b, d * stac, h, v) for n, b, d in fig]
BASS = ["G2", "F2", "Eb2", "D2"]
A = bar(OST, 0, 0.66) + bar(OST, 6, 0.66)                                              # 40%: right hand, 2 bars
B = bar(OST, 0, 0.72) + bar(OST, 6, 0.72) + [(P(n) + 12, 6 * i, 5.6, "L", 0.46) for i, n in enumerate(BASS[:2])]   # 60%
C = sum([bar(OST, 6 * i, 0.76) for i in range(4)], []) + [(P(n) + 12, 6 * i, 5.6, "L", 0.5) for i, n in enumerate(BASS)]
for i, n in enumerate(BASS): C += [(P(n) + 19, 6 * i + 2, 1.6, "L", 0.4), (P(n) + 24, 6 * i + 4, 1.6, "L", 0.4)]   # 80%
D = []
for i in range(4):
    D += bar(UP if i % 2 else OST, 6 * i, 0.86) + bar(UP if i % 2 else OST, 6 * i, 0.64, sh=-12)
    D += bar(OST, 6 * i, 0.5, sh=12, stac=0.5) if i >= 2 else []
    n = BASS[i]; D += [(P(n), 6 * i, 1.8, "L", 0.62), (P(n) + 12, 6 * i, 1.8, "L", 0.52)] + [(P(n) + 12 + o2, 6 * i + o, 1.4, "L", 0.42) for o in (2, 4) for o2 in (7, 12)]
RUN = ["G4", "A4", "Bb4", "C5", "D5", "Eb5", "F#5"]
D += [(P(n), 24 + j * 0.5, 0.5, "R", 0.6 + 0.03 * j) for j, n in enumerate(RUN)] + [(P("D2"), 24, 4, "L", 0.62), (P("D3"), 24, 4, "L", 0.5)]
F = 28
D += [(P(n), F + j * 0.06, 30, "L", 0.9) for j, n in enumerate(["G2", "D3", "G3", "Bb3"])]
D += [(P(n), F + 0.25 + j * 0.06, 30, "R", 0.82 + 0.02 * j) for j, n in enumerate(["D4", "G4", "Bb4", "D5", "G5"])]
FULL = 420
make(HERE, [(A, 12, FULL * 0.62, None), (B, 12, FULL * 0.75, None), (C, 24, FULL * 0.88, None), (D, 28, FULL, None)], F,
     {"piece": "Piano Christmas bundle 🎁", "q": "<span class='hl'>20% off</span> till 20 Dec", "labels": ["1", "2", "3", "🎁"],
      "chips": ["Your 6-week plan", "6-week wall chart", "Symbols cheat sheet", "All 3, paid once"], "wait": "wait for the price 👀", "rows": [], "rowsize": 60, "ret": True, "endqTop": 700,
      "endq": "<span style='font-size:62px;color:#9d927f;text-decoration:line-through'>€17</span> <span class='hl' style='font-size:130px'>€13.60</span><div style='font-size:46px;font-weight:800;color:#F2C66B;margin-top:10px'>Ends 20 Dec · Day 1 free · betweenlessons.org</div>", "end2": ""},
     kicks={3: [0, 6, 12, 18]}, tail=1.6, lastrev=0.0)
