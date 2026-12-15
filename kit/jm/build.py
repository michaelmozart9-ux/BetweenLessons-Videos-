# "Joy to the World in 7 modes, bright -> dark": C Lydian ... C Locrian, one note lowered each time (trad. tune, 1839, PD)
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
BASE = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
LET = ["C5", "B4", "A4", "G4", "F4", "E4", "D4", "C4"]
BEATS = [1, .75, .25, 1.5, .5, 1, 1, 1.35]
MODES = [("lydian", "dreamy", "F#", {"F": 1}), ("major", "the one you know", "F natural", {}),
 ("mixolydian", "folk + rock", "Bb", {"B": -1}), ("dorian", "cool", "Eb", {"B": -1, "E": -1}),
 ("natural minor", "sad", "Ab", {"B": -1, "E": -1, "A": -1}),
 ("phrygian", "dark", "Db", {"B": -1, "E": -1, "A": -1, "D": -1}),
 ("locrian", "broken 😵", "Gb", {"B": -1, "E": -1, "A": -1, "D": -1, "G": -1})]
Q = 0.305; RL = sum(BEATS) * Q; N = len(MODES); TAIL = 1.4
DUR = N * RL + TAIL
mix = np.zeros(int((DUR + 1) * SR), np.float32); ons = []; t = 0; b = 0
for b_ in BEATS: ons.append(round(b * Q, 4)); b += b_
for i, (nm, _, _, acc) in enumerate(MODES):
    t0 = i * RL; mid = lambda w: 12 * (int(w[1]) + 1) + BASE[w[0]] + acc.get(w[0], 0)
    last = i == N - 1
    for j, w in enumerate(LET):
        piano(mix, mid(w), t0 + ons[j], (DUR - t0 - ons[j]) if last and j == 7 else BEATS[j] * Q * 1.05, 0.85)
    for w, o, d in [("C3", 0, 3.5), ("G3", 0, 3.5), ("F3", 3.5, 1.5), ("A3", 3.5, 1.5), ("G3", 5, 1), ("B3", 5, 1)]: piano(mix, mid(w), t0 + o * Q, d * Q, 0.5)
    for w in ["C3", "E3", "G3"]: piano(mix, mid(w), t0 + ons[7], (DUR - t0 - ons[7]) if last else 1.35 * Q, 0.55)
mix = reverb(mix, wet=0.17, dec=0.35)
finish(mix, DUR, HERE, dict(rl=RL, on=ons, notes=LET, modes=[dict(n=a, mood=m, ch=c, acc=d) for a, m, c, d in MODES]))
print("ok", round(DUR, 2))
