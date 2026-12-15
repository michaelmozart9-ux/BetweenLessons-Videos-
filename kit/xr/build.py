# "Playing piano for family at Christmas: expectation vs reality" — Für Elise opening (Beethoven, public domain), A minor.
# Remade 15 Dec (Deck the Halls version scored 7: nursery/carol tunes flop). Starts on E5, ends on A minor chord -> loops into E5.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
NS = ["E5","D#5","E5","D#5","E5","B4","D5","C5","A4","C4","E4","A4","B4"]; BT = [1,1,1,1,1,1,1,1,3,1,1,1,3]
LH = {8: ["A2","E3","A3"], 12: ["E2","E3","G#3"]}   # broken LH under A4 and B4
mix = np.zeros(int(25 * SR), np.float32); S = []; t = 0
def play(idx, u, t0, lh=True, v=.85, sub=None):
    on = []; tt = t0
    for j in idx:
        nm = sub.get(j, NS[j]) if sub else NS[j]
        piano(mix, nm, tt, BT[j] * u * 1.1, v); on.append(round(tt, 3))
        if lh and j in LH:
            for k, m in enumerate(LH[j]): piano(mix, m, tt + k * u, (3 - k) * u * 1.2, 0.5)
        tt += BT[j] * u
    return on, tt
U = .16
# 1 expectation
st = t; on, t = play(range(13), U, t); S.append(dict(lab="expectation 😌", st=st, notes=NS, on=[o - st for o in on])); t += .3
# 2 reality: stumbles at bar 2 (wrong note instead of A4), restarts, stumbles again earlier
st = t; on1, t = play(range(8), .19, t, lh=False)
for m in ["G#4","Bb4"]: piano(mix, m, t, .5, .8)
add(mix, buzz(), t, 0.25); w1 = round(t - st, 3); t += .7
on2, t = play(range(7), .22, t, lh=False)
for m in ["C#5","D5"]: piano(mix, m, t, .5, .8)
add(mix, buzz(), t, 0.25); w2 = round(t - st, 3); t += .75
S.append(dict(lab="reality 😬", st=st, notes=NS[:8] + ["G#4"], on=[o - st for o in on1] + [w1], notes2=NS[:7] + ["C#5"], on2=[o - st for o in on2] + [w2], w1=w1, w2=w2))
# 3 the fix: bar 2 alone (B D C A), right hand, 40% tempo
st = t; uf = U / 0.4; on, t = play(range(5, 9), uf, t, lh=False, v=.75)
[add(mix, click(k == 0), st + k * uf * 2, 0.18) for k in range(4)]
S.append(dict(lab="the fix 🛠️", st=st, notes=NS[5:9], on=[o - st for o in on])); t += .25
# 4 christmas day: full speed with left hand
st = t; on, t = play(range(13), U, t, v=.92); END = t
S.append(dict(lab="christmas day 🎄", st=st, notes=NS, on=[o - st for o in on]))
for j, m in enumerate(["A1","A2","E3","A3","C4","E4","A4"]): piano(mix, m, END + j * .015, 1.6, 0.75)
add(mix, applause(2.2), END + .15, 0.05)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=0.18, dec=0.35)
finish(mix, DUR, HERE, dict(segs=S, end=round(END, 3)))
print("ok", DUR, [round(s["st"], 2) for s in S])
