# How fast can your finger tap? 6 levels: 2,4,6,8,10 taps/sec, then a Flight of the Bumblebee-style chromatic run (Rimsky-Korsakov, public domain)
# at a stated, true rate. 0.8 s glimpse of level 6 first. Ends on A minor (loops into the A-minor run).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
RATES = [2, 4, 6, 8, 10]; LVD = 1.9; BEE_RATE = 13.33; BEE_D = 2.7
# bumblebee-style chromatic line in A minor (descend chromatically, small leaps back up, like the famous opening)
BEE = ["A5","G#5","G5","F#5","F5","A#5","A5","G#5","G5","F#5","F5","E5","D#5","E5","F5","E5",
       "D#5","D5","C#5","C5","F5","E5","D#5","D5","C#5","C5","B4","A#4","B4","C5","B4","A#4",
       "A4","G#4","G4","F#4","F4","E4","A4"]
PEEK = 0.8; T0 = PEEK + 0.15
SC = ["A4","C5","E5","C5"]  # tap pattern
mix = np.zeros(int(25 * SR), np.float32); notes = []; levels = []; accents = []; downs = []; taps = []
def run(t0, n, rate, v=0.8, cut=None):
    out = []
    for k in range(n):
        t = t0 + k / rate
        if cut is not None and t >= t0 + cut: break
        m = P(BEE[k % len(BEE)]); d = min(0.9 / rate, 0.12); piano(mix, m, t, d, v); notes.append(dict(m=m, t=round(t, 3), d=round(d, 3))); out.append(round(t, 3))
    return out
run(0.0, 40, BEE_RATE, 0.78, cut=PEEK); add(mix, whoosh(0.45), PEEK - 0.15, 0.35)
t = T0
for i, r in enumerate(RATES):
    n = int(round(r * LVD)); lt = []
    piano(mix, P("A2"), t, LVD * 0.95, 0.35 + 0.04 * i); notes.append(dict(m=P("A2"), t=round(t, 3), d=round(LVD * .95, 3)))
    for k in range(n):
        tt = t + k / r; m = P(SC[k % 4]) + (12 if i >= 3 else 0); d = min(0.8 / r, 0.3)
        piano(mix, m, tt, d, 0.62 + 0.05 * i); add(mix, click(k % 4 == 0), tt, 0.06 + 0.02 * i)
        notes.append(dict(m=m, t=round(tt, 3), d=round(d, 3))); lt.append(round(tt, 3))
        if k % 4 == 0: accents.append(round(tt, 3))
    levels.append(dict(start=round(t, 3), rate=r, taps=lt)); downs.append(round(t, 3)); t += LVD
# level 6
nb = int(BEE_RATE * BEE_D); piano(mix, P("A2"), t, BEE_D, 0.5); piano(mix, P("A1"), t, BEE_D, 0.4)
bt = run(t, nb, BEE_RATE, 0.85); levels.append(dict(start=round(t, 3), rate=BEE_RATE, taps=bt))
downs += bt[::4]; accents += bt[::4]
end = round(t + nb / BEE_RATE, 3)
for j, m in enumerate([P(x) for x in ["A1","A2","E3","A3","C4","E4","A4","C5","E5","A5"]]): piano(mix, m, end + j * 0.012, 1.4, 0.85); notes.append(dict(m=m, t=end, d=1.3))
add(mix, boom(1.3), end, 0.1); downs.append(end); accents.append(end)
DUR = end + 1.4
mix = reverb(mix, wet=0.13, dec=0.3)
finish(mix, round(DUR, 3), HERE, dict(levels=levels, t0=T0, peek=PEEK, notes=notes, accents=accents, downs=downs, end=end, bee_rate=BEE_RATE))
print("ok", round(DUR, 2), "bee notes", nb)
