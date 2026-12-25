# Practice concept test: "Two hands, two rhythms: can you tap this?" 1:1 -> 2:1 -> 3:2 -> 4:3 (Chopin, Fantaisie-Impromptu, 1834).
# Pure physical self-test (tap left hand / right hand on a table). C# minor throughout, ends on C# minor (loops to the peek).
# 1 s sneak peek of level 4 at frame 0, then whoosh to level 1. Each level 4 cycles; plan card in level 4.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
mix = np.zeros(int(30 * SR), np.float32)
LEV = [dict(lab="1 · together", r=1, l=1, cyc=.85, n=4),
       dict(lab="2 · two against one", r=2, l=1, cyc=.85, n=4),
       dict(lab="3 · three against two", r=3, l=2, cyc=.95, n=4),
       dict(lab="4 · four against three", r=4, l=3, cyc=.72, n=5)]
# right-hand / left-hand pitch cycles (C# minor)
RHN = {1: ["G#4", "E4", "C#5", "G#4"], 2: ["C#5", "E5", "G#4", "E5"], 3: ["E5", "D#5", "C#5", "G#4", "C#5", "E5"],
       4: ["G#4", "A4", "G#4", "G4", "G#4", "C#5", "E5", "D#5", "C#5", "D#5", "C#5", "C5", "C#5", "E5", "G#5", "E5", "C#5", "G#4", "A4", "G#4"]}
LHN = {1: ["C#3", "G#2", "C#3", "E3"], 2: ["C#3", "G#2", "E3", "G#2"], 3: ["C#3", "G#3", "E3", "G#3", "C#3", "G#3", "E3", "G#3"],
       4: ["C#2", "G#2", "C#3", "E3", "C#3", "G#2", "C#2", "G#2", "C#3", "E3", "C#3", "G#2", "C#2", "G#2", "C#3"]}
def play(t0, L, cycles=None, tick=True, gain=1.0):
    ev = []; n = cycles or L["n"]; c = L["cyc"]
    for k in range(n):
        for i in range(L["r"]):
            tt = t0 + k * c + i * c / L["r"]; nn = RHN[L["r"]][(k * L["r"] + i) % len(RHN[L["r"]])]
            piano(mix, nn, tt, c / L["r"] * 1.1, .85 * gain); ev.append(dict(t=round(tt - t0, 3), h="R", n=nn))
        for i in range(L["l"]):
            tt = t0 + k * c + i * c / L["l"]; nn = LHN[L["r"]][(k * L["l"] + i) % len(LHN[L["r"]])]
            piano(mix, nn, tt, c / L["l"] * 1.2, .7 * gain); ev.append(dict(t=round(tt - t0, 3), h="L", n=nn))
        if tick: add(mix, click(True), t0 + k * c, .02)
    return ev
PEEK = 1.0
play(0, LEV[3], cycles=2, tick=False)
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .012)
t = PEEK + .05; S = []
for i, L in enumerate(LEV):
    st = t; ev = play(st, L, tick=i < 3); t = st + L["n"] * L["cyc"]
    S.append(dict(**L, st=round(st, 3), ev=ev, len=round(L["n"] * L["cyc"], 3)))
    if i < 3: t += .2
END = t
for n in ["C#2", "C#3", "G#3", "C#4", "E4", "G#4", "C#5"]: piano(mix, n, END, 1.6, .75)
add(mix, boom(), END, .03)
DUR = round(END + 1.4, 3)
mix = reverb(mix, wet=.22, dec=.5)
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, end=round(END, 3)))
print("ok", DUR, [x["st"] for x in S], END)
