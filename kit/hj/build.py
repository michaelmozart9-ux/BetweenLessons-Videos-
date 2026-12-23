# Practice concept test (C4/D5 from reviews 21+23 Dec): "How far can your hand jump?" Right hand: thumb on D#5, jump to the target and back.
# Levels: a third -> a fifth -> an octave -> a twelfth -> two octaves -> two octaves at sixteenth speed.
# Payoff fact: Liszt's La Campanella (1851, public domain) has right-hand leaps of up to two octaves within a sixteenth note (Wikipedia, "La campanella").
# The repeated high D# is the 'little bell'. G# minor. 1 s sneak peek of level 6. Ends on G# minor chord (peek starts there -> loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
LO = "D#5"
L = [("a third", "F#5", .25), ("a fifth", "A#5", .25), ("an octave", "D#6", .25), ("a twelfth", "A#6", .25), ("two octaves", "D#7", .25), ("two octaves, liszt speed", "D#7", .125)]
mix = np.zeros(int(30 * SR), np.float32); S = []
def bassbar(t0, d):
    piano(mix, "G#1", t0, d * .9, .55); piano(mix, "G#2", t0, d * .9, .45)
    for n in ["B3", "D#4"]: piano(mix, n, t0 + .02, d * .8, .3)
    piano(mix, "D#2", t0 + d, d * .9, .55)
    for n in ["G3", "A#3", "C#4"]: piano(mix, n, t0 + d + .02, d * .8, .3)
def jumps(t0, hi, u, n, v=.8):
    out = []
    for k in range(n):
        nt = LO if k % 2 == 0 else hi; piano(mix, nt, t0 + k * u, u * 1.6, v + (.1 if k % 2 else 0)); out.append(round(t0 + k * u, 3))
        if k % 2: add(mix, click(False), t0 + k * u, .012)
    return out
# sneak peek: level 6, 0.9 s
jumps(0, "D#7", .125, 7, .85); piano(mix, "G#2", 0, .9, .6); piano(mix, "G#1", 0, .9, .6); add(mix, whoosh(.35), .7, .05)
mix[int(.95 * SR):] *= 0
t = 1.0; PEEK = t
for i, (lab, hi, u) in enumerate(L):
    st = t; n = 8 if i < 5 else 16; last = i == 5
    if last: add(mix, riser(.9), st - .1, .02)
    on = jumps(st, hi, u, n, .72 + .03 * i); bassbar(st, n * u / 2)
    if i >= 3: [add(mix, kick(), st + k * n * u / 4, .02 + .006 * i) for k in range(4)]
    t = st + n * u
    S.append(dict(lab=lab, lo=P(LO), hi=P(hi), u=u, st=round(st, 3), on=[round(o - st, 3) for o in on]))
    if not last: t += .1
END = t
for k, x in enumerate(["G#1", "G#2", "D#3", "G#3", "B3", "D#4", "G#4", "B4", "D#5", "D#7"]): piano(mix, x, END + k * .015, 1.6, .85)
add(mix, boom(), END, .05)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=.22, dec=.5)
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, end=round(END, 3)))
print("ok", DUR, [s["st"] for s in S], END)
