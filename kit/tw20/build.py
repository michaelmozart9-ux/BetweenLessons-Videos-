# PROMO 3D falling notes (f3/), New Year's Day: "Only 20 minutes a day for piano?" Problem: no time, so you just noodle.
# Fix with REAL features: pick 20-min sessions; each session = Warm-up / Main work / Run-through; tempo target % + BPM; "too easy" = next session 5% faster.
# The 5/10/5 minute split and the numbers are an EXAMPLE plan (phone card says "Example plan"). The Entertainer (Scott Joplin 1902, public domain), opening.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
def nt(m, t, d, h, sec, v=.7): notes.append(dict(m=int(P(m) if isinstance(m, str) else m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=v, sec=sec))
def seq(lst, t0, q, h, sec, v=.74, sus=.9):
    for n, b, d in lst: nt(n, t0 + b * q, d * q * sus, h, sec, v)
A = [("D4",0,1),("D#4",1,1),("E4",2,2),("C5",4,2),("E4",6,2),("C5",8,2),("E4",10,2),("C5",12,6)]               # bars 1-2 (sixteenths)
B = [("C5",0,1),("D5",1,1),("D#5",2,1),("E5",3,1),("C5",4,1),("D5",5,1),("E5",6,2),("B4",8,1),("D5",9,2),("C5",11,5)]   # bars 3-4: the hard bar
FULL = A + [(n, b + 18, d) for n, b, d in B]
LH = [("C3",4,2),("G3",6,2),("C4",6,2),("E4",6,2),("C3",8,2),("G3",10,2),("C4",10,2),("E4",10,2),("C3",12,2),("G3",14,2),("C4",14,2),("E4",14,2),
      ("C3",18,2),("G3",20,2),("C4",20,2),("E4",20,2),("G2",22,2),("F3",24,2),("G3",24,2),("B3",24,2),("C3",26,2),("E3",28,2),("G3",28,2),("C4",28,2)]
WU = [("C4",0,1),("D4",1,1),("E4",2,1),("F4",3,1),("G4",4,1),("F4",5,1),("E4",6,1),("D4",7,1),("C4",8,2)]
PK = 1.1
seq(FULL, -.3, .09, "1", "pk", .72); seq(LH, -.3, .09, "L", "pk", .5)
notes[:] = [n for n in notes if n["t"] >= 0]
st = []; t = PK
st.append(t); seq(WU, t + .15, .19, "1", "s1", .66); seq(WU, t + 2 * .19 * 0 + .15 + 10 * .19, .14, "1", "s1", .7); t += 3.6       # warm-up: five-finger up/down twice
st.append(t); seq(B, t + .2, .26, "1", "s2", .7); seq(B, t + .2 + 17 * .26, .2, "1", "s2", .72); t += .2 + 17 * .26 + 16 * .2 + .1                                                     # main work: bar 3-4 right hand, slow (40%)
st.append(t); seq(FULL, t + .1, .13, "1", "s3", .74); seq(LH, t + .1, .13, "L", "s3", .52); t += .1 + 34 * .13                # run-through: both hands
st.append(t); seq(B, t + .1, .2, "1", "s4", .74); END = t + .1 + 11 * .2                                                     # too easy -> next session +5%
for n in ("C3", "G3", "C4", "E4", "G4", "C5"): nt(n, END, 1.5, "L" if P(n) < 60 else "1", "s4", .74)
DUR = round(END + 1.6, 3)
ids = ["pk", "s1", "s2", "s3", "s4"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(sts[i + 1] if i + 1 < len(sts) else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s4" else s["end"] + .05) for s in secs})
add(mix, whoosh(.4), PK - .3, .05)
for a in st: add(mix, ding(f=1318.5, d=.8), a, .015)
add(mix, kick(), st[3], .006); add(mix, sparkle(), END, .03); add(mix, boom(1.2), END, .02)
master(reverb(mix, wet=.24, dec=.55), DUR, f"{HERE}/audio.wav", fade=.4)
sky = dict(pk=("#3A2A06", "#E8A20E"), s1=("#0B2A5A", "#3FA9FF"), s2=("#123A1A", "#3FBF5A"), s3=("#3A0640", "#E85AD8"), s4=("#3A2A06", "#E8A20E"))
cams = dict(pk=[[.4, 3.2, 7.2, 1.6], [.3, 3.4, 7.6, 1.7]], s1=[[-.8, 3.0, 6.6, 1.5], [-.6, 3.2, 7.0, 1.6]], s2=[[.6, 3.2, 7.0, 1.6], [.4, 3.0, 6.6, 1.5]],
            s3=[[.2, 3.4, 7.8, 1.7], [.1, 3.2, 7.4, 1.6]], s4=[[.6, 3.2, 7.4, 1.6], [.2, 4.0, 9.4, 2.2]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
ui = dict(chord=r(END + .15), colors={"1": "#FFD23F", "L": "#B48CFF"},
  head=[dict(t=0, html="Only <b>20 minutes</b><br>a day for piano? ⏱️"), dict(t=r(st[0]), html="1 · <b>WARM-UP</b>"), dict(t=r(st[1]), html="2 · <b>MAIN WORK</b><br>the hard bars only"),
        dict(t=r(st[2]), html="3 · <b>RUN-THROUGH</b><br>once, both hands"), dict(t=r(st[3]), html="too easy? next<br>session <b>+5%</b>"), dict(t=r(END), html="")],
  num=[dict(t=0, html="20:00", color="#FFFFFF"), dict(t=r(st[0]), html="20:00", color="#7FD0FF"), dict(t=r(st[1]), html="15:00", color="#7DFF9B"), dict(t=r(st[2]), html="5:00", color="#FF9AF0"),
       dict(t=r(st[3]), html='<span style="font-size:124px">40% → 45%</span>', color="#FFD23F"), dict(t=r(END), html="")],
  line=[dict(t=0, html="The Entertainer (Joplin) 🎩"), dict(t=r(st[0] + .1), html="fingers awake first"), dict(t=r(st[1] + .1), html="right hand · tempo target 40%"),
        dict(t=r(st[2] + .1), html="start to finish, no stopping"), dict(t=r(st[3] + .1), html="= 1 full session ✅"), dict(t=r(END), html="")],
  flash=[[r(a), .08] for a in st] + [[r(END), .12]], punch=[[0, .04]] + [[r(a), .06] for a in st] + [[r(END), .14]],
  plan=dict(at=r(st[1] + .3), out=r(END), top=330, scale=.5, dx=250, day='Week 1 · Day 1 · 20 min', piece='The Entertainer', sub='Scott Joplin', chips=['Right hand', 'Bars 3–4'], mins=[5, 10, 5], tempo=40, bpm=30, milestone='Bars 1–4 hands together'))
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "END", r(END), len(notes))
