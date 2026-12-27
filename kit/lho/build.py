# PRACTICE concept test: "Guess the piece from ONLY the left hand". 3 rounds easy -> hard, each: left hand alone (>=3 s)
# -> 1.5 s ticking think beat -> answer + right hand joins. 1 s glimpse of round 3 (left hand only, no answer). Ends C# minor = first note (loops).
# Public domain: Satie Gymnopedie No. 1 (1888), Beethoven Fur Elise (WoO 59, c.1810), Beethoven Moonlight Sonata mvt 1 (1801).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
mix = np.zeros(int(30 * SR), np.float32); notes = []; rounds = []; accents = []; downs = []; ticks = []
def n(m, t, d, v, s, h): piano(mix, m, t, d, v); notes.append(dict(m=P(m), t=round(t, 3), d=round(d, 3), s=s, h=h))
# --- left hands (list of (note, start, dur)) and right-hand reveals
GB = 0.5
def gym_lh(t0, bars, s):
    for b in range(bars):
        bt = t0 + b * 3 * GB
        if b % 2 == 0: n("G2", bt, 3 * GB, .62, s, "L"); [n(x, bt + GB, 2 * GB, .42, s, "L") for x in ("B3", "D4", "F#4")]
        else: n("D2", bt, 3 * GB, .62, s, "L"); [n(x, bt + GB, 2 * GB, .42, s, "L") for x in ("A3", "C#4", "F#4")]
def gym_rev(t0, s):
    gym_lh(t0, 1, s); n("D2", t0 + 3 * GB, 0.45, .6, s, "L")
    for x, b in (("F#5", 1), ("A5", 2), ("G5", 3)): n(x, t0 + b * GB, (GB * 1.2 if b < 3 else 0.4), .8, s, "R")
FS = 0.17
FE_LH = [["A2", "E3", "A3"], ["E2", "E3", "G#3"], ["A2", "E3", "A3"]]
def fe_lh(t0, s, k=3):
    for i, g in enumerate(FE_LH[:k]):
        for j, x in enumerate(g): n(x, t0 + (i * 6 + j) * FS, FS * 2.5, .62, s, "L")
def fe_rev(t0, s):
    for j, x in enumerate(["E5", "D#5", "E5", "D#5", "E5", "B4", "D5", "C5"]): n(x, t0 + j * FS, FS * 1.1, .78, s, "R")
    t = t0 + 8 * FS
    for j, x in enumerate(["A2", "E3", "A3"]): n(x, t + j * FS, FS * 2.5, .62, s, "L")
    n("A4", t, FS * 3, .8, s, "R")
ME = 0.142
def ml_lh(t0, bars, s, cut=None):
    for b, (lo) in enumerate(["C#2", "B1"][:bars]):
        d = (12 * ME if cut is None else min(12 * ME, cut)) * (1 if s != 2 or bars > 1 else 0.85); n(lo, t0 + b * 12 * ME, d, .7, s, "L"); n(lo[:-1] + str(int(lo[-1]) + 1), t0 + b * 12 * ME, d, .6, s, "L")
def ml_rh(t0, s):
    for k in range(4):
        for i, x in enumerate(("G#3", "C#4", "E4")): n(x, t0 + (k * 3 + i) * ME, ME * 2.2, .5 + (.08 if i == 0 else 0), s, "R")
# (answer, play-left(t0,s), length, reveal(t0,s))
R = [("Gymnopédie No. 1\n(Satie)", lambda t, s: gym_lh(t, 2, s), 3.15, gym_rev),
     ("Für Elise\n(Beethoven)", lambda t, s: fe_lh(t, s), 3.15, fe_rev),
     ("Moonlight Sonata\n(Beethoven)", lambda t, s: ml_lh(t, 2, s), 3.42, lambda t, s: (ml_lh(t, 1, s), ml_rh(t, s)))]
REV, THINK, GAP = 1.85, 1.5, 0.0
ml_lh(0.0, 1, -1, cut=1.0); add(mix, whoosh(0.45), 0.85, 0.008)
t = 1.15
for i, (ans, lh, L, rev) in enumerate(R):
    lh(t, i); downs.append(round(t, 3)); accents.append(round(t, 3))
    en = t + L; th = en + THINK; k = 0; tt = en + 0.12
    while tt < th - 0.05: add(mix, click(k % 4 == 0), tt, 0.006); ticks.append(round(tt, 3)); tt += 0.25; k += 1
    add(mix, ding(1318.5, 0.8), th, 0.01)
    rev(th, i); downs.append(round(th, 3)); accents.append(round(th, 3))
    rounds.append(dict(ans=ans, st=round(t, 3), en=round(en, 3), th=round(th, 3), rv=round(th + REV, 3)))
    t = th + REV + (GAP if i < 2 else 0)
end = t
for j, x in enumerate(["C#2", "C#3", "G#3", "C#4", "E4", "G#4"]): piano(mix, x, end + j * 0.02, 1.5, 0.75); notes.append(dict(m=P(x), t=round(end, 3), d=1.3, s=2, h="R"))
add(mix, boom(1.3), end, 0.02); add(mix, sparkle(), end, 0.005); downs.append(round(end, 3)); accents.append(round(end, 3))
DUR = round(end + 1.4, 3)
mix = reverb(mix, wet=0.22, dec=0.5)
finish(mix, DUR, HERE, dict(notes=notes, rounds=rounds, accents=accents, downs=downs, ticks=ticks, end=round(end, 3)))
print("ok total", DUR, "| rounds", [round(r["en"] - r["st"], 2) for r in rounds], "| think", THINK, "| reveal", REV)
