# "In the Hall of the Mountain King at 7 speeds: 40% -> 250%" (Grieg, 1875, public domain). B minor, unit = 8th.
# Sneak peek: 1 s of the 250% level first (labelled), whoosh, then 40% ... 250%. Ends on B minor chord (loops to B3 start).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
BARS = [[("B3",1),("C#4",1),("D4",1),("E4",1),("F#4",1),("D4",1),("F#4",2)],
        [("F4",1),("C#4",1),("F4",2),("E4",1),("C4",1),("E4",2)],
        [("B3",1),("C#4",1),("D4",1),("E4",1),("F#4",1),("D4",1),("F#4",1),("B4",1)],
        [("A4",1),("F#4",1),("D4",1),("F#4",1),("A4",4)]]
BASS = [["B2","F#2"], ["C#3","F#2"], ["B2","F#2"], ["D3","A2"]]
PCT = [40, 60, 80, 100, 130, 170, 250]; NB = [1, 1, 1, 1, 2, 2, 4]
U100 = 0.16
mix = np.zeros(int(30 * SR), np.float32)
def play(t0, p, nb, peek=False):
    u = U100 * 100 / p; tt = t0; ons = []
    for b in range(nb):
        for k in range(8):
            if p >= 80:
                bs = BASS[b][k % 2]; piano(mix, bs, tt + k * u, u * 0.8, 0.42)
                if p >= 170 and P(bs) - 12 >= 33: piano(mix, P(bs) - 12, tt + k * u, u * 0.8, 0.4)
        for j, (n, d) in enumerate(BARS[b]):
            piano(mix, n, tt, d * u * (0.6 if p < 170 else 0.9), 0.8)
            if p >= 130: piano(mix, P(n) + 12, tt, d * u * 0.8, 0.55)
            ons.append([round(tt, 3), b, j]); tt += d * u
    return ons, tt
PEEK_P = 250
peek_on, PEEK = play(0, PEEK_P, 2, True); PEEK = round(PEEK + 0.12, 3)
add(mix, whoosh(0.35), PEEK - 0.25, 0.04)
ST = []; ON = []; t = PEEK
for i, (p, nb) in enumerate(zip(PCT, NB)):
    ST.append(round(t, 3)); ons, t = play(t, p, nb); ON.append(ons)
    if i: add(mix, whoosh(0.3), ST[i] - 0.15, 0.012)
END = round(t, 3); DUR = round(END + 1.45, 3)
for j, m in enumerate(["B1","B2","F#3","B3","D4","F#4","B4"]): piano(mix, m, END + j * 0.02, 1.4, 0.78)
add(mix, boom(1.2), END, 0.08)
mix = reverb(mix, wet=0.18, dec=0.35)
finish(mix, DUR, HERE, dict(st=ST, end=END, pct=PCT, on=ON, peek=PEEK, peekOn=peek_on, bars=[[n for n, d in b] for b in BARS]))
print("ok", DUR, ST, END)
