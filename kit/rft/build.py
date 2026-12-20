# Concept test: "Can your fingers do this?" finger independence. Right hand holds C-D-E-F-G down, ONE finger taps.
# thumb -> index -> pinky -> middle -> ring (hardest) -> ring+pinky trill. Fact: the ring finger's extensor tendon is tied to its
# neighbours by bands (juncturae tendinum), which is why it lifts least on its own. Sneak peek of level 6 first. Ends on C (loops to C pos).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
POS = ["C4","D4","E4","F4","G4"]           # finger 1..5
L = [("thumb", [1], 4, .40), ("index", [2], 6, .30), ("pinky", [5], 6, .27), ("middle", [3], 8, .22), ("ring finger", [4], 8, .20), ("ring + pinky trill", [4, 5], 16, .10)]
mix = np.zeros(int(30 * SR), np.float32); S = []
def taps(fs, n, dt, t0, v=.7):
    out = []
    for k in range(n):
        f = fs[k % len(fs)]; tt = t0 + k * dt; piano(mix, POS[f - 1], tt, dt * 1.1, v + .1 * (k % 2 == 0)); out.append([round(tt, 3), f])
    return out
# sneak peek: the trill (no answer, no fact)
pk = taps([4, 5], 9, .1, 0, .75); piano(mix, "C3", 0, .95, .6); add(mix, whoosh(.4), .72, .05)
t = 1.0; PEEK = t
for i, (lab, fs, n, dt) in enumerate(L):
    st = t; lead = .3
    piano(mix, "C2" if i % 2 == 0 else "G2", st, lead + n * dt, .5); add(mix, kick(), st + lead, .03)
    for k in range(0, n, 2 if dt < .25 else 1): add(mix, click(k == 0), st + lead + k * dt, .012)
    tp = taps(fs, n, dt, st + lead, .66 + .03 * i)
    if i == 5:
        add(mix, riser(.9), st + lead, .02); END = st + lead + n * dt
        for k, x in enumerate(["C2","C3","G3","C4","E4","G4","C5"]): piano(mix, x, END + k * .03, 1.5, .85)
        add(mix, boom(), END, .05); t = END
    else:
        t = st + lead + n * dt + .15
    S.append(dict(lab=lab, fs=fs, st=round(st, 3), taps=tp))
DUR = round(END + 1.4, 3)
mix = reverb(mix, wet=.2, dec=.45)
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, peekTaps=pk, end=round(END, 3)))
print("ok", DUR, END, [s["st"] for s in S])
