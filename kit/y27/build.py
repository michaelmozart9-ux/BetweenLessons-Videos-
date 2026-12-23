# Practice SALES/concept (D9, review 23 Dec): "Tap along with one finger. Your level = your 2027 piece."
# 4 levels, each a famous public-domain piece's melody rhythm, faster each time: Gymnopedie No.1 (Satie 1888) -> Canon in D (Pachelbel)
# -> Eine kleine Nachtmusik (Mozart 1787) -> Turkish March (Mozart, Rondo alla Turca, 1783). One tap = one melody note.
# 1 s sneak peek of level 4. Ends on A minor chord (the peek starts in A minor -> loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
mix = np.zeros(int(30 * SR), np.float32)
# (note, beats)
GY = [("F#5",1),("A5",1),("G5",1),("F#5",1),("C#5",1),("B4",1),("C#5",1),("D5",1),("A4",2)]
CA = [("F#5",1),("E5",1),("D5",1),("C#5",1),("B4",1),("A4",1),("B4",1),("C#5",1)]
EK = [("G5",1),(None,.5),("D5",.5),("G5",1),(None,.5),("D5",.5),("G5",.5),("D5",.5),("G5",.5),("B5",.5),("D6",1)]
TM = [("B4",.5),("A4",.5),("G#4",.5),("A4",.5),("C5",1),(None,1),("D5",.5),("C5",.5),("B4",.5),("C5",.5),("E5",1),(None,1),
      ("F5",.5),("E5",.5),("D#5",.5),("E5",.5),("B5",.5),("A5",.5),("G#5",.5),("A5",.5),("B5",.5),("A5",.5),("G#5",.5),("A5",.5),("C6",1)]
LV = [dict(name="Gymnopédie No. 1", who="Satie", slug="gymnopedie", lab="easy", mel=GY, beat=.36,
           acc=[(0,"G2",["B3","D4","F#4"]),(3,"D2",["A3","C#4","F#4"]),(6,"G2",["B3","D4","F#4"])]),
      dict(name="Canon in D", who="Pachelbel", slug="canon-in-d", lab="medium", mel=CA, beat=.34,
           acc=[(k, b, []) for k, b in enumerate(["D3","A2","B2","F#2","G2","D2","G2","A2"])]),
      dict(name="Eine kleine Nachtmusik", who="Mozart", slug=None, lab="hard", mel=EK, beat=.3,
           acc=[(0,"G2",["B3","D4"]),(2,"G2",["B3","D4"]),(4,"G2",["B3","D4"]),(5,"G2",["D4","G4"])]),
      dict(name="Turkish March", who="Mozart", slug="turkish-march", lab="impossible", mel=TM, beat=.3,
           acc=[(b, n, ch) for b, (n, ch) in enumerate([("A2",["C4","E4"]),("A2",["C4","E4"]),("A2",["C4","E4"]),("A2",["C4","E4"]),
                ("A2",["C4","E4"]),("A2",["C4","E4"]),("E2",["B3","E4"]),("A2",["C4","E4"]),("A2",["C4","E4"]),("E2",["B3","E4"])])])]
TAP = np.zeros(1); 
def tapsnd(tt, g=1.0): add(mix, click(True), tt, .045 * g); add(mix, kick(150, 60, .12), tt, .03 * g)
def play(L, t0, notes, upto=99):
    B = L["beat"]; p = 0; taps = []
    for n, d in L["mel"]:
        if p * B >= upto: break
        if n: piano(mix, n, t0 + p * B, d * B * 1.2, .85); tapsnd(t0 + p * B); taps.append(round(p * B, 3)); notes.append(dict(m=P(n), t=round(t0 + p * B, 3), d=round(d * B, 3)))
        p += d
    for b, bass, ch in L["acc"]:
        if b * B >= upto: continue
        piano(mix, bass, t0 + b * B, B * 2.5, .55)
        for x in ch: piano(mix, x, t0 + (b + (1 if L is LV[0] else .5)) * B, B * 1.6, .32)
    return taps, p * B
# sneak peek: 1 s of level 4
pn = []; ptaps, _ = play(LV[3], 0, pn, upto=.92); add(mix, whoosh(.35), .72, .05); PEEK = 1.0
mix[int(.97 * SR):] *= 0
t = PEEK; S = []
for i, L in enumerate(LV):
    st = t; ns = []; add(mix, click(False), st, .03); lead = .25
    taps, ln = play(L, st + lead, ns)
    if i == 3: add(mix, riser(.8), st - .2, .02)
    t = st + lead + ln + (.12 if i < 3 else 0)
    S.append(dict(name=L["name"], who=L["who"], slug=L["slug"], lab=L["lab"], st=round(st, 3), t0=round(st + lead, 3), taps=taps, notes=ns, len=round(ln, 3)))
END = t
for k, x in enumerate(["A1","A2","E3","A3","C4","E4","A4","C5","E5","A5"]): piano(mix, x, END + k * .015, 1.6, .85)
add(mix, boom(), END, .05)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=.2, dec=.45)
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, peekTaps=ptaps, peekNotes=pn, end=round(END, 3)))
print("ok", DUR, [(s["st"], s["len"]) for s in S], END)
