# PRACTICE product-led: "Skipped piano over Christmas?" Real feature: a missed day just waits (no catching up).
# Calendar 22-26 Dec: 2 sessions done, 3 skipped. A = a fixed calendar plan (ILLUSTRATION) says 3 behind; B = Between Lessons: today = week 1 day 3.
# Music: Beethoven, Moonlight Sonata mvt 1 opening (public domain), from frame 0. Ends on C# minor (loops to the first C# minor triplet).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
E = 0.2; BAR = 12 * E
CM = ["G#3","C#4","E4"]; A = ["A3","C#4","E4"]; D = ["A3","D4","F#4"]; G7 = ["G#3","C4","F#4"]; CMG = ["G#3","C#4","E4"]; G7b = ["F#3","C4","D#4"]
BARS = [([CM]*4, [("C#2",4)]), ([CM]*4, [("B1",4)]), ([A,A,D,D], [("A1",2),("F#1",2)]), ([G7,G7,CMG,G7b], [("G#1",4)])]
SEQ = BARS + BARS[:3]
mix = np.zeros(int(25 * SR), np.float32); notes = []
t = 0.0
for b, (tri, bass) in enumerate(SEQ):
    bt = t
    for k, ch in enumerate(tri):
        for i, n in enumerate(ch): tt = bt + (k * 3 + i) * E; piano(mix, n, tt, E * 2.2, 0.5 + (0.08 if i == 0 else 0)); notes.append([round(tt, 3), P(n), E])
    q = bt
    for n, beats in bass:
        for nn in (n, n[:-1] + str(int(n[-1]) + 1)): piano(mix, nn, q, beats * 3 * E, 0.55); notes.append([round(q, 3), P(nn), beats * 3 * E])
        q += beats * 3 * E
    if b >= 4:  # melody G#4 (dotted rhythm) on the 2nd pass
        for off, d in ((9 * E, 2.25 * E), (11.25 * E, 0.75 * E)): piano(mix, "G#4", bt + off, d * 1.3, 0.72); notes.append([round(bt + off, 3), P("G#4"), d])
    t += BAR
END = round(t, 3)
for j, n in enumerate(["C#2","C#3","G#3","C#4","E4","G#4"]): piano(mix, n, END + j * 0.02, 1.4, 0.7); notes.append([round(END, 3), P(n), 1.2])
add(mix, whoosh(0.45), 0.85, 0.008)
SKIP = [1.4, 2.0, 2.6, 3.2, 3.8]; TODAY = 4.4
for i, s in enumerate(SKIP): add(mix, tap() if i < 2 else click(False), s, 0.02 if i < 2 else 0.014)
LC, TH, RV = 5.3, 8.4, 9.9
for j in range(6): add(mix, tap(), TH + j * 0.25, 0.012)
add(mix, sparkle(), RV, 0.006); add(mix, boom(1.2), END, 0.02); add(mix, sparkle(), END, 0.006)
DUR = round(END + 1.4, 3)
mix = reverb(mix, wet=0.22, dec=0.5)
finish(mix, DUR, HERE, dict(notes=notes, end=END, peek=1.0, skip=SKIP, today=TODAY, lc=LC, th=TH, rv=RV))
print("ok", DUR, END)
