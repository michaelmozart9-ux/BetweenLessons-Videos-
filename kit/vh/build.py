# "How high can you sing?" physical self-test (rch mechanism: test yourself + legend ending). 6 levels: C4 -> G4 -> C5 -> G5 -> C6 -> F6
# (F6 = top note of the Queen of the Night's aria "Der Hoelle Rache", Mozart, The Magic Flute, 1791). Sneak peek of level 6. Ends on F chord (loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
def aah(m, d):                                  # synth "aah": harmonics shaped by vowel formants + gentle vibrato (not a real singer)
    f0 = 440 * 2 ** ((m - 69) / 12); t = T(d); vib = 1 + .007 * np.sin(2 * np.pi * 5.6 * t) * np.clip(t / .35, 0, 1)
    ph = 2 * np.pi * np.cumsum(f0 * vib) / SR; y = np.zeros(len(t))
    for h in range(1, 24):
        f = f0 * h
        if f > 9000: break
        a = sum(g / (1 + ((f - c) / b) ** 2) for c, b, g in [(820, 160, 1), (1200, 180, .6), (2900, 300, .3)]) + (.5 if h == 1 else .02 / h)
        y += a * np.sin(h * ph)
    y /= np.sqrt(np.mean(y ** 2)); env = np.clip(t / .06, 0, 1) * np.clip((d - t) / .12, 0, 1)
    return (y * env).astype(np.float32)
LV = [("C4", "middle C", 262), ("G4", "warming up", 392), ("C5", "the tenor's high C", 523), ("G5", "getting silly", 784), ("C6", "the soprano's high C", 1047), ("F6", "Queen of the Night 👑", 1397)]
RUN = {0: ["E4", "G4"], 1: ["C4", "E4"], 2: ["E4", "G4"], 3: ["C5", "E5"], 4: ["E5", "G5"], 5: ["F5", "A5", "C6"]}
BASS = [["C3", "G3"], ["C3", "E3"], ["C3", "G3"], ["C3", "E3"], ["C3", "G3"], ["F2", "C3", "A3"]]
mix = np.zeros(int(30 * SR), np.float32); notes = []; S = []
def pn(n, t, d, v): piano(mix, n, t, d, v); notes.append(dict(m=P(n), t=round(t, 3), d=round(d, 3)))
for k, n in enumerate(["F5", "A5", "C6", "F6"]): pn(n, k * .11, .15 if k < 3 else .6, .85)     # sneak peek
pn("F2", 0, .9, .7); add(mix, aah(89, .58), .33, .005); add(mix, whoosh(.4), .72, .006)
t = 1.05; PEEK = t
for i, (n, lab, hz) in enumerate(LV):
    st = t; dt = .13; r = RUN[i]
    for b in BASS[i]: pn(b, st, 1.7 if i < 5 else 2.6, .5)
    for k, x in enumerate(r): pn(x, st + k * dt, dt, .6 + .03 * i)
    s0 = st + len(r) * dt; hold = 1.5 if i < 5 else 1.9
    pn(n, s0, hold, .72 + .03 * i); add(mix, aah(P(n), hold), s0 + .03, .0045); add(mix, kick(), s0, .006)
    S.append(dict(n=n, lab=lab, hz=hz, m=P(n), st=round(st, 3), s0=round(s0, 3), hold=hold)); t = s0 + hold + .28
    if i < 5: add(mix, whoosh(.25), t - .2, .004)
    else: t = s0 + hold
END = t
for k, x in enumerate(["F1", "F2", "C3", "F3", "A3", "C4", "F4", "A4", "C5", "F5", "F6"]):
    if P(x) >= 33: pn(x, END + k * .012, 1.4, .8)
add(mix, boom(1.3), END, .015); add(mix, sparkle(), END, .004)
DUR = round(END + 1.4, 3); mix = reverb(mix, wet=.22, dec=.5)
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, notes=notes, end=round(END, 3), downs=[S[5]["s0"], S[5]["s0"] + .6, S[5]["s0"] + 1.2, round(END, 3)], accents=[s["s0"] for s in S]))
print("ok", DUR, END)
