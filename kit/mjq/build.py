# "Guess the piece... in MAJOR": 3 famous MINOR pieces flipped to their parallel major (b3, b6, b7 raised), easy -> hard.
# Each round: major version -> 1.5 s ticking think beat -> answer + the real (minor) version. 1 s glimpse of round 3 in major (no answer).
# All public domain: Beethoven Symphony 5 (1808), Grieg Hall of the Mountain King (1875), Bach (attr.) Toccata & Fugue in D minor BWV 565.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
from arr import end_chord
def u(seq, unit):  # (note, start units, len units) -> (midi, sec, sec)
    return [(P(n), s * unit, d * unit) for n, s, d in seq]
FIFTH = u([("G4",0,.9),("G4",1,.9),("G4",2,.9),("Eb4",3,4.6),("F4",8,.9),("F4",9,.9),("F4",10,.9),("D4",11,5)], 0.18)
MK = u([("B3",0,1),("C#4",1,1),("D4",2,1),("E4",3,1),("F#4",4,1),("D4",5,1),("F#4",6,2),("F4",8,1),("C#4",9,1),("F4",10,2),("E4",12,1),("C4",13,1),("E4",14,2.4)], 0.19)
TOC = [(P(n), s, d) for n, s, d in [("A5",0,.1),("G5",.1,.1),("A5",.2,1.3),("G5",1.7,.11),("F5",1.81,.11),("E5",1.92,.11),("D5",2.03,.11),("C#5",2.14,.5),("D5",2.7,1.15)]]
def major(mel, tonic):
    t = P(tonic + "4") % 12; up = {(t + 3) % 12, (t + 8) % 12, (t + 10) % 12}
    return [(m + 1 if m % 12 in up else m, s, d) for m, s, d in mel]
# (answer, minor melody, tonic, length s, lh mode)
R = [("Beethoven's 5th", FIFTH, "C", 3.1, "oct2"), ("In the Hall of\nthe Mountain King", MK, "B", 3.24, "pizz"), ("Toccata in D minor\n(Bach)", TOC, "D", 3.95, "oct")]
REV, THINK, GAP = 1.9, 1.5, 0.1
mix = np.zeros(int(30 * SR), np.float32); notes = []; rounds = []; accents = []; downs = []; ticks = []
def play(mel, t0, mode, tonic, cut=None, sec=-1, v=0.78):
    for m, s, d in mel:
        if cut is not None and s >= cut: continue
        dd = d if cut is None else min(d, cut - s + 0.05); t = t0 + s
        hs = [m] + ([m - 12, m - 24] if mode == "oct2" else [m - 12] if mode == "oct" else [])
        for j, h in enumerate(hs): piano(mix, h, t, dd, v - 0.12 * j); notes.append(dict(m=int(h), t=round(t, 3), d=round(dd, 3), s=sec))
    if mode == "pizz":  # soft bass on the beats (tonic / fifth)
        b = P(tonic + "2"); k = 0
        while k * 0.38 < (cut if cut is not None else mel[-1][1] + mel[-1][2]) - 0.05:
            m = b if k % 2 == 0 else b + 7; piano(mix, m, t0 + k * 0.38, 0.2, 0.5); notes.append(dict(m=m, t=round(t0 + k * 0.38, 3), d=0.2, s=sec)); k += 1
ans3, mel3, ton3, L3, md3 = R[2]
play(major(mel3, ton3), 0.0, md3, ton3, cut=1.0); add(mix, whoosh(0.45), 0.85, 0.008)
t = 1.15
for i, (ans, mel, ton, L, md) in enumerate(R):
    play(major(mel, ton), t, md, ton, sec=i)
    accents += [round(t + s, 3) for m, s, d in mel if d >= 0.3]; downs.append(round(t, 3))
    en = t + L; th = en + THINK; k = 0; tt = en + 0.12
    while tt < th - 0.05: add(mix, click(k % 4 == 0), tt, 0.006); ticks.append(round(tt, 3)); tt += 0.25; k += 1
    add(mix, ding(1318.5, 0.8), th, 0.01)
    play(mel, th, md, ton, cut=REV - 0.15, sec=i, v=0.8); downs.append(round(th, 3))
    rounds.append(dict(ans=ans, st=round(t, 3), en=round(en, 3), th=round(th, 3), rv=round(th + REV, 3)))
    t = th + REV + (GAP if i < 2 else 0)
end = t
for j, m in enumerate(end_chord("Dm", 31)): piano(mix, m, end + j * 0.012, 1.6, 0.8); notes.append(dict(m=int(m), t=round(end, 3), d=1.4, s=2))
add(mix, boom(1.3), end, 0.02); add(mix, sparkle(), end, 0.005); downs.append(round(end, 3)); accents.append(round(end, 3))
DUR = round(end + 1.4, 3)
mix = reverb(mix, wet=0.2, dec=0.45)
finish(mix, DUR, HERE, dict(notes=notes, rounds=rounds, accents=accents, downs=downs, ticks=ticks, end=round(end, 3)))
print("ok total", DUR, "| rounds", [round(r["en"] - r["st"], 2) for r in rounds], "| think", THINK, "| reveal", REV)
