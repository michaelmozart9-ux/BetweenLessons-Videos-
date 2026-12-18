# Product-led: "Only 20 minutes a day? Clair de Lune, day 1" (Debussy, public domain). Real features: session = warm-up / main work / run-through,
# 20-min sessions, tempo target % + BPM (example W1 D1: opening theme, left hand, 40% / 36 BPM), too easy/too hard = +/-5% next session, weekly milestone.
# Sneak peek of the goal (the opening at full tempo), payoff = the goal again (loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
mix = np.zeros(int(30 * SR), np.float32)
DY = [("Ab5","F5",2),("Gb5","Eb5",1),("Ab5","F5",1),("Gb5","Eb5",2),("F5","Db5",1),("Gb5","Eb5",1),("F5","Db5",2),("Eb5","C5",1)]
def theme(t0, e, n, v=.8, bass=True):
    t = t0
    for k, (u, l, d) in enumerate(DY[:n]):
        piano(mix, u, t, d * e * 1.1, v); piano(mix, l, t, d * e * 1.1, v * .9); t += d * e
    if bass:
        for k, x in enumerate(["Db3","Ab3","Db4"]): piano(mix, x, t0 + k * .05, t - t0, .5)
    return t
segs = []
# 1 peek: the goal
theme(0, .42, 2); add(mix, whoosh(.4), .85, .05); t = 1.2; segs.append(dict(k="warm", st=t))
# 2 warm-up: Db major scale, right hand
for j, x in enumerate(["Db4","Eb4","F4","Gb4","Ab4","Bb4","C5","Db5"]): piano(mix, x, t + j * .24, .3, .7)
t += 8 * .24 + .25; segs.append(dict(k="main", st=round(t, 3)))
# 3 main work: left hand line at 36 bpm with metronome
B = 60 / 36
for j, x in enumerate(["F5","Eb5","F5"]):
    piano(mix, x, t + j * B, B * 1.05, .78); add(mix, click(j == 0), t + j * B, .03)
t += 2.4 * B; segs.append(dict(k="run", st=round(t, 3)))
# 4 run-through: both hands, steadier
t = theme(t, .55, 4, .78, bass=False); segs.append(dict(k="goal", st=round(t, 3)))
# 5 the goal: full tempo with bass
t = theme(t, .42, 7, .85); END = t
for k, x in enumerate(["Db2","Ab2","Db3","F3","Ab3","Db4","F4","Ab4","Db5"]): piano(mix, x, END + k * .04, 1.5, .8)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=.28, dec=.6)
finish(mix, DUR, HERE, dict(segs=segs, peek=1.2, mainB=round(B, 3), end=round(END, 3)))
print("ok", DUR, segs, END)
