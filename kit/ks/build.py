# "Name the key signature: easy -> impossible" (slow -> fast), treble staff, root position
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
LV = ["easy", "medium", "hard", "harder", "impossible"]
KEYS = [("C major", 0, 60), ("G major", 1, 67), ("F major", -1, 65), ("D major", 2, 62), ("B♭ major", -2, 70), ("A major", 3, 69),
 ("E♭ major", -3, 63), ("E major", 4, 64), ("A♭ major", -4, 68), ("B major", 5, 71), ("D♭ major", -5, 61), ("F♯ major", 6, 66),
 ("G♭ major", -6, 66), ("C♯ major", 7, 61), ("C♭ major", -7, 59)]
Q = [(n, k, [r, r + 4, r + 7]) for n, k, r in KEYS]
LVD = [1.4, 1.15, 0.95, 0.8, 0.65]
ST = [sum(LVD[j // 3] for j in range(k)) for k in range(16)]; DUR = ST[15] + 1.6
mix = np.zeros(int((DUR + 1) * SR), np.float32)
for k, (ans, nacc, ms) in enumerate(Q):
    t0 = ST[k]; d = LVD[k // 3]; rv = 0.7 * d; add(mix, tap(), t0, 0.5); add(mix, click(k % 3 == 0), t0, 0.12)
    for j in range(1, 3): add(mix, tap(), t0 + j * rv / 3, 0.25)
    for m in ms: piano(mix, m, t0 + rv, (DUR - t0 - rv) if k == len(Q) - 1 else d, 0.55)
mix = reverb(mix, wet=0.15, dec=0.3)
finish(mix, DUR, HERE, dict(st=ST, lvd=LVD, levels=LV, q=[dict(ans=ans, k=nacc) for ans, nacc, ms in Q]))
print("ok")
