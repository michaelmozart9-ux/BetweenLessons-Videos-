# Product-led: "Turkish March too fast? Which week are you?" Mozart, Rondo alla Turca (public domain). EXAMPLE 6-week plan:
# tempo target every session (% + BPM), one milestone per week, hands separate first, too easy +5% / too hard -5%.
# 100% = 132 bpm (example). Sneak peek of week 6 at full tempo, payoff = week 6 full phrase, ends on A minor.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
G12 = [("B4",1),("A4",1),("G#4",1),("A4",1),("C5",2),("D5",1),("C5",1),("B4",1),("C5",1),("E5",2)]
G3 = [("F5",1),("E5",1),("D#5",1),("E5",1),("B5",1),("A5",1),("G#5",1),("A5",1),("B5",1),("A5",1),("G#5",1),("A5",1),("C6",4)]
FULL = 132
W = [(1, 40, False, G12), (2, 52, False, G12), (3, 64, True, G12), (4, 76, True, G12), (5, 88, True, G12), (6, 100, True, G12 + G3)]
mix = np.zeros(int(30 * SR), np.float32)
def phrase(mel, pct, t0, lh, v=.78, cut=None):
    u = 60 / (FULL * pct / 100) / 4; t = t0; notes = []
    for k, (n, d) in enumerate(mel):
        if cut is not None and k >= cut: break
        piano(mix, n, t, d * u * 1.05, v + (.06 if k % 4 == 0 else 0)); notes.append([round(t, 3), P(n), round(d * u, 3)]); t += d * u
    if lh:   # simplified left hand: A then C-E eighths from the C5 downbeat
        b0 = t0 + 4 * u; e = 2 * u; k = 0; tt = b0
        while tt < t - 1e-6:
            for x in (["A3"] if k % 4 == 0 else ["C4","E4"]): piano(mix, x, tt, e * .9, .55); notes.append([round(tt, 3), P(x), round(e, 3)])
            k += 1; tt += e
    return t, notes, u
pe, pkn, _ = phrase(G12, 100, 0, True, .8, cut=8); add(mix, whoosh(.4), .78, .05)
t = 1.05; PEEK = t; S = []
for i, (wk, pct, lh, mel) in enumerate(W):
    st = t; last = i == 5
    if last: add(mix, riser(1.2), st, .018)
    e, ns, u = phrase(mel, pct, st, lh, .74 + .02 * i)
    for k in range(int(round((e - st) / (4 * u)))): add(mix, click(k % 2 == 0), st + k * 4 * u, .018)
    if last:
        END = e - 3 * u
        for k, x in enumerate(["A2","A3","E4","A4","C5"]): piano(mix, x, END - u + k * .02, 1.6, .7)
        add(mix, boom(), END - u, .04)
    S.append(dict(wk=wk, pct=pct, bpm=round(FULL * pct / 100), lh=lh, st=round(st, 3), notes=ns))
    t = e + .15
END = round(END, 3); DUR = round(END + 1.4, 3)
mix = reverb(mix, wet=.2, dec=.45)
finish(mix, DUR, HERE, dict(weeks=S, peek=PEEK, peekNotes=pkn, end=END))
print("ok", DUR, END, [s["st"] for s in S])
