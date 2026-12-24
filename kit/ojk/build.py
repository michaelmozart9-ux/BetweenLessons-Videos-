# Ode to Joy (Beethoven, Symphony No. 9, 1824; public domain) with 5 keys -> 3 keys -> 1 key. Real fact: the theme uses only D E F# G A.
# Missing keys are replaced by the nearest allowed key. Sneak peek = the 1-key level.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import P
from gx import build
MEL = [("F#4", 0, 1), ("F#4", 1, 1), ("G4", 2, 1), ("A4", 3, 1), ("A4", 4, 1), ("G4", 5, 1), ("F#4", 6, 1), ("E4", 7, 1),
       ("D4", 8, 1), ("D4", 9, 1), ("E4", 10, 1), ("F#4", 11, 1), ("E4", 12, 1.5), ("D4", 13.5, .5), ("D4", 14, 2)]
def keys(allowed):
    al = [P(a) for a in allowed]
    return [(min(al, key=lambda a: (abs(a - P(n)), a)), b, d * 0.95, 0.66, "R") for n, b, d in MEL]
LV = [("5 keys", ["D4", "E4", "F#4", "G4", "A4"]), ("3 keys", ["D4", "F#4", "A4"]), ("1 key", ["D4"])]
secs = [dict(ev=keys(a), bpm=160, length=16, label=l, letter=str(i + 1), keys=[P(x) for x in a]) for i, (l, a) in enumerate(LV)]
s2, dur = build(HERE, secs, "D", dict(piece="Ode to Joy 🎹", keys=[[P(x) for x in a] for _, a in LV]), peek_idx=2, think=0.0, gap=0.35)
