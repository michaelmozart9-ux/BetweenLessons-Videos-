# "9 days to learn Silent Night before Christmas?" (Gruber 1818, public domain), C major. Example tempo ladder 40 -> 60 -> 80 -> 100%.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
FR = [("G4",1.5),("A4",.5),("G4",1),("E4",3)]; B100 = .38
LV = [dict(lab="day 1", pct=40, n=3), dict(lab="day 4", pct=60, n=4), dict(lab="day 7", pct=80, n=4), dict(lab="christmas 🎄", pct=100, n=8)]
mix = np.zeros(int(25 * SR), np.float32); t = 0
for i, L in enumerate(LV):
    b = B100 * 100 / L["pct"]; st = t; on = []; seq = (FR + FR)[:L["n"]]
    for k, (nm, d) in enumerate(seq):
        piano(mix, nm, t, d * b * 1.05, 0.8 if i < 3 else 0.9); on.append(round(t - st, 3))
        if i == 3: [piano(mix, m, t, d * b, 0.45) for m in (["C3","G3","E4"] if nm != "A4" else [])]
        t += d * b
    if i < 3:
        nb = int(round((t - st) / b)); [add(mix, click(k == 0), st + k * b, 0.18) for k in range(nb)]
        t += 0.15
    L.update(st=round(st, 3), on=on, notes=[s[0] for s in seq])
END = t - 0.0
for j, m in enumerate(["C2","C3","G3","C4","E4","G4","C5"]): piano(mix, m, END + j * .015, 1.5, 0.75)
add(mix, sparkle(), END, 0.05)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=0.2, dec=0.4)
finish(mix, DUR, HERE, dict(levels=LV, end=END))
print("ok", DUR, [L["st"] for L in LV])
