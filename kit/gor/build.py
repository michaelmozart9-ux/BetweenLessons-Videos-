# "Guess the piece from ONLY the rhythm" 4 rounds; last one is a trick: Bridal Chorus (Wagner 1850) and Funeral March (Chopin 1839)
# share the same rhythm in their first 4 notes. All public domain.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
from scipy.signal import butter, lfilter
def clap(v=1, seed=0):
    rng = np.random.default_rng(seed); t = T(.16); y = np.zeros(len(t))
    for d0 in (0, .009, .019):
        i = int(d0 * SR); y[i:] += rng.standard_normal(len(t) - i) * np.exp(-t[: len(t) - i] * (160 if d0 < .015 else 38))
    b, a = butter(2, [700 / (SR / 2), 3600 / (SR / 2)], "band"); return (lfilter(b, a, y) * v).astype(np.float32)
# n = (beats, kind, beam, tune note); u = seconds per beat when clapped, ur = when the tune is revealed
J = [("E5",)] * 6
R = [
 dict(lab="easy", ans="Beethoven's 5th", u=.40, ur=.40, gs=.5, hold=.15, n=[(.5,"8",0,"G4"),(.5,"8",0,"G4"),(.5,"8",0,"G4"),(2,"h",None,"Eb4")]),
 dict(lab="medium", ans="Jingle Bells", u=.25, ur=.21, gs=.45, hold=.1, n=[(1,"q",None,"E5"),(1,"q",None,"E5"),(2,"h",None,"E5"),(1,"q",None,"E5"),(1,"q",None,"E5"),(2,"h",None,"E5")]),
 dict(lab="hard", ans="William Tell Overture", u=.42, ur=.40, gs=.5, hold=.2,
      n=[(.25,"16",0,"B4"),(.25,"16",0,"B4"),(.5,"8",0,"B4"),(.25,"16",1,"B4"),(.25,"16",1,"B4"),(.5,"8",1,"B4"),(.25,"16",2,"B4"),(.25,"16",2,"B4"),(.5,"8",2,"E5"),(.5,"8",3,"F#5"),(.5,"8",3,"G#5")]),
 dict(lab="impossible", ans="", u=.46, ur=.46, gs=.7, hold=0, n=[(1,"q",None,"F4"),(.75,"8.",0,"Bb4"),(.25,"16",0,"Bb4"),(2,"h",None,"Bb4")]),
]
LHC = {0: {0: ["G3","G2"], 1: ["G3","G2"], 2: ["G3","G2"], 3: ["Eb3","Eb2"]}, 1: {0: ["C3","G3","C4"], 2: ["E3","G3","C4"], 3: ["C3","G3","C4"], 5: ["E3","G3","C4"]},
       2: {0: ["E3","G#3"], 2: ["E3","G#3"], 5: ["E3","G#3"], 8: ["E3","G#3","B3"], 9: ["B2","A3"], 10: ["E3","B3"]},
       3: {0: ["Bb2","D4"], 1: ["Bb2","F3","D4"], 3: ["Bb2","F3","D4"]}}
mix = np.zeros(int(30 * SR), np.float32); t = 0
for i, r in enumerate(R):
    r["st"] = round(t, 3); on = []; tt = t
    for k, (b, *_r) in enumerate(r["n"]): c = clap(1, k); add(mix, c / np.max(np.abs(c)), tt, .3); on.append(round(tt - t, 3)); tt += b * r["u"]
    r["on"] = on; r["play"] = round(tt - t, 3); t = tt
    for j in range(2): add(mix, tap(), t + j * r["gs"] / 2, .25)
    t += r["gs"]; r["rev"] = round(t - r["st"], 3); ron = []; tt = t
    for k, (b, _, _, nm) in enumerate(r["n"]):
        d = b * r["ur"]; piano(mix, nm, tt, d * 1.05, .85); ron.append(round(tt - r["st"], 3))
        for m in LHC[i].get(k, []): piano(mix, m, tt, d * 1.05, .55)
        tt += d
    r["ron"] = ron; t = tt + r["hold"]
# second answer of the last round: Chopin Funeral March, B flat minor, same rhythm
r = R[3]; t -= .1; r["rev2"] = round(t - r["st"], 3); ron = []; tt = t; U2 = .50
for k, (b, *_x) in enumerate(r["n"]):
    last = k == 3; d = 1.9 if last else b * U2; piano(mix, "Bb4", tt, d, .85); piano(mix, "Bb3", tt, d, .5); ron.append(round(tt - r["st"], 3)); tt += b * U2
for k in range(5):
    for m in (["Bb1","F2","Bb2","Db3"] if k % 2 == 0 else ["Bb1","Gb2","Bb2","Db3"]): piano(mix, m, t + k * U2, U2 * 1.1 if k < 4 else 1.0, .6)
r["ron2"] = ron; END = t + 2 * U2
DUR = round(END + 1.5, 3)
mix = reverb(mix, wet=.15, dec=.3)
mix = np.tanh(1.8 * mix / np.percentile(np.abs(mix), 99.9))  # soft limit so the piano is loud enough next to the claps
finish(mix, DUR, HERE, dict(rounds=R, end=round(END, 3)))
print("ok", DUR, [(r["st"], r["rev"]) for r in R], END)
