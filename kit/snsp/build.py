# "Silent Night at 6 speeds: 50% -> 300%" (Gruber 1818, public domain; first sung on Christmas Eve 1818, Oberndorf). C major 6/8, unit = 8th.
# Sneak peek: ~1 s of the 300% level first (labelled), whoosh, then 50% ... 300%. Ends on C major chord (loops to the G4/C start).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
BARS = [[("G4",3),("A4",1),("G4",2),("E4",6)],
        [("G4",3),("A4",1),("G4",2),("E4",6)],
        [("D5",4),("D5",2),("B4",6)],
        [("C5",4),("C5",2),("G4",6)]]
BASS = [["C3","G3","C4"], ["C3","G3","C4"], ["G2","D3","G3"], ["C3","G3","C4"]]
PCT = [50, 75, 100, 150, 200, 300]; NB = [1, 1, 1, 2, 2, 4]
U100 = 0.15   # one 16th at 100% (dotted quarter ~67 bpm); one 6/8 bar = 12 sixteenths = 1.8 s
mix = np.zeros(int(30 * SR), np.float32)
def play(t0, p, nb):
    u = U100 * 100 / p; tt = t0; ons = []
    for b in range(nb):
        for k in range(4):   # left hand waltz-ish: bass on 1, chord on 3 eighths (6/8 feel)
            bs = BASS[b]
            piano(mix, bs[0] if k % 2 == 0 else bs[1], tt + k * 3 * u, 3 * u * 0.9, 0.38)
            if p >= 100: piano(mix, bs[2], tt + k * 3 * u + u, 2 * u * 0.8, 0.28)
            if p >= 200 and k % 2 == 0: piano(mix, P(bs[0]) - 12, tt + k * 3 * u, 3 * u * 0.9, 0.36)
        for j, (n, d) in enumerate(BARS[b]):
            piano(mix, n, tt, d * u * 0.92, 0.8)
            if p >= 150: piano(mix, P(n) + 12, tt, d * u * 0.8, 0.5)
            ons.append([round(tt, 3), b, j]); tt += d * u
    return ons, tt
PEEK_P = 300
peek_on, PEEK = play(0, PEEK_P, 2); PEEK = round(PEEK + 0.1, 3)
add(mix, whoosh(0.35), PEEK - 0.25, 0.012)
ST = []; ON = []; t = PEEK
for i, (p, nb) in enumerate(zip(PCT, NB)):
    ST.append(round(t, 3)); ons, t = play(t, p, nb); ON.append(ons)
    if i: add(mix, whoosh(0.3), ST[i] - 0.15, 0.006)
END = round(t, 3); DUR = round(END + 1.45, 3)
for j, m in enumerate(["C2","C3","G3","C4","E4","G4","C5"]): piano(mix, m, END + j * 0.02, 1.4, 0.78)
add(mix, boom(1.2), END, 0.02)
mix = reverb(mix, wet=0.2, dec=0.4)
finish(mix, DUR, HERE, dict(st=ST, end=END, pct=PCT, on=ON, peek=PEEK, peekOn=peek_on, bars=[[n for n, d in b] for b in BARS]))
print("ok", DUR, ST, END)
