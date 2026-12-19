# Concept test (Practice): "Clap along: Carol of the Bells". Leontovych's Shchedryk (1916, public domain, no lyrics), G minor, 3/4.
# 4 clap lines, each harder AND faster (120 -> 140 -> 160 -> 184 bpm). Sneak peek: 1 s of line 4. Ends on G minor chord (loops to the peek).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
from scipy.signal import butter, lfilter
def clap():
    rng = np.random.default_rng(5); t = T(0.16); nz = rng.standard_normal(len(t))
    b, a = butter(2, [900 / (SR / 2), 3200 / (SR / 2)], "band"); nz = lfilter(b, a, nz)
    env = np.zeros_like(t)
    for o in (0, .009, .019): env += np.where(t >= o, np.exp(-(t - o) * 140), 0) * (t >= o)
    env += np.where(t >= .026, np.exp(-(t - .026) * 32), 0)
    return (nz * env).astype(np.float32)
CL = clap(); CL /= np.max(np.abs(CL))
mix = np.zeros(int(30 * SR), np.float32)
# clap lines: list of bars, each bar = list of [beats, kind]
q, e, s = [1, "q"], [.5, "8"], [.25, "16"]
LV = [dict(lab="easy", bpm=120, bars=[[q, q, q], [q, q, q]]),
      dict(lab="medium", bpm=140, bars=[[q, e, e, q], [q, e, e, q]]),
      dict(lab="hard", bpm=160, bars=[[e] * 6, [q, e, e, q]]),
      dict(lab="impossible", bpm=184, bars=[[s, s, s, s, e, e, q], [e, e, s, s, s, s, q]] * 2)]
def carol(t0, B, nbars, lvl, peek=False):
    for b in range(nbars):
        st = t0 + b * 3 * B
        for o, d, n in [(0, 1, "Bb4"), (1, .5, "A4"), (1.5, .5, "Bb4"), (2, 1, "G4")]: piano(mix, n, st + o * B, d * B * .95, .62)
        piano(mix, "G2" if b % 2 == 0 else "D2", st, 3 * B, .5)
        if lvl >= 2:
            for o, d, n in [(0, 1, "D5"), (1, .5, "C5"), (1.5, .5, "D5"), (2, 1, "Bb4")]: piano(mix, n, st + o * B, d * B * .95, .5)
        if lvl >= 3:
            piano(mix, ["G3", "F3", "Eb3", "D3"][b % 4], st, 3 * B, .45)
def claps(t0, B, bars, g=.30):
    on = []; t = t0
    for bar in bars:
        for d, k in bar: add(mix, CL, t, g); on.append(round(t, 3)); t += d * B
    return on
def clicks(t0, B, nbeats):
    for k in range(nbeats): add(mix, click(k % 3 == 0), t0 + k * B, .05)
# sneak peek: 1.0 s of level 4
B4 = 60 / LV[3]["bpm"]; carol(0, B4, 2, 3); claps(0, B4, LV[3]["bars"][:2]); PEEK = 1.0
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .05)
t = PEEK + .05; S = []
for i, L in enumerate(LV):
    B = 60 / L["bpm"]; nb = len(L["bars"]); st = t
    carol(st, B, nb, i); on = claps(st, B, L["bars"]); clicks(st, B, nb * 3)
    t = st + nb * 3 * B
    S.append(dict(lab=L["lab"], bpm=L["bpm"], st=round(st, 3), end=round(t, 3), beat=B, bars=L["bars"], on=[round(o - st, 3) for o in on]))
    if i < 3: t += .12
END = t
for n in ["G1", "G2", "D3", "G3", "Bb3", "D4", "G4", "Bb4"]: piano(mix, n, END, 1.6, .8)
add(mix, CL, END, .3)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=.2, dec=.45)
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, end=round(END, 3)))
print("ok", DUR, [x["st"] for x in S], END)
