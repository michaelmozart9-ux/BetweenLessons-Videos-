# "Guess the piece from the sheet music: easy -> impossible" 5 public-domain openings
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
# notes: (name, beats, beam group or None, flags 1=8th 2=16th 0=quarter)
R = [
 dict(lab="easy", ans="Ode to Joy", by="Beethoven", spb=0.27, rep=1,
      n=[("E4",1,None,0),("E4",1,None,0),("F4",1,None,0),("G4",1,None,0),("G4",1,None,0),("F4",1,None,0),("E4",1,None,0),("D4",1,None,0)]),
 dict(lab="medium", ans="Für Elise", by="Beethoven", spb=0.36, rep=1,
      n=[("E5",.5,0,2),("D#5",.5,0,2),("E5",.5,1,2),("D#5",.5,1,2),("E5",.5,1,2),("B4",.5,1,2),("D5",.5,1,2),("C5",.5,1,2),("A4",1.2,None,1)]),
 dict(lab="hard", ans="Eine kleine Nachtmusik", by="Mozart", spb=0.36, rep=1,
      n=[("G4",1,None,0),("D4",.5,None,1),("G4",1,None,0),("D4",.5,None,1),("G4",.5,0,1),("D4",.5,0,1),("G4",.5,0,1),("B4",.5,0,1),("D5",1,None,0)]),
 dict(lab="harder", ans="In the Hall of the Mountain King", by="Grieg", spb=0.4, rep=1,
      n=[("A3",.5,0,1),("B3",.5,0,1),("C4",.5,0,1),("D4",.5,0,1),("E4",.5,1,1),("C4",.5,1,1),("E4",1,None,0)]),
 dict(lab="impossible", ans="Prelude in C", by="J.S. Bach", spb=0.56, rep=2,
      n=[("C4",.25,0,2),("E4",.25,0,2),("G4",.25,0,2),("C5",.25,0,2),("E5",.25,1,2),("G4",.25,1,2),("C5",.25,1,2),("E5",.25,1,2)]),
]
GUESS, SHOW = 0.8, 0.75
mix = np.zeros(int(30 * SR), np.float32); t = 0
for i, r in enumerate(R):
    r["st"] = round(t, 3); on = []; tt = t
    for rp in range(r["rep"]):
        for nm, b, _, _ in r["n"]:
            d = b * r["spb"]; piano(mix, nm, tt, d * 1.1, 0.8); on.append(round(tt - t, 3)); tt += d
    r["on"] = on; r["play"] = round(tt - t, 3); t = tt
    for j in range(3): add(mix, tap(), t + j * GUESS / 3, 0.35)
    t += GUESS
    show = SHOW if i < len(R) - 1 else 1.8
    if i == len(R) - 1:
        for m in ["C3", "G3", "E4", "C5"]: piano(mix, m, t, show, 0.6)
    t += show; r["end"] = round(t, 3)
DUR = round(t, 3)
mix = reverb(mix, wet=0.15, dec=0.3)
finish(mix, DUR, HERE, dict(guess=GUESS, rounds=R))
print("ok", DUR, [r["play"] for r in R])
