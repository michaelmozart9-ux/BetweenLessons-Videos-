# Concept test (Practice): "Tap these finger numbers. Which song is it?" Right-hand five-finger position, viewer taps 1-5 on a table.
# Each round: taps only (no pitch) -> reveal: the same finger numbers played on the piano. Jingle Bells -> Ode to Joy -> In the Hall of the Mountain King.
# Fingerings are real: Jingle/Ode = C position (C D E F G), Mountain King = B C# D E F# position (4 = E# then E, 2 = C# then C).
# 1 s sneak peek of round 3 (taps only, no answer). Ends on B minor chord; the peek has a low B underneath (loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
C5 = ["C4", "D4", "E4", "F4", "G4"]
# notes: (finger, start in units, length in units, note)
def seq(fs, lens, notes):
    out, p = [], 0
    for f, l, n in zip(fs, lens, notes): out.append((f, p, l, n)); p += l
    return out, p
c = lambda fs: [C5[f - 1] for f in fs]
JB = [3,3,3, 3,3,3, 3,5,1,2, 3]; OD = [3,3,4,5, 5,4,3,2]
MK = [1,2,3,4,5,3,5, 4,2,4, 4,2,4]
R = [dict(name="Jingle Bells 🔔", seq=seq(JB, [1,1,2, 1,1,2, 1,1,1.5,.5, 2], c(JB)), rows=[[0,1,2,3,4,5],[6,7,8,9,10]], u=.24, ru=.18, pos=C5,
          bass=[(0,"C3",["G3","C4"]),(4,"C3",["G3","C4"]),(8,"C3",["G3","C4"])]),
     dict(name="Ode to Joy", seq=seq(OD, [1]*8, c(OD)), rows=[[0,1,2,3],[4,5,6,7]], u=.25, ru=.205, pos=C5,
          bass=[(0,"C3",["G3","C4"]),(4,"G2",["G3","B3"])]),
     dict(name="In the Hall of the\nMountain King 👹", seq=seq(MK, [1,1,1,1,1,1,2, 1,1,2, 1,1,2], ["B3","C#4","D4","E4","F#4","D4","F#4","F4","C#4","F4","E4","C4","E4"]),
          rows=[[0,1,2,3,4,5,6],[7,8,9,10,11,12]], u=.15, ru=.135, pos=["B3","C#4","D4","E4","F#4"],
          bass=[(0,"B1",["B2","F#3"]),(2,"F#2",["B2","F#3"]),(4,"B1",["B2","F#3"]),(6,"F#2",["B2","F#3"]),(8,"B1",["C#3","F3"]),(10,"F2",["C#3","F3"]),(12,"C2",["C3","E3"]),(14,"E2",["C3","E3"])])]
mix = np.zeros(int(30 * SR), np.float32); S = []
def tap(tt, s=1.0): add(mix, click(True), tt, .05 * s); add(mix, kick(), tt, .035 * s)
# sneak peek
pk = []; k = 0
for f, p, l, n in R[2]["seq"][0]:
    if p * .12 < .86: tap(p * .12, 1.0); pk.append([round(p * .12, 3), f])
piano(mix, "B1", 0, .95, .8); piano(mix, "B2", 0, .95, .5); add(mix, whoosh(.35), .72, .015)
t = 1.0; PEEK = t
for i, r in enumerate(R):
    ns, tot = r["seq"]; st = t; u = r["u"]; root = ["C3", "C3", "B2"][i]
    piano(mix, root, st, .5, .45); lead = .55
    for q in (0, .275): add(mix, click(False), st + q, .03)
    ts = []
    for f, p, l, n in ns: tap(st + lead + p * u); ts.append([round(st + lead + p * u, 3), f])
    piano(mix, root, st + lead, tot * u, .3)
    rv = st + lead + tot * u + (.0 if i == 2 else .1); ru = r["ru"]; rs = []
    for f, p, l, n in ns:
        piano(mix, n, rv + p * ru, l * ru * 1.3, .92); rs.append([round(rv + p * ru, 3), f, n])
        up = n[:-1] + str(int(n[-1]) + 1); piano(mix, up, rv + p * ru, l * ru * 1.3, .5 + .12 * i)
    for p, b, ch in r["bass"]:
        piano(mix, b, rv + p * ru, 1.0 * ru * (4 if i < 2 else 1), .62)
        for x in ch: piano(mix, x, rv + (p + 1) * ru, ru * (2.6 if i < 2 else .9), .4)
    t = rv + tot * ru
    if i < 2:
        t += .12
    S.append(dict(name=r["name"], st=round(st, 3), t0=round(st + lead, 3), rv=round(rv, 3), taps=ts, rev=rs, rows=r["rows"], fs=[x[0] for x in ns], pos=r["pos"]))
END = t
for k, x in enumerate(["B1","F#2","B2","D3","F#3","B3","D4","F#4","B4"]): piano(mix, x, END + k * .02, 1.6, .85)
add(mix, boom(), END, .05)
DUR = round(END + 1.4, 3)
mix = reverb(mix, wet=.2, dec=.45)
finish(mix, DUR, HERE, dict(rounds=S, peek=PEEK, peekTaps=pk, end=round(END, 3)))
print("ok", DUR, END, [(s["st"], s["rv"]) for s in S])
