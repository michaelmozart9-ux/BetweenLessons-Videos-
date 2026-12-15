# "What note comes next? easy -> impossible": 5 public-domain openings stop one note early, pick 1 of 3
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
# n: (note, length in units) ; last entry = the missing note ; ch = chord under the answer
R = [
 dict(lab="easy", ans="Symphony No. 5", by="Beethoven", u=.2, n=[("G4",1),("G4",1),("G4",1),("Eb4",4)], op=["C","E♭","E"], ok=1, ch=["Eb3"]),
 dict(lab="medium", ans="Silent Night", by="Gruber", u=.25, n=[("G4",1.5),("A4",.5),("G4",1),("E4",2),("G4",1.5),("A4",.5),("G4",1),("E4",3)], op=["E","F","C"], ok=0, ch=["C3","G3"]),
 dict(lab="hard", ans="Turkish March", by="Mozart", u=.115, n=[("B4",1),("A4",1),("G#4",1),("A4",1),("C5",4),("D5",1),("C5",1),("B4",1),("C5",1),("E5",4)], op=["D","F","E"], ok=2, ch=["A3","C4"]),
 dict(lab="harder", ans="Canon in D", by="Pachelbel", u=.25, n=[("F#5",1),("E5",1),("D5",1),("C#5",1),("B4",1),("A4",1),("B4",1),("C#5",2)], op=["D","C♯","A"], ok=1, ch=["A3","E4"]),
 dict(lab="impossible", ans="Nocturne Op. 9 No. 2", by="Chopin", u=.165, n=[("Bb4",1),("G5",4),("F5",1),("G5",1),("F5",3),("Eb5",2),("Bb4",1)], op=["C","G","B♭"], ok=2, ch=["Eb3","Bb3","G4"]),
]
GUESS, SHOW, TAIL = 0.95, 0.8, 1.75
mix = np.zeros(int(30 * SR), np.float32); t = 0
for i, r in enumerate(R):
    r["st"] = round(t, 3); on = []; tt = t
    for nm, b in r["n"][:-1]:
        d = b * r["u"]; piano(mix, nm, tt, d * 1.1, 0.8); on.append(round(tt - t, 3)); tt += d
    r["on"] = on; r["play"] = round(tt - t, 3); t = tt
    for j in range(3): add(mix, tap(), t + j * GUESS / 3, 0.35)
    t += GUESS; show = SHOW if i < len(R) - 1 else TAIL
    piano(mix, r["n"][-1][0], t, show, 0.9)
    for m in r["ch"]: piano(mix, m, t, show, 0.55)
    t += show; r["end"] = round(t, 3)
DUR = round(t, 3)
mix = reverb(mix, wet=0.15, dec=0.3)
finish(mix, DUR, HERE, dict(guess=GUESS, rounds=R))
print("ok", DUR, [r["st"] for r in R])
