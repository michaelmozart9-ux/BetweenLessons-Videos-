# Happy Birthday, but every note is in the wrong octave (melody public domain US 2016 / EU 2017). Real effect: Diana Deutsch's "mysterious melody"
# (same note names, random octaves -> tune becomes hard to recognise). Levels go impossible -> normal; level 5 = the real tune = payoff, ends on C (loops).
import os, sys, random; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
def note(mix, m, t, dur, v):
    if 33 <= m <= 89: return piano(mix, m, t, dur, v)
    base = 33 if m < 33 else 89; s = smp(base); r = 2 ** ((m - base) / 12); n = min(int(len(s) / r), int((dur + .3) * SR))
    y = np.interp(np.arange(n) * r, np.arange(len(s)), s).astype(np.float32); k = min(n, int(.3 * SR)); y[-k:] *= np.linspace(1, 0, k); add(mix, y * v ** 1.5, t, .9)
P1 = [("G4",0,1.5),("G4",1.5,.5),("A4",2,2),("G4",4,2),("C5",6,2),("B4",8,4)]
P2 = [("G4",12,1.5),("G4",13.5,.5),("A4",14,2),("G4",16,2),("D5",18,2),("C5",20,4)]
E = 0.175                       # seconds per 8th
rnd = random.Random(7)
def spread(mel, octs, moved=None):
    out = []; prev = 0
    for i, (n, b, d) in enumerate(mel):
        m = P(n)
        if moved is None:
            o = rnd.choice([o for o in octs if o != prev] or octs); prev = o
        else: o = moved.get(i, 0)
        out.append((m + 12 * o, b, d))
    return out
LV = [dict(lab="impossible", ev=spread(P1, [-3, -2, -1, 1, 2, 3])),
      dict(lab="very hard", ev=spread(P1, [-2, -1, 1, 2])),
      dict(lab="hard", ev=spread(P1, [-1, 0, 1])),
      dict(lab="medium", ev=spread(P1, None, {2: -1, 4: 1})),
      dict(lab="normal", ev=[(P(n), b, d) for n, b, d in P1 + P2])]
mix = np.zeros(int(30 * SR), np.float32); notes = []; t = 0.0
for i, L in enumerate(LV):
    L["st"] = round(t, 3)
    for m, b, d in L["ev"]:
        tt = t + b * E; dd = d * E * (0.95 if i < 4 else 1.0); piano_v = 0.78 if i < 4 else 0.72
        note(mix, m, tt, dd + 0.15, piano_v); notes.append(dict(m=int(m), t=round(tt, 3), d=round(dd, 3), s=i))
        if i == 4 and b in (12, 18, 20): note(mix, {12: 48, 18: 43, 20: 48}[b], tt, 2 * E if b != 20 else 4 * E, .55)
    if i == 4:
        for b, r in ((0, 48), (6, 43)): note(mix, r, t + b * E, 4 * E, .5)
    L["en"] = round(t + (12 if i < 4 else 24) * E, 3)
    t = L["en"] + (0.42 if i < 4 else 0)
    if i < 4: add(mix, whoosh(.3), t - .2, .2)
    L["ev"] = [[int(m), b, d] for m, b, d in L["ev"]]
END = t
for j, m in enumerate([36, 48, 52, 55, 60, 64, 67, 72]): note(mix, m, END - 4 * E + j * .01, 1.3, .5)   # big C chord under the last note
add(mix, sparkle(), END - 4 * E, .25)
DUR = round(END + 0.9, 2)
mix = reverb(mix, wet=.16, dec=.35)
downs = [n["t"] for n in notes if n["s"] == 4 and n["m"] in (67, 72) and False] + [LV[4]["st"] + k * 6 * E for k in range(4)]
finish(mix, DUR, HERE, dict(levels=LV, notes=notes, end=round(END, 3), downs=[round(x, 3) for x in downs], accents=[n["t"] for n in notes if n["s"] >= 2]))
print("ok", DUR, [L["st"] for L in LV], END)
