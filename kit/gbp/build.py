# Concept test: "Guess the BPM: easy -> impossible". 4 public-domain pieces, each played at a real tempo with a metronome; pick A-D.
# Gymnopedie No.1 (Satie) 72 -> Minuet in G (Petzold) 120 -> Turkish March (Mozart) 132 -> Flight of the Bumblebee (Rimsky-Korsakov) 168.
# Sneak peek of level 4 (no answer shown). Product tie: every plan session has a tempo target in % and BPM.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
mix = np.zeros(int(30 * SR), np.float32)
def gym(t0, b, n):
    B = 60 / 72; ev = [(0, ["G2"], 1, .6), (1, ["B3","D4","F#4"], 2, .45), (3, ["D2"], 1, .6), (4, ["A3","C#4","F#4"], 2, .45)]
    for s, ns, d, v in ev:
        if s < n: [piano(mix, x, t0 + s * B, d * B, v) for x in ns]
    for s, x in [(.0, "F#5"), (1, "A5"), (2, "G5"), (3, "F#5"), (4, "C#5")]:
        if s < n: piano(mix, x, t0 + s * B, B * 1.2, .8)
def minuet(t0, b, n):
    B = 60 / 120; mel = [(0,1,"D5"),(1,.5,"G4"),(1.5,.5,"A4"),(2,.5,"B4"),(2.5,.5,"C5"),(3,1,"D5"),(4,1,"G4"),(5,1,"G4")]
    for s, d, x in mel:
        if s < n: piano(mix, x, t0 + s * B, d * B, .85)
    for s, ns in [(0, ["G3","B3"]), (3, ["B3"])]:
        if s < n: [piano(mix, x, t0 + s * B, 3 * B, .55) for x in ns]
def turk(t0, b, n):
    B = 60 / 132; S = B / 4
    mel = ["B4","A4","G#4","A4","C5",None,None,None,"D5","C5","B4","C5","E5",None,None,None,"F5","E5","D#5","E5","B5","A5","G#5","A5","B5","A5","G#5","A5"]
    for k, x in enumerate(mel):
        if x and k * S < n * B: piano(mix, x, t0 + k * S, S * (4 if x in ("C5","E5") else 1.3), .85)
    for k in range(int(n * 2)): [piano(mix, x, t0 + k * B / 2, B / 2, .45) for x in (["A2"] if k % 2 == 0 else ["C4","E4"])]
BEE = ["E6","D#6","D6","C#6","C6","B5","C6","C#6","D6","C#6","C6","B5","A#5","A5","A#5","B5","C6","B5","A#5","A5","G#5","G5","G#5","A5","A#5","A5","G#5","G5","F#5","F5","F#5","G5"]
def bee(t0, b, n):
    B = 60 / 168; S = B / 4
    for k in range(int(n * 4)): piano(mix, BEE[k % len(BEE)], t0 + k * S, S * 1.2, .8)
    for k in range(int(n)): piano(mix, "A2" if k % 2 == 0 else "E3", t0 + k * B, B * .9, .5)
L = [dict(lab="easy", pc="gymnopédie no. 1", who="satie", bpm=72, opts=[72, 120, 160, 200], ans=0, f=gym, n=4),
     dict(lab="medium", pc="minuet in g", who="petzold", bpm=120, opts=[80, 100, 120, 140], ans=2, f=minuet, n=6),
     dict(lab="hard", pc="turkish march", who="mozart", bpm=132, opts=[112, 124, 132, 144], ans=2, f=turk, n=6),
     dict(lab="impossible", pc="flight of the bumblebee", who="rimsky-korsakov", bpm=168, opts=[152, 160, 168, 176], ans=2, f=bee, n=8)]
def clicks(t0, bpm, n, g=.03):
    for k in range(n): add(mix, click(k == 0), t0 + k * 60 / bpm, g)
# sneak peek: 1 s of the bumblebee, no answer
bee(0, 0, 2.8); clicks(0, 168, 3); add(mix, whoosh(.4), .72, .05)
t = 1.0; PEEK = t; S = []
for i, l in enumerate(L):
    st = t; l["f"](st, 0, l["n"]); clicks(st, l["bpm"], l["n"]); play = l["n"] * 60 / l["bpm"]
    rev = st + play
    if i < 3: add(mix, ding(), rev, .05); t = rev + .5
    else:
        for x in ["A1","A2","C4","E4","A4","C5"]: piano(mix, x, rev, 1.6, .9)
        add(mix, boom(), rev, .05); add(mix, ding(), rev, .05); END = rev
    S.append(dict(lab=l["lab"], pc=l["pc"], who=l["who"], bpm=l["bpm"], opts=l["opts"], ans=l["ans"], st=round(st, 3), rev=round(rev, 3)))
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=.2, dec=.45)
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, end=round(END, 3)))
print("ok", DUR, [s["st"] for s in S], END)
