# 3D falling notes (f3/): "Who wrote this? #3 is a trap". 3 rounds, same 4 options (A Bach, B Mozart, C Beethoven, D someone else):
# 1 Für Elise (Beethoven) -> 2 Turkish March (Mozart, K.331) -> 3 Minuet in G (BWV Anh. 114): in the Notebook for Anna Magdalena Bach (1725),
# but since the 1970s known to be by Christian Petzold (Wikipedia / IMSLP list it as Pezold). Guess-the-song mechanism (3.4k) + a myth-bust reveal (spc celesta fact).
# ANSWER TIME: each round >= 3 s of music, 1.5 s 3-2-1 think beat with ticks, then the answer. 1.0 s glimpse = round 3's first notes (no answer). Ends G major (loops).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
def nt(n, t, d, h, sec, v=.72): m = P(n); notes.append(dict(m=m, t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=v, sec=sec))
def seq(t0, ev, q, sec, upto=1e9):
    for n, u, d, h in ev:
        if u * q >= upto: continue
        for x in n.split("+"): nt(x, t0 + u * q, d * q * .95, h, sec, .78 if h == "1" else .55)
FE = [(n, i, 1, "1") for i, n in enumerate("E5 D#5 E5 D#5 E5 B4 D5 C5".split())] + [("A4", 8, 3, "1"), ("A2", 8, 1, "L"), ("E3", 9, 1, "L"), ("A3", 10, 1, "L"),
      ("C4", 11, 1, "1"), ("E4", 12, 1, "1"), ("A4", 13, 1, "1"), ("B4", 14, 3, "1"), ("E2", 14, 1, "L"), ("E3", 15, 1, "L"), ("G#3", 16, 1, "L"), ("E4", 17, 1, "1"), ("G#4", 18, 1, "1"), ("B4", 19, 1, "1"), ("C5", 20, 3, "1"), ("A2", 20, 1, "L"), ("E3", 21, 1, "L"), ("A3", 22, 1, "L")]
TM = [(n, i, 1, "1") for i, n in enumerate("B4 A4 G#4 A4".split())] + [("C5", 4, 3, "1"), ("A3+C4+E4", 4, 1.5, "L"), ("A3+C4+E4", 6, 1.5, "L")] \
   + [(n, 8 + i, 1, "1") for i, n in enumerate("D5 C5 B4 C5".split())] + [("E5", 12, 3, "1"), ("A3+C4+E4", 12, 1.5, "L"), ("A3+C4+E4", 14, 1.5, "L")] \
   + [(n, 16 + i, 1, "1") for i, n in enumerate("F5 E5 D#5 E5 B5 A5 G#5 A5 B5 A5 G#5 A5".split())] + [("A3+C4+E4", 16, 1.5, "L"), ("A3+C4+E4", 18, 1.5, "L"), ("A3+C4+E4", 20, 1.5, "L"), ("E3+B3+D4", 22, 1.5, "L"),
      ("C6", 28, 3, "1"), ("A2+A3", 28, 3, "L")]
MG = [("D5", 0, 2, "1"), ("G4", 2, 1, "1"), ("A4", 3, 1, "1"), ("B4", 4, 1, "1"), ("C5", 5, 1, "1"), ("D5", 6, 2, "1"), ("G4", 8, 2, "1"), ("G4", 10, 2, "1"),
      ("E5", 12, 2, "1"), ("C5", 14, 1, "1"), ("D5", 15, 1, "1"), ("E5", 16, 1, "1"), ("F#5", 17, 1, "1"), ("G5", 18, 2, "1"), ("G4", 20, 2, "1"), ("G4", 22, 2, "1"),
      ("G3+B3+D4", 0, 4, "L"), ("A3", 4, 2, "L"), ("B3", 6, 6, "L"), ("C4", 12, 6, "L"), ("B3", 18, 6, "L")]
R = [(FE, .15, 23, "Für Elise"), (TM, .125, 31, "Turkish March"), (MG, .14, 24, "Minuet in G")]
ANS = [("C", "Beethoven ✅"), ("B", "Mozart ✅"), ("D", "Christian Petzold 🤯")]
PK = 1.0
seq(0, MG, .14, "pk", upto=.95)
st = []; t = PK; thinks = []; revs = []
for i, (ev, q, L, _) in enumerate(R):
    st.append(t); seq(t, ev, q, f"s{3 * i + 1}"); t += L * q + .1
    thinks.append(t); st.append(t); t += 1.5
    revs.append(t); st.append(t)
    if i < 2:
        for j, n in enumerate(["A2", "E3", "A3", "C4", "E4"]): nt(n, t + j * .02, 1.1, "L" if j < 3 else "1", f"s{3 * i + 3}", .6)
        t += 1.25
