# "Guess the carol: 1 note -> 5 notes" — We Wish You a Merry Christmas (traditional, public domain), G major.
# Options all start on D: Jingle Bells (D B A G), O Christmas Tree (D G G G A), Hark! The Herald (D G G F#), answer = We Wish You.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
NS = ["D4","G4","G4","A4","G4","F#4","E4","E4"]; BT = [1,1,.5,.5,.5,.5,1,1]; B = .42; GUESS = 1.15
mix = np.zeros(int(25 * SR), np.float32); R = []; t = 0
for k in range(1, 6):
    st = t; on = []
    for j in range(k):
        piano(mix, NS[j], t, BT[j] * B * 1.05, 0.85); on.append(round(t - st, 3)); t += BT[j] * B
    play = round(t - st, 3)
    for j in range(3): add(mix, tap(), t + j * GUESS / 3, 0.3)
    t += GUESS; R.append(dict(st=round(st, 3), on=on, play=play, k=k))
# reveal: whole first phrase with chords, then G chord
st = t; on = []; b = .33
for j, (nm, d) in enumerate(zip(NS, BT)):
    piano(mix, nm, t, d * b * 1.05, 0.9); on.append(round(t - st, 3))
    if j == 1: [piano(mix, m, t, 4 * b, 0.45) for m in ["G2","D3","B3"]]
    if j == 6: [piano(mix, m, t, 2 * b, 0.45) for m in ["C3","G3","C4"]]
    t += d * b
END = t
for j, m in enumerate(["G1","G2","D3","G3","B3","D4","G4"]): piano(mix, m, END + j * .015, 1.5, 0.75)
add(mix, sparkle(), END, 0.05)
R.append(dict(st=round(st, 3), on=on, play=round(END - st, 3), k=8, reveal=True))
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=0.18, dec=0.35)
finish(mix, DUR, HERE, dict(rounds=R, notes=NS, guess=GUESS, end=END))
print("ok", DUR, [r["st"] for r in R])
