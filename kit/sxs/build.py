# "This scale is secretly a Christmas song": C major scale down (8 notes). Same 8 notes in every step, only the TIMING changes until it is Joy to the World
# (tune "Antioch", Lowell Mason, 1839, public domain: its first 8 notes are exactly a descending major scale). Step 5 = full version, ends on C (loops to the first C).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
SC = ["C5","B4","A4","G4","F4","E4","D4","C4"]
DUR16 = [[2.6]*7 + [3.8], [4,4,4,6,2,4,4,4], [4,3,1,6,2,4,4,6], [4,3,1,6,2,4,4,6]]
LAB = ["just a scale", "hold note 4 longer", "make note 3 short", "add the left hand"]
TAIL = [("G4",30,2),("A4",32,6),("A4",38,2),("B4",40,6),("B4",46,2)]
U = [.092, .072, .072, .070]; UF = .064
mix = np.zeros(int(30 * SR), np.float32); S = []
CG = {"C": ("C3", ["E3","G3"]), "F": ("F2", ["A3","C4"]), "G": ("G2", ["B3","D4"])}
PEEK = .95                                     # glimpse of step 5: one big C chord, no tune (keeps the answer hidden)
for j, n in enumerate(["C2","C3","G3","C4","E4","G4","C5","E5","G5","C6"]): piano(mix, n, j * .008, .85, .55)
add(mix, boom(.8), 0, .03); add(mix, whoosh(.35), PEEK - .22, .012)
t = PEEK
for i, d in enumerate(DUR16):
    u = U[i]; b = 0; on = []
    for n, x in zip(SC, d):
        piano(mix, n, t + b * u, x * u * .98, .84); on.append(round(b * u, 4)); b += x
    if i == 3:
        for b0, c in ((0, "C"), (4, "G"), (8, "C"), (14, "F"), (16, "C"), (20, "G"), (24, "C")):
            r, ch = CG[c]; L = {0: 4, 4: 4, 8: 6, 14: 2, 16: 4, 20: 4, 24: 6}[b0]
            piano(mix, r, t + b0 * u, L * u, .56)
            for y in ch: piano(mix, y, t + (b0 + min(2, L / 2)) * u, (L - min(2, L / 2)) * u, .36)
    S.append(dict(lab=LAB[i], st=round(t, 3), on=on, d=d, u=u)); t += sum(d) * u
    if i: add(mix, pop(1100), S[i]["st"], .015)
# step 5: both hands, octaves, the tune goes on
st = t; b = 0; on = []; FULL = list(zip(SC, [0,4,7,8,14,16,20,24], [4,3,1,6,2,4,4,6])) + TAIL
add(mix, riser(.5), st - .5, .012)
for n, b, x in FULL:
    for s, v in ((0, .92), (12, .8)): piano(mix, P(n) + s, st + b * UF, x * UF * 1.02, v)
    if x >= 4: piano(mix, P(n) + {"C": 4, "B": 3, "A": 3, "G": 5, "F": 4, "E": 3, "D": 5}[n[0]], st + b * UF, x * UF, .42)
    on.append(round(b * UF, 4))
for b0, c in ((0,"C"),(4,"G"),(8,"C"),(12,"C"),(16,"C"),(20,"G"),(24,"C"),(28,"C"),(32,"F"),(36,"F"),(40,"G"),(44,"G")):
    r, ch = CG[c]; lo = P(r) - 12 if P(r) - 12 >= 33 else P(r)
    piano(mix, lo, st + b0 * UF, 4 * UF, .78); piano(mix, lo + 12, st + b0 * UF, 4 * UF, .6)
    for j, y in enumerate([ch[0], ch[1], ch[0]]): piano(mix, y, st + (b0 + 1 + j) * UF, UF, .5)
    add(mix, kick(), st + b0 * UF, .05)
S.append(dict(lab="both hands, full speed", st=round(st, 3), on=on, d=[x for _, _, x in FULL], u=UF)); END = st + 48 * UF; DUR = round(END + 1.45, 3)
for j, n in enumerate(["C2","G2","C3","G3","C4","E4","G4","C5","E5","G5","C6"]): piano(mix, n, END + j * .012, 1.4, .86)
add(mix, boom(1.3), END, .07); add(mix, sparkle(), END, .012)
mix = reverb(mix, wet=.18, dec=.4)
k = int(S[4]['st'] * SR); mix[k:] *= .72; mix = np.tanh(mix / (4.5 * np.sqrt(np.mean(mix[int(PEEK * SR):k] ** 2))))
finish(mix, DUR, HERE, dict(steps=S, peek=PEEK, end=round(END, 3)))
print("ok", DUR, [s["st"] for s in S], END)
