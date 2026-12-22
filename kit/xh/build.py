# Concept test (Practice): "Can your hands do this? Cross test" on the Carol of the Bells motif (Leontovych 1914, public domain), G minor, 3/4.
# Notes land on a LEFT or RIGHT pad; the label says which hand must tap. 1 normal -> 2 hands crossed -> 3 swap every bar ->
# 4 left hand keeps the beat in the middle, right hand jumps OVER it every note (Scarlatti is famous for hand-crossing sonatas).
# 1 s sneak peek of level 4. Ends on G minor (loops to the motif).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
MOT = [("A#", 0, 1), ("A", 1, .5), ("A#", 1.5, .5), ("G", 2, 1)]   # beat offsets in a 3/4 bar
LV = [dict(lab="1 · normal", bars=2, beat=.42, mode="normal"), dict(lab="2 · hands crossed", bars=2, beat=.38, mode="crossed"),
      dict(lab="3 · swap every bar", bars=4, beat=.33, mode="swap"), dict(lab="4 · jump over!", bars=4, beat=.29, mode="jump")]
mix = np.zeros(int(30 * SR), np.float32)
def level(t0, L, peek=False):
    ev = []; b = L["beat"]
    for bar in range(L["bars"]):
        bt = t0 + bar * 3 * b
        piano(mix, "G2", bt, 3 * b * 1.05, .5)
        for j, (n, o, d) in enumerate(MOT):
            tt = bt + o * b
            if L["mode"] == "jump":
                pad = 0 if j % 2 == 0 else 2; hand = "R"; note = n + ("4" if pad == 0 else "5")
            else:
                pad = 2 if j % 2 == 0 else 0
                crossed = L["mode"] == "crossed" or (L["mode"] == "swap" and bar % 2 == 1)
                hand = ("R" if pad == 2 else "L") if not crossed else ("L" if pad == 2 else "R"); note = n + ("5" if pad == 2 else "4")
            piano(mix, note, tt, d * b * 1.2, .85); ev.append(dict(t=round(tt - t0, 3), pad=pad, h=hand))
        if L["mode"] == "jump":
            for k in range(3):
                for x in ["G3", "D4"]: piano(mix, x, bt + k * b, b * .9, .38)
                ev.append(dict(t=round(bt + k * b - t0, 3), pad=1, h="L"))
        for k in range(3): add(mix, click(k == 0), bt + k * b, .012)
    ev.sort(key=lambda e: e["t"]); return ev, L["bars"] * 3 * b
# sneak peek: level 4, first bar
pev, _ = level(0, dict(LV[3], bars=1)); PEEK = 0.95
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .012)
t = PEEK + .05; S = []
for i, L in enumerate(LV):
    st = t; lead = .25
    if i == 3: add(mix, riser(.9), st + lead - .2, .02)
    add(mix, kick(), st + lead, .03)
    ev, ln = level(st + lead, L); t = st + lead + ln
    S.append(dict(lab=L["lab"], mode=L["mode"], beat=L["beat"], st=round(st, 3), t0=round(st + lead, 3), ev=ev))
    if i < 3: t += .1
END = t
for k, x in enumerate(["G1", "G2", "D3", "G3", "A#3", "D4", "G4", "A#4", "D5", "G5"]): piano(mix, x, END + k * .02, 1.6, .8)
add(mix, boom(), END, .04)
DUR = round(END + 1.4, 3)
mix = reverb(mix, wet=.2, dec=.45)
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, peekEv=pev, end=round(END, 3)))
print("ok", DUR, END, [s["st"] for s in S])
