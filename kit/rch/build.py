# Concept test: "Can your hand reach this?" left-hand span, fifth -> twelfth. Payoff: Rachmaninoff's left hand could stretch C-Eb-G-C-G
# (pianist Cyril Smith, quoted in Max Harrison, Rachmaninoff: Life, Works, Recordings; rachmaninoff.org/post/30-...).
# cm = key centre to key centre, 7 white keys (one octave) = 16.5 cm. Sneak peek of level 6 first.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
B = .5
L = [("a fifth", ["C3","E3","G3"], [5,3,1], 4), ("a seventh", ["C3","E3","G3","B3"], [5,3,2,1], 6), ("an octave", ["C3","E3","G3","C4"], [5,3,2,1], 7),
     ("a ninth", ["C3","G3","Bb3","D4"], [5,3,2,1], 8), ("a tenth", ["C3","G3","E4"], [5,2,1], 9), ("a twelfth", ["C3","Eb3","G3","C4","G4"], [5,4,3,2,1], 11)]
mix = np.zeros(int(30 * SR), np.float32); S = []
def chord(ns, t, d, v, roll=0): [piano(mix, n, t + k * roll, d, v) for k, n in enumerate(ns)]
# sneak peek
pk = L[5]; chord(pk[1] + ["C2"], 0, .9, .95); add(mix, boom(.9), 0, .035); add(mix, whoosh(.4), .72, .06)
t = 1.0; PEEK = t
for i, (lab, ns, f, w) in enumerate(L):
    last = i == 5; st = t
    if not last:
        bass = ["C2","C2","C2","C2","C2"][i]
        for k in range(4): piano(mix, ns[[0, 1, 2, -1][k] if len(ns) > 3 else [0, 1, 2, 1][k]], st + k * B / 2, B * .6, .62 + .05 * i)   # climb: hear each finger
        hit = st + 2 * B; chord(ns, hit, B * 1.9, .85); piano(mix, bass, hit, B * 1.9, .6); add(mix, kick(), hit, .03)
        for k in range(4): add(mix, click(k == 0), st + k * B, .02)
        t = st + 4 * B
    else:
        for k in range(5): piano(mix, ns[k], st + k * B / 2, 1.2, .72 + .04 * k)
        add(mix, riser(1.0), st + .3, .025)
        hit = st + 3 * B; chord(ns, hit, 1.3, .95); piano(mix, "C2", hit, 1.3, .9); add(mix, boom(), hit, .05)
        rv = hit + 2 * B; [piano(mix, n, rv, .9, .8) for n in ["Ab1","Ab2","C3","Eb3","Ab3","C4"]]   # cadence Ab - C minor
        END = rv + 2 * B
    S.append(dict(lab=lab, n=[P(x) for x in ns], f=f, cm=round(w * 16.5 / 7, 1), st=round(st, 3), hit=round(hit - st, 3)))
chord(["C1","C2"] + pk[1] + ["C5","Eb5"], END, 1.5, .95, .012); add(mix, boom(), END, .05)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=.2, dec=.45)
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, rev=round(rv, 3), end=round(END, 3)))
print("ok", DUR, rv, END)
