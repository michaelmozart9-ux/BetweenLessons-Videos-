# PRACTICE product-led (H8, New Year): "Start Monday 4 Jan. Play Clair de Lune by Valentine's Day?" 4 Jan (Mon) -> 14 Feb (Sun) = exactly 6 weeks.
# Real features: 6-week plan, one milestone per week, tempo target % + BPM every session, missed day just waits, too easy/hard +/-5%.
# EXAMPLE plan (the documented product example): Clair de Lune, Grade 6, 5 days/week, 30 min; W1 D1 opening theme left hand 40% / 36 BPM (100% = 90 BPM).
# Debussy, Clair de Lune (1905, public domain). Peek of week 6 at full tempo, question + 1.5 s think beat, weeks speed up, payoff = 14 Feb full tempo, ends Db.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
mix = np.zeros(int(30 * SR), np.float32)
DY = [("Ab5","F5",2),("Gb5","Eb5",1),("Ab5","F5",1),("Gb5","Eb5",2),("F5","Db5",1),("Gb5","Eb5",1),("F5","Db5",2),("Eb5","C5",1)]
E100 = 0.42
def theme(t0, pct, maxdur, v=.78, bass=True, n=None):
    e = E100 * 100 / pct; t = t0; ns = []
    for k, (u, l, d) in enumerate(DY if n is None else DY[:n]):
        if n is None and t + d * e - t0 > maxdur + 0.05 and k > 0: break
        for j, x in enumerate((u, l)): piano(mix, x, t, d * e * 1.1, v * (1 if j == 0 else .9)); ns.append([round(t, 3), P(x), round(d * e, 3)])
        t += d * e
    if bass:
        for k, x in enumerate(["Db3","Ab3","Db4"]): piano(mix, x, t0 + k * .05, t - t0, .45); ns.append([round(t0 + k * .05, 3), P(x), round(t - t0, 3)])
    return t, ns
# peek: week 6, full tempo
_, PK = theme(0, 100, 1.0, .8, n=2); add(mix, whoosh(.4), .85, .03)
Q = 1.1
qn = []
for k, x in enumerate(["Db3","Ab3","F4","Ab4","Db5"]): piano(mix, x, Q + k * .22, 2.6 - k * .22, .45); qn.append([round(Q + k * .22, 3), P(x), 2.0])
TH = Q + 2.4; RV = TH + 1.5; k = 0; tt = TH + .1
while tt < RV - .05: add(mix, click(k % 4 == 0), tt, .006); tt += .25; k += 1
add(mix, ding(1318.5, .8), RV, .01)
WK = [(1, 40, "left hand · opening theme", "4–10 jan"), (2, 52, "right hand · opening", "11–17 jan"), (3, 64, "hands together · slow", "18–24 jan"),
      (4, 76, "hands together · page 1", "25–31 jan"), (5, 88, "the whole opening", "1–7 feb"), (6, 100, "full tempo 🎯", "8–14 feb")]
S = []; t = RV
for i, (w, pct, ms, dates) in enumerate(WK):
    last = i == 5
    if i == 0:  # left hand first: Db bass line alone, at 36 bpm with clicks
        b = 60 / 36; ns = []
        for j, x in enumerate(["Db3","Ab3","Db4"]): piano(mix, x, t + j * b * .5, b * 1.2, .6); ns.append([round(t + j * b * .5, 3), P(x), round(b, 3)])
        for j in range(3): add(mix, click(j == 0), t + j * b * .5, .02)
        e = t + 2.2
    else:
        e, ns = theme(t, pct, 2.0 if not last else 9, .74 + .02 * i, bass=i >= 2)
        if not last: e = max(e, t + 1.9)
    S.append(dict(wk=w, pct=pct, bpm=round(90 * pct / 100), ms=ms, dates=dates, st=round(t, 3), notes=ns))
    t = e + (0.1 if not last else 0)
END = round(t, 3)
for k, x in enumerate(["Db2","Ab2","Db3","F3","Ab3","Db4","F4","Ab4","Db5"]): piano(mix, x, END + k * .03, 1.5, .78)
add(mix, boom(1.2), END, .02); add(mix, sparkle(), END, .005)
DUR = round(END + 1.4, 3)
mix = reverb(mix, wet=.28, dec=.6)
finish(mix, DUR, HERE, dict(weeks=S, peek=Q, peekNotes=PK, qNotes=qn, th=round(TH, 3), rv=round(RV, 3), end=END))
print("ok", DUR, END, [s["st"] for s in S])
