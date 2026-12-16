# "How many notes do you hear?" ear test, 6 rounds: 1, 2 (an octave: sounds like 1), 3, 5, 10, then ALL 88 keys. Count is revealed on the keyboard.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
def note(mix, m, t, dur, v):       # samples cover 33-89; outside that, resample the nearest one
    if 33 <= m <= 89: return piano(mix, m, t, dur, v)
    base = 33 if m < 33 else 89; s = smp(base); r = 2 ** ((m - base) / 12); n = min(int(len(s) / r), int((dur + .3) * SR))
    y = np.interp(np.arange(n) * r, np.arange(len(s)), s).astype(np.float32); k = min(n, int(.3 * SR)); y[-k:] *= np.linspace(1, 0, k); add(mix, y * v ** 1.5, t, .9)
R = [dict(lab="easy", n=[69], rev=.95, d=1.55), dict(lab="easy?", n=[57, 69], rev=1.35, d=2.25), dict(lab="medium", n=[57, 64, 73], rev=1.45, d=2.3),
     dict(lab="hard", n=[53, 60, 64, 67, 74], rev=1.6, d=2.5), dict(lab="very hard", n=[45, 49, 52, 55, 57, 61, 64, 67, 69, 73], rev=1.7, d=2.65),
     dict(lab="impossible", n=list(range(21, 109)), rev=2.2, d=2.2)]
t = 0.0
for r in R: r["st"] = round(t, 3); t += r["d"]
END = t; DUR = round(END + 1.45, 2); mix = np.zeros(int((DUR + 2) * SR), np.float32)
for i, r in enumerate(R):
    k = len(r["n"]); g = 0.95 / k ** 0.42 if k < 88 else 0.30
    L = 1.45 if i == 5 else r["rev"] - .05; bus = np.zeros_like(mix)
    for m in r["n"]: note(bus, m, r["st"], L, g)
    if i == 5: bus *= .6
    mix += bus
    if i < 5:
        for j, m in enumerate(r["n"]): note(mix, m, r["st"] + r["rev"] + j * .045, .5, .55 / k ** .2)   # reveal: the same notes one by one
        add(mix, ding(1568.0, .6), r["st"] + r["rev"], .03)
    if i: add(mix, whoosh(.3), r["st"] - .17, .012)
for j in range(88): note(mix, 21 + j, END - .42 + j * .42 / 88, .10, .20)     # sweep over every key into the answer
add(mix, boom(1.3), END, .05)
for j, m in enumerate([33, 45, 52, 57, 61, 64, 69, 81]): note(mix, m, END + j * .012, 1.3, .42)
mix = reverb(mix, wet=.16, dec=.3)
mix = np.tanh(mix / (5 * np.sqrt(np.mean(mix[:int(END * SR)] ** 2)) ) ); finish(mix, DUR, HERE, dict(rounds=R, end=round(END, 3)))
print("ok", DUR, [r["st"] for r in R], END)
