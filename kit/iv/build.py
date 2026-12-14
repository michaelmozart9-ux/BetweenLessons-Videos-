# "Name the interval: easy -> impossible" (slow -> fast), treble staff, melodic then harmonic
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
LV = ["easy", "medium", "hard", "harder", "impossible"]
Q = [  # (low, high) note names, answer
 ("C4", "G4", "perfect 5th"), ("C4", "C5", "octave"), ("C4", "E4", "major 3rd"),
 ("D4", "F4", "minor 3rd"), ("E4", "A4", "perfect 4th"), ("F4", "D5", "major 6th"),
 ("G4", "F5", "minor 7th"), ("A4", "B4", "major 2nd"), ("C4", "B4", "major 7th"),
 ("E4", "F4", "minor 2nd"), ("D4", "Bb4", "minor 6th"), ("F4", "B4", "tritone"),
 ("C4", "D#4", "augmented 2nd"), ("G#4", "F5", "diminished 7th"), ("C4", "G#4", "augmented 5th")]
LVD = [1.4, 1.15, 0.95, 0.8, 0.65]
ST = [sum(LVD[j // 3] for j in range(k)) for k in range(16)]; DUR = ST[15] + 1.6
mix = np.zeros(int((DUR + 1) * SR), np.float32)
for k, (lo, hi, ans) in enumerate(Q):
    t0 = ST[k]; d = LVD[k // 3]; rv = 0.7 * d; add(mix, click(k % 3 == 0), t0, 0.12)
    piano(mix, lo, t0, rv * 0.45, 0.7); piano(mix, hi, t0 + rv * 0.45, rv * 0.55, 0.7)
    end = (DUR - t0 - rv) if k == len(Q) - 1 else d - rv
    piano(mix, lo, t0 + rv, end, 0.65); piano(mix, hi, t0 + rv, end, 0.65)
mix = reverb(mix, wet=0.15, dec=0.3)
finish(mix, DUR, HERE, dict(st=ST, lvd=LVD, levels=LV, q=[dict(n=[lo, hi], ans=ans) for lo, hi, ans in Q]))
print("ok", round(DUR, 2))
