# Clap along: Carol of the Bells (Leontovych 1914, public domain). 6 rhythm lines, each harder, the rhythm plays the bell motif (Bb A Bb G, G minor)
# over a soft G minor bass. Opens with a 1.2 s glimpse of line 6. 100 BPM, one bar per line. Ends on G minor (loops into the G-minor motif).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
BPM = 100; B = 60 / BPM
LINES = [
 [[1, "q"]] * 4,
 [[1, "q"], [.5, "8"], [.5, "8"], [1, "q"], [.5, "8"], [.5, "8"]],
 [[.5, "8"]] * 8,
 [[1.5, "q."], [.5, "8f"], [1.5, "q."], [.5, "8f"]],
 [[.25, "16"]] * 4 + [[1, "q"], [.5, "8"], [.5, "8"]] + [[.25, "16"]] * 4,
 [[.5, "8f"], [1, "q"], [.5, "8f"], [.5, "8f"], [1, "q"], [.5, "8f"]],
]
MOT = [P("Bb4"), P("A4"), P("Bb4"), P("G4")]
PEEK = 1.2; T0 = PEEK + 0.15
DUR = T0 + len(LINES) * 4 * B + 1.4
mix = np.zeros(int((DUR + 1) * SR), np.float32); ons = []; notes = []; accents = []; downs = []
def line(i, t0, cut=None):
    t = t0; row = []
    for j, (d, kd) in enumerate(LINES[i]):
        if cut is not None and t >= t0 + cut: break
        m = MOT[j % 4] + (12 if i >= 4 else 0); dd = min(d * B, 0.45)
        piano(mix, m, t, dd, 0.62 + i * 0.05); row.append(round(t, 3)); notes.append(dict(m=m, t=round(t, 3), d=round(dd, 3)))
        if i >= 3: piano(mix, m - 12, t, dd, 0.4 + i * 0.04); notes.append(dict(m=m - 12, t=round(t, 3), d=round(dd, 3)))
        t += d * B
    return row
for k in range(2): add(mix, click(k == 0), k * B * 0.5, 0.1)
line(5, 0.0, cut=PEEK); add(mix, whoosh(0.45), PEEK - 0.15, 0.35)
for i in range(len(LINES)):
    t = T0 + i * 4 * B
    for k in range(4): add(mix, click(k == 0), t + k * B, 0.14)
    for m in [P("G2"), P("D3")]: piano(mix, m, t, 4 * B * 0.95, 0.38 + i * 0.03); notes.append(dict(m=m, t=round(t, 3), d=round(4 * B * 0.95, 3)))
    ons.append(line(i, t)); accents += [ons[-1][0], round(t + 2 * B, 3)]; downs += [round(t, 3), round(t + 2 * B, 3)]
end = T0 + len(LINES) * 4 * B
for j, m in enumerate([P(x) for x in ["G1", "G2", "D3", "G3", "Bb3", "D4", "G4", "Bb4", "D5", "G5"]]): piano(mix, m, end + j * 0.012, 1.4, 0.8); notes.append(dict(m=m, t=round(end, 3), d=1.3))
add(mix, boom(1.3), end, 0.1); downs.append(round(end, 3)); accents.append(round(end, 3))
mix = reverb(mix, wet=0.14, dec=0.3)
finish(mix, round(DUR, 3), HERE, dict(beat=B, lines=LINES, on=ons, t0=T0, peek=PEEK, notes=notes, accents=accents, downs=downs, end=round(end, 3)))
print("ok", round(DUR, 2))
