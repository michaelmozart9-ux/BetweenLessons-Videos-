# "Playing piano for family at Christmas: expectation vs reality" — Deck the Halls (traditional, public domain), C major.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
NS = ["G4","F4","E4","D4","C4","D4","E4","C4"]; BT = [1.5,.5,1,1,1,1,1,1]
LH = [(0, ["C3","G3"], 4), (4, ["G2","F3"], 2), (6, ["C3","G3"], 2)]
mix = np.zeros(int(25 * SR), np.float32); S = []; t = 0
def play(idx, b, t0, chords=True, v=.85):
    on = []; tt = t0; bt = 0
    for j in idx:
        piano(mix, NS[j], tt, BT[j] * b * 1.05, v); on.append(round(tt, 3))
        if chords:
            for (at, ch, ln) in LH:
                if abs(bt + (sum(BT[:idx[0]]) if idx else 0) - at) < 1e-6: [piano(mix, m, tt, ln * b, 0.45) for m in ch]
        bt += BT[j]; tt += BT[j] * b
    return on, tt
# 1 expectation
st = t; on, t = play(range(8), .3, t); S.append(dict(lab="expectation 😌", st=st, notes=NS, on=[o - st for o in on], bad=[])); t += .3
# 2 reality
st = t; on1, t = play(range(5), .36, t, chords=False)
for m in ["D#4","E4","F4"]: piano(mix, m, t, .5, .8)
add(mix, buzz(), t, 0.25); wrong1 = round(t - st, 3); t += .7
on2, t = play(range(4), .44, t, chords=False)
for m in ["C#4","D4"]: piano(mix, m, t, .5, .8)
add(mix, buzz(), t, 0.25); wrong2 = round(t - st, 3); t += .75
S.append(dict(lab="reality 😬", st=st, notes=NS[:5] + ["D#4"], on=[o - st for o in on1] + [wrong1], on2=[o - st for o in on2] + [wrong2], w1=wrong1, w2=wrong2))
# 3 the fix: bar 2 alone, right hand, 40%
st = t; on, t = play(range(4, 8), .75, t, chords=False, v=.75)
[add(mix, click(k == 0), st + k * .75, 0.18) for k in range(4)]
S.append(dict(lab="the fix 🛠️", st=st, notes=NS[4:], on=[o - st for o in on])); t += .2
# 4 christmas day
st = t; on, t = play(range(8), .3, t, v=.92); END = on[-1]
S.append(dict(lab="christmas day 🎄", st=st, notes=NS, on=[o - st for o in on]))
for j, m in enumerate(["C2","C3","G3","C4","E4","G4","C5"]): piano(mix, m, END + j * .015, 1.6, 0.75)
add(mix, applause(2.2), END + .15, 0.05)
DUR = round(END + .3 + 1.45, 3)
mix = reverb(mix, wet=0.18, dec=0.35)
finish(mix, DUR, HERE, dict(segs=S, end=round(END + .3, 3)))
print("ok", DUR, [s["st"] for s in S])
