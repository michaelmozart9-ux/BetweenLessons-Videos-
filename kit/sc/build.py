# "Name the scale: easy -> impossible" (slow -> fast). Scale shown on treble staff and played up from frame 0, answer revealed after.
# Real, correctly spelled scales only. Starts on C4 (C major), ends on C (blues scale) -> loops.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
LV = ["easy", "medium", "hard", "impossible"]
Q = [("C major", "C4 D4 E4 F4 G4 A4 B4 C5"), ("A minor", "A4 B4 C5 D5 E5 F5 G5 A5"), ("G major", "G4 A4 B4 C5 D5 E5 F#5 G5"),
     ("F major", "F4 G4 A4 Bb4 C5 D5 E5 F5"), ("D major", "D4 E4 F#4 G4 A4 B4 C#5 D5"), ("A harmonic minor", "A4 B4 C5 D5 E5 F5 G#5 A5"),
     ("A melodic minor", "A4 B4 C5 D5 E5 F#5 G#5 A5"), ("E♭ major", "Eb4 F4 G4 Ab4 Bb4 C5 D5 Eb5"), ("C whole-tone", "C4 D4 E4 F#4 G#4 A#4 C5"),
     ("D Dorian", "D4 E4 F4 G4 A4 B4 C5 D5"), ("F Lydian", "F4 G4 A4 B4 C5 D5 E5 F5"), ("C blues", "C4 Eb4 F4 F#4 G4 Bb4 C5")]
LVD = [1.75, 1.45, 1.2, 1.0]
N = len(Q); ST = [sum(LVD[j // 3] for j in range(k)) for k in range(N + 1)]; DUR = round(ST[N] + 1.5, 2)
SEMI = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def midi(n): return 12 * (int(n[-1]) + 1) + SEMI[n[0]] + n[1:-1].count("#") - n[1:-1].count("b")
mix = np.zeros(int((DUR + 1) * SR), np.float32); qs = []
for k, (ans, sc) in enumerate(Q):
    ns = sc.split(); t0 = ST[k] + 0.03; d = LVD[k // 3]; play = 0.6 * d; step = play / len(ns); last = k == N - 1
    add(mix, click(k % 3 == 0), ST[k], 0.1)
    ons = []
    for j, n in enumerate(ns):
        t = t0 + j * step; ons.append(round(t, 3))
        hold = (DUR - t) if (last and j == len(ns) - 1) else (d - j * step if j == len(ns) - 1 else step * 1.3)
        piano(mix, midi(n), t, hold, 0.5 + (0.1 if j in (0, len(ns) - 1) else 0))
    if last:  # payoff: low C under the final C
        piano(mix, 36, ons[-1], DUR - ons[-1], 0.5); piano(mix, 48, ons[-1], DUR - ons[-1], 0.45)
    qs.append(dict(ans=ans, n=ns, on=ons, rev=round(ST[k] + 0.72 * d, 3)))
mix = reverb(mix, wet=0.15, dec=0.3)
finish(mix, DUR, HERE, dict(st=ST, lvd=LVD, levels=LV, q=qs))
print("ok", DUR)
