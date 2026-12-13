# "Name the note: easy -> impossible": 5 levels x 3 notes, 1 s each (tick on show, piano on reveal at +0.7 s)
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
LV = ["easy", "medium", "hard", "harder", "impossible"]
Q = [  # clef, written (letter, octave, accidental), answer, sounding midi
 ("g", "C4", "", "C", 60), ("g", "G4", "", "G", 67), ("g", "E4", "", "E", 64),
 ("g", "F5", "", "F", 77), ("g", "A4", "", "A", 69), ("g", "D5", "", "D", 74),
 ("f", "G2", "", "G", 43), ("f", "C3", "", "C", 48), ("f", "A3", "", "A", 57),
 ("g", "A5", "", "A", 81), ("g", "C6", "", "C", 84), ("f", "E2", "", "E", 40),
 ("c", "C4", "", "C", 60), ("g", "E5", "#", "E♯ (= F)", 77), ("f", "C3", "b", "C♭ (= B)", 47)]
STEP, REV, DUR = 1.0, 0.7, 16.6
mix = np.zeros(int((DUR + 1) * SR), np.float32)
for k, (c, w, a, ans, m) in enumerate(Q):
    t0 = k * STEP; add(mix, tap(), t0, 0.5); add(mix, click(k % 3 == 0), t0, 0.12)
    for j in range(1, 3): add(mix, tap(), t0 + j * 0.233, 0.25)
    piano(mix, m, t0 + REV, (DUR - t0 - REV) if k == len(Q) - 1 else 0.9, 0.9)
mix = reverb(mix, wet=0.15, dec=0.3)
finish(mix, DUR, HERE, dict(step=STEP, rev=REV, levels=LV, q=[dict(clef=c, w=w, acc=a, ans=ans) for c, w, a, ans, m in Q]))
print("ok")
