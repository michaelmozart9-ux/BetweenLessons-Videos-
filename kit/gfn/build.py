# Guess the carol from FEWER and FEWER notes: 8 -> 6 -> 5 -> 4 -> 3 -> 2 (all traditional / public domain).
# Starts with a 1 s glimpse of round 6 (no answer); every round reveals its answer; round 1 starts in G, ends on G major (loops).
import os, sys, json, random; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
from arr import arrange, end_chord
ROUNDS = [  # (answer, melody, chords, length beats, bpm, texture grade)
 ("Deck the Halls", [("D5", 0, 1.5), ("C5", 1.5, .5), ("B4", 2, 1), ("A4", 3, 1), ("G4", 4, 1), ("A4", 5, 1), ("B4", 6, 1), ("G4", 7, 1)], [(0, "G"), (3, "D"), (4, "G"), (5, "D"), (6, "G")], 8, 144, 3),
 ("Joy to the World", [("D5", 0, 1), ("C#5", 1, .75), ("B4", 1.75, .25), ("A4", 2, 1.5), ("G4", 3.5, .5), ("F#4", 4, 1)], [(0, "D"), (1, "A"), (2, "D"), (3.5, "G"), (4, "D")], 5, 112, 3),
 ("Hark! The Herald\nAngels Sing", [("D4", 0, 1), ("G4", 1, 1), ("G4", 2, 1.5), ("F#4", 3.5, .5), ("G4", 4, 1)], [(0, "G"), (3.5, "D"), (4, "G")], 5, 124, 3),
 ("God Rest Ye Merry\nGentlemen", [("E4", 0, 1), ("E4", 1, 1), ("B4", 2, 1), ("B4", 3, 1)], [(0, "Em")], 4, 132, 3),
 ("O Christmas Tree", [("D4", 0, 1), ("G4", 1, .75), ("G4", 1.75, 1.25)], [(0, "G")], 3, 112, 3),
 ("O Come, All\nYe Faithful", [("G4", 0, 1), ("G4", 1, 2)], [(0, "G")], 3, 104, 3),
]
POOL = ["Jingle Bells", "Silent Night", "Joy to the World", "We Wish You a\nMerry Christmas", "Deck the Halls", "Hark! The Herald\nAngels Sing",
        "O Come, All\nYe Faithful", "Away in a Manger", "God Rest Ye Merry\nGentlemen", "O Christmas Tree", "The First Noel", "Good King\nWenceslas"]
rng = random.Random(1224)
mix = np.zeros(int(30 * SR), np.float32); notes = []; rounds = []; accents = []; downs = []
def put(ev, t0, bpm, cut=None, sec=-1):
    b = 60 / bpm
    for m, beat, d, vel, h in ev:
        t = t0 + beat * b
        if cut is not None and t >= t0 + cut: continue
        dd = d * b if cut is None else min(d * b, t0 + cut - t + 0.05)
        piano(mix, m, t, dd, min(1, vel)); notes.append(dict(m=int(m), t=round(t, 3), d=round(dd, 3), s=sec))
def ev_of(R):
    ans, mel, ch, ln, bpm, g = R
    return arrange(g, mel, ch, ln)
put(ev_of(ROUNDS[5]), 0.0, ROUNDS[5][4], cut=1.0, sec=-1); add(mix, whoosh(0.45), 0.85, 0.008)
t = 1.15
for i, R in enumerate(ROUNDS):
    ans, mel, ch, ln, bpm, g = R; b = 60 / bpm; ev = ev_of(R)
    put(ev, t, bpm, sec=i)
    accents += [round(t + bt * b, 3) for m, bt, d, v, h in ev if h == "R"]
    downs += [round(t, 3)]
    en = t + ln * b
    opts = rng.sample([p for p in POOL if p != ans], 3) + [ans]; rng.shuffle(opts)
    hold = 0.45 if i < 5 else 0
    if i < 5: add(mix, ding(), en, 0.006)
    rounds.append(dict(ans=ans, opts=opts, n=len(mel), st=round(t, 3), en=round(en, 3), rev=round(en, 3)))
    t = en + hold
end = t
for j, m in enumerate(end_chord("G", 31)): piano(mix, m, end + j * 0.012, 1.6, 0.8); notes.append(dict(m=int(m), t=round(end, 3), d=1.4, s=5))
add(mix, boom(1.3), end, 0.02); add(mix, sparkle(), end, 0.005); downs.append(round(end, 3)); accents.append(round(end, 3))
DUR = round(end + 1.5, 3)
mix = reverb(mix, wet=0.2, dec=0.45)
finish(mix, DUR, HERE, dict(notes=notes, rounds=rounds, accents=accents, downs=downs, end=round(end, 3)))
print("ok", DUR, [(r["ans"].replace("\n", " "), r["n"], r["st"], r["en"]) for r in rounds])
