# Product-led: "What happens if you skip piano over Christmas?" One chord of Pachelbel's Canon (public domain) per practice day.
# 20-23 Dec play, 24-26 skipped (tune hangs), 27: restart from bar 1? no -> plan waited -> tune carries on from the next note and resolves on D (loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
C = 1.17; E = C / 4
CH = [("D2",["D3","A3","D4","F#4"],"F#5","D5"),("A2",["A2","E3","A3","C#4"],"E5","C#5"),("B2",["B2","F#3","B3","D4"],"D5","B4"),("F#2",["F#2","C#3","F#3","A3"],"C#5","A4"),
      ("G2",["G2","D3","G3","B3"],"B4","G4"),("D2",["D3","A3","D4","F#4"],"A4","F#4"),("G2",["G2","D3","G3","B3"],"B4","G4"),("A2",["A2","E3","A3","C#4"],"C#5","E4")]
mix = np.zeros(int(30 * SR), np.float32); ev = []
def bar(i, t0, big=False, d=C):
    b, arp, m, h = CH[i]
    for k in range(4): piano(mix, arp[k], t0 + k * E, E * 2.2, .58 if not big else .68)
    piano(mix, m, t0, d * 1.05, .95); piano(mix, h, t0, d * 1.05, .62)
    if big: piano(mix, b, t0, C, .75); piano(mix, P(m) + 12 if P(m) + 12 <= 86 else m, t0, C, .6); piano(mix, P(h) + 12, t0 + C / 2, C / 2, .5)
    ev.append(round(t0, 3))
def jingle(t0, g=.011):
    for k in range(3): add(mix, sparkle(seed=20 + k, n=6, d=.25), t0 + k * .17, g)
t = 0
for i in range(4): bar(i, t); t += C
SK = t
for k in range(3): jingle(SK + k * .72)
t = SK + 3 * .72; RS = t
piano(mix, "F#5", t, .5, .9); piano(mix, "D3", t, .5, .6); piano(mix, "A3", t + .25, .4, .55); piano(mix, "E5", t + .5, .35, .9); piano(mix, "C#4", t + .5, .3, .55)
add(mix, scratch(.4), t + .86, .07); add(mix, buzz(), t + .9, .05); t += 1.45; GO = t
add(mix, ding(1174.66), t, .02)
for i in range(4, 8): bar(i, t, True); t += C
END = t
for j, n in enumerate(["D2","D3","A3","D4","F#4","A4","D5","F#5"]): piano(mix, n, END + j * .015, 1.5, .8)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=.24, dec=.5)
finish(mix, DUR, HERE, dict(ev=ev, C=C, skip=round(SK, 3), sd=.72, restart=round(RS, 3), go=round(GO, 3), end=round(END, 3)))
print("ok", DUR, SK, RS, GO, END)
