# "Happy Birthday, but Beethoven wrote it" (16 Dec). Happy Birthday (public domain) in 4 styles: normal C major ->
# Für Elise style (A minor) -> Moonlight style (C# minor) -> 5th Symphony style (C minor, ends on a huge C MAJOR chord like the 5th does). Loops C -> C.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
RH = [.75, .25, 1, 1, 1, 2, .75, .25, 1, 1, 1, 2]
mix = np.zeros(int(25 * SR), np.float32); L = []; t = 0
def mel(names, t0, b, v=0.85, octv=False, octdown=False):
    on = []; tt = t0
    for nm, d in zip(names, RH[:len(names)]):
        piano(mix, nm, tt, d * b * 1.05, v); on.append(round(tt, 3))
        if octv: piano(mix, P(nm) + 12, tt, d * b, v * 0.75)
        if octdown: piano(mix, P(nm) - 12, tt, d * b, v * 0.6)
        tt += d * b
    return on, tt
# 1 normal
b = .27; st = t
on, t = mel(["G4","G4","A4","G4","C5","B4","G4","G4","A4","G4","D5","C5"], t, b)
for k, ch in enumerate([["C3","E3","G3"], ["G2","D3","F3"], ["G2","D3","F3"], ["C3","E3","G3"]]):
    for m in ch: piano(mix, m, st + k * 3 * b, 3 * b, 0.45)
L.append(dict(lab="normal", st=st, notes=["G4","G4","A4","G4","C5","B4","G4","G4","A4","G4","D5","C5"], on=[o - st for o in on]))
# 2 Für Elise style
st = t; u = .11
for k, nm in enumerate(["E5","D#5","E5","D#5","E5"]): piano(mix, nm, t + k * u, u * 1.2, 0.7)
t += 5 * u + .05; b = .3
names = ["E5","E5","F5","E5","A5","G#5","E5","E5","F5","E5","B5","A5"]
on, t2 = mel(names, t, b, 0.8)
for k, ch in enumerate([["A2","E3","A3"], ["E2","E3","G#3"], ["E2","E3","G#3"], ["A2","E3","A3"]]):
    for j, m in enumerate(ch): piano(mix, m, t + k * 3 * b + j * b * .5, 2.4 * b, 0.5)
L.append(dict(lab="für elise style", st=st, notes=names, on=[o - st for o in on])); t = t2
# 3 Moonlight style
st = t; b = .5; names = ["G#4","G#4","A4","G#4","C#5","C5"]
on, t2 = mel(names, t, b, 0.8, octdown=True)
trip = [["G#3","C#4","E4"]] * 3 + [["G#3","C4","D#4"]] * 3
for k, tr in enumerate(trip):
    piano(mix, "C#3" if k < 3 else "G#2", t + k * b, b, 0.45)
    for j, m in enumerate(tr): piano(mix, m, t + k * b + j * b / 3, b / 3 * 1.6, 0.4)
L.append(dict(lab="moonlight style", st=st, notes=names, on=[o - st for o in on])); t = t2
# 4 5th Symphony style
st = t; u = .16
for k, (nm, d) in enumerate([("G4", u), ("G4", u), ("G4", u), ("Eb4", .62)]):
    tt = t + min(k, 3) * u; piano(mix, nm, tt, d, 0.95); piano(mix, P(nm) - 12, tt, d, 0.8); piano(mix, P(nm) - 24, tt, d, 0.6)
mot_on = [round(t + k * u - st, 3) for k in range(4)]
add(mix, boom(0.8), t + 3 * u, 0.05); t += 3 * u + .7
b = .24; names = ["G4","G4","Ab4","G4","C5","B4","G4","G4","Ab4","G4","D5","C5"]
on, t2 = mel(names, t, b, 0.95, octv=True)
for k, ch in enumerate([["C2","C3","Eb3","G3"], ["G1","G2","B2","D3"], ["G1","G2","B2","F3"], ["C2","C3","Eb3","G3"]]):
    if k == 3: break
    for m in ch: piano(mix, m, t + k * 3 * b, 3 * b * 0.9, 0.6)
END = on[-1]
for j, m in enumerate(["C1","C2","G2","C3","E3","G3","C4","E4","G4","C5","E5","G5"]): piano(mix, m, END + j * 0.012, 1.6, 0.85)
add(mix, boom(1.3), END, 0.1)
L.append(dict(lab="5th symphony style", st=st, notes=["G4","G4","G4","Eb4"] + names, on=mot_on + [o - st for o in on]))
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=0.2, dec=0.45)
finish(mix, DUR, HERE, dict(levels=L, end=END))
print("ok", DUR, [round(l["st"], 2) for l in L])
