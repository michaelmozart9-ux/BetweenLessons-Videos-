# "Carol of the Bells at 7 speeds: 40% -> 250%" (Leontovych, 1916, public domain). Bell motif Bb A Bb G, G minor 3/4, loops Bb -> Bb.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
PCT = [40, 60, 80, 100, 130, 170, 250]; BARS = [1, 1, 2, 2, 2, 2, 4]
MOT = [(70, 2), (69, 1), (70, 1), (67, 2)]; BASS = [55, 53, 51, 50]
U100 = 1 / 6.0  # eighth = 1/6 s -> quarter = 180 bpm
ST = []; ON = []; t = 0
for p, b in zip(PCT, BARS): ST.append(t); t += 6 * b * U100 * 100 / p
END = t; DUR = END + 1.45
mix = np.zeros(int((DUR + 1) * SR), np.float32)
for i, (p, b) in enumerate(zip(PCT, BARS)):
    u = U100 * 100 / p; tt = ST[i]; ons = []
    for k in range(b):
        if p >= 80:
            bs = BASS[k % 4]; piano(mix, bs, tt, 6 * u, 0.5)
            if p >= 170: piano(mix, bs - 12, tt, 6 * u, 0.5)
        for m, d in MOT:
            piano(mix, m, tt, d * u * 1.15, 0.82)
            if p >= 130: piano(mix, m + 12, tt, d * u * 1.15, 0.6)
            ons.append(round(tt, 3)); tt += d * u
    ON.append(ons); add(mix, whoosh(0.3), max(0, ST[i] - 0.15), 0.01 if i else 0)
for j, m in enumerate([43, 50, 55, 62, 67, 70, 79, 82]): piano(mix, m, END + j * 0.02, 1.4, 0.75)
add(mix, boom(1.2), END, 0.08)
mix = reverb(mix, wet=0.2, dec=0.4)
finish(mix, DUR, HERE, dict(st=ST, end=END, pct=PCT, on=ON))
print("ok", round(DUR, 2), [round(x, 2) for x in ST])
