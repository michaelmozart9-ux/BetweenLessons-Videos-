# Guess the carol played in a MINOR key (all traditional, public domain). 4 rounds, darker each round (slower, lower, more reverb).
# Starts with a 1 s glimpse of round 4 (no answer); every round reveals its answer; ends on C minor (round 4 key) so the loop restarts in minor.
import os, sys, json, random; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
from arr import arrange, end_chord
MIN = {"E": "Eb", "A": "Ab", "B": "Bb"}  # C major -> C natural minor
def minor(mel, sh=0):
    out = []
    for n, b, d in mel:
        pc = n[:-1]; o = int(n[-1]); m = P(MIN.get(pc, pc) + str(o)) + sh; out.append((m, b, d))
    return out
ROUNDS = [  # (answer, melody in C major, chords in C minor, length beats, bpm, texture grade, transpose)
 ("Jingle Bells", [("E4", 0, 1), ("E4", 1, 1), ("E4", 2, 2), ("E4", 4, 1), ("E4", 5, 1), ("E4", 6, 2)], [(0, "Cm")], 8, 168, 3, 12),
 ("We Wish You a\nMerry Christmas", [("G4", 0, 1), ("C5", 1, 1), ("C5", 2, .5), ("D5", 2.5, .5), ("C5", 3, .5), ("B4", 3.5, .5), ("A4", 4, 1), ("A4", 5, 1)], [(0, "Cm"), (4, "Fm")], 6, 150, 4, 0),
 ("Joy to the World", [("C5", 0, 1), ("B4", 1, .75), ("A4", 1.75, .25), ("G4", 2, 1.5), ("F4", 3.5, .5), ("E4", 4, 1), ("D4", 5, 1), ("C4", 6, 2)], [(0, "Cm"), (1, "Gm"), (2, "Cm"), (3.5, "Fm"), (4, "Cm"), (5, "Gm"), (6, "Cm")], 8, 132, 6, 0),
 ("Silent Night", [("G4", 0, 1.5), ("A4", 1.5, .5), ("G4", 2, 1), ("E4", 3, 3)], [(0, "Cm"), (3, "Ab")], 6, 92, 5, -12),
]
POOL = ["Jingle Bells", "Silent Night", "Joy to the World", "We Wish You a\nMerry Christmas", "Deck the Halls", "Hark! The Herald\nAngels Sing", "O Come All\nYe Faithful", "Away in a Manger"]
rng = random.Random(1219)
mix = np.zeros(int(30 * SR), np.float32); notes = []; rounds = []; accents = []; downs = []
def put(ev, t0, bpm, cut=None, v=1.0, sec=-1):
    b = 60 / bpm
    for m, beat, d, vel, h in ev:
        t = t0 + beat * b
        if cut is not None and t >= t0 + cut: continue
        dd = d * b if cut is None else min(d * b, t0 + cut - t + 0.05)
        piano(mix, m, t, dd, min(1, vel * v)); notes.append(dict(m=int(m), t=round(t, 3), d=round(dd, 3), s=sec))
def ev_of(R):
    ans, mel, ch, ln, bpm, g, sh = R
    return [(m + (sh if h == "L" else 0), b, d, v, h) for m, b, d, v, h in arrange(g, minor(mel, sh), ch, ln)]
put(ev_of(ROUNDS[3]), 0.0, ROUNDS[3][4], cut=1.0, sec=-1); add(mix, whoosh(0.45), 0.85, 0.35)
t = 1.15
for i, R in enumerate(ROUNDS):
    ans, mel, ch, ln, bpm, g, sh = R; b = 60 / bpm; ev = ev_of(R)
    put(ev, t, bpm, v=1.0 - i * 0.04, sec=i)
    accents += [round(t + bt * b, 3) for m, bt, d, v, h in ev if h == "R" and bt % 1 < 1e-6]
    downs += [round(t + k * b, 3) for k in range(0, int(ln), 2)]
    en = t + ln * b
    opts = rng.sample([p for p in POOL if p != ans], 3) + [ans]; rng.shuffle(opts)
    hold = 0.55 if i < 3 else 0
    if i < 3: add(mix, ding(), en, 0.18)
    rounds.append(dict(ans=ans, opts=opts, st=round(t, 3), en=round(en, 3), rev=round(en, 3)))
    t = en + hold
end = t
for j, m in enumerate(end_chord("Cm", 31)): piano(mix, m, end + j * 0.012, 1.6, 0.8); notes.append(dict(m=int(m), t=round(end, 3), d=1.4, s=3))
add(mix, boom(1.3), end, 0.12); downs.append(round(end, 3)); accents.append(round(end, 3))
DUR = round(end + 1.5, 3)
mix = reverb(mix, wet=0.26, dec=0.55)
finish(mix, DUR, HERE, dict(notes=notes, rounds=rounds, accents=accents, downs=downs, end=round(end, 3)))
print("ok", DUR, [(r["ans"].replace("\n", " "), r["st"], r["en"]) for r in rounds])
