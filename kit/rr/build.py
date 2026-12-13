# "Clap along: 6 rhythm lines, each harder" at 100 BPM, one bar per line
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
BPM = 100; B = 60 / BPM
# each note: [duration in beats, kind] ; kind q/8/16/q./8f (flagged 8th)
LINES = [
 [[1, "q"]] * 4,
 [[1, "q"], [.5, "8"], [.5, "8"], [1, "q"], [.5, "8"], [.5, "8"]],
 [[.5, "8"]] * 8,
 [[1.5, "q."], [.5, "8f"], [1.5, "q."], [.5, "8f"]],
 [[.25, "16"]] * 4 + [[1, "q"], [.5, "8"], [.5, "8"]] + [[.25, "16"]] * 4,
 [[.5, "8f"], [1, "q"], [.5, "8f"], [.5, "8f"], [1, "q"], [.5, "8f"]],
]
DUR = len(LINES) * 4 * B + 1.4
mix = np.zeros(int((DUR + 1) * SR), np.float32); ons = []
for i, L in enumerate(LINES):
    t = i * 4 * B; row = []
    for k in range(4): add(mix, click(k == 0), t + k * B, 0.18)
    for d, kd in L:
        last = i == len(LINES) - 1 and kd == L[-1][1] and abs(t + d * B - (i + 1) * 4 * B) < 1e-6
        piano(mix, 72, t, (DUR - t) if last else min(d * B, 0.5), 0.85); row.append(round(t, 3)); t += d * B
    ons.append(row)
for m in [48, 64, 67, 72]: piano(mix, m, len(LINES) * 4 * B, 1.4, 0.6)
mix = reverb(mix, wet=0.12, dec=0.25)
finish(mix, DUR, HERE, dict(beat=B, lines=LINES, on=ons))
print("ok", round(DUR, 2))