E = revs[2]
for j, n in enumerate(["G2", "D3", "G3", "B3", "D4", "G4", "B4", "D5", "G5"]): nt(n, E + j * .025, 1.6, "L" if j < 4 else "1", "s9", .82)
DUR = round(E + 1.8, 3)
ids = ["pk"] + [f"s{k}" for k in range(1, 10)]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(sts[i + 1] if i + 1 < len(sts) else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s9" else s["end"] + .3) for s in secs})
add(mix, whoosh(.4), PK - .3, .05); add(mix, boom(.8), PK, .015)
for i in range(3):
    for k in range(3): add(mix, click(k == 0), thinks[i] + k * .5, .05)
    add(mix, ding(), revs[i], .025 if i < 2 else .04)
    if i > 0: add(mix, whoosh(.3), st[3 * i] - .2, .015)
add(mix, sparkle(), E, .04); add(mix, boom(), E, .1)
master(reverb(mix, wet=.22, dec=.45), DUR, f"{HERE}/audio.wav", fade=.5)
pal = [("#0B3A5A", "#1FA3C8"), ("#3A2A06", "#E8A20E"), ("#123A1A", "#3FBF5A")]
for i, s in enumerate(secs):
    if s["id"] == "pk": s["sky"] = ("#3A0640", "#E8264E"); s["cam"] = [[.9, 3.0, 7.0, 1.6], [.8, 3.2, 7.6, 1.7]]; continue
    k = (i - 1) // 3; ph = (i - 1) % 3
    s["sky"] = pal[k] if ph == 0 else ("#160A3A", "#4A2AA8") if ph == 1 else (pal[k][0], "#FF5A8A" if k == 2 else "#FFD23F")
    s["cam"] = [[1.0, 3.4, 8.2, 1.9], [1.1, 3.6, 8.8, 2.0]] if ph == 0 else [[1.0, 4.0, 9.8, 2.2], [1.0, 4.3, 10.6, 2.4]] if ph == 1 else [[.9, 3.0, 7.0, 1.6], [.6, 4.2, 10.6, 2.4]]
r = lambda x: round(x, 3)
OPT = "A Bach · B Mozart<br>C Beethoven · D someone else"
head = [dict(t=0, html="Who wrote this?<br><b>#3 is a trap</b> 🪤")]
num = [dict(t=0, html="#3 👀", color="#FF5A8A")]; line = [dict(t=0, html="")]
for i in range(3):
    head += [dict(t=r(st[3 * i]), html=f"Who wrote this? <b>#{i + 1}</b><br>{R[i][3]}" if i < 2 else "Who wrote this? <b>#3</b><br>Minuet in G 🪤"),
             dict(t=r(thinks[i]), html=f"Who wrote <b>#{i + 1}</b>?"), dict(t=r(revs[i]), html=f"<b>{ANS[i][0]}: {ANS[i][1]}</b>")]
    num += [dict(t=r(st[3 * i]), html=f"#{i + 1}", color="#FFD23F")] + [dict(t=r(thinks[i] + k * .5), html=str(3 - k), color="#FFFFFF") for k in range(3)] + [dict(t=r(revs[i]), html="")]
    line += [dict(t=r(st[3 * i] + .2), html=OPT), dict(t=r(thinks[i]), html=OPT), dict(t=r(revs[i]), html="" if i < 2 else "not Bach! · proved in the 1970s")]
ui = dict(plan=dict(at=r(st[6] + 1.0), top=330, scale=.45, day='Week 1 · Day 1 · 20 min', piece='Minuet in G', sub='Petzold', chips=['Bars 1–4', 'Hands separate'], mins=[5, 10, 5], tempo=40, bpm=48, milestone='One milestone a week'),
  chord=r(E), colors={"1": "#FFD23F", "L": "#4CC3FF"}, head=head, num=num, line=line,
  flash=[[r(PK), .12]] + [[r(x), .12] for x in revs[:2]] + [[r(E), .15]],
  punch=[[0, .06], [r(PK), .06]] + [[r(st[3 * i]), .05] for i in range(3)] + [[r(x), .1] for x in revs[:2]] + [[r(E), .22]])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "E", r(E), len(notes), min(n["m"] for n in notes), max(n["m"] for n in notes))
