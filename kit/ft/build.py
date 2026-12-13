# "Für Elise at 8 speeds: 40% -> 250%" opening motif per level
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
PCT = [40, 60, 80, 100, 125, 150, 200, 250]
MOT = [(76, 1), (75, 1), (76, 1), (75, 1), (76, 1), (71, 1), (74, 1), (72, 1), (69, 2)]
U100 = 1 / 7.0; LEN = 11  # units per level (motif 10 + 1 gap)
ST = []; t = 0
for p in PCT: ST.append(t); t += LEN * U100 * 100 / p
END = t; DUR = END + 1.4
mix = np.zeros(int((DUR + 1) * SR), np.float32); on = []
for i, p in enumerate(PCT):
    u = U100 * 100 / p; tt = ST[i]; ons = []
    for j, (m, d) in enumerate(MOT):
        last = i == len(PCT) - 1 and j == len(MOT) - 1
        piano(mix, m, tt, (DUR - tt) if last else d * u * 1.1, 0.8); ons.append(round(tt, 3)); tt += d * u
    a = ons[-1]; lastl = i == len(PCT) - 1
    for k, m in enumerate([45, 52, 57]): piano(mix, m, a + k * u * 0.9, (DUR - a) if lastl else 3 * u, 0.5)
    on.append(ons)
mix = reverb(mix, wet=0.18, dec=0.4)
finish(mix, DUR, HERE, dict(st=ST, end=END, pct=PCT, on=on))
print("ok", round(DUR, 2))
