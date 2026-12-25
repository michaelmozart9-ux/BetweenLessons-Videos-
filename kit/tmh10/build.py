# 3D falling notes (f3/): Turkish March (Mozart K.331, 1783). "Can 10 hands play one piano?" 1 hand -> 2 -> 4 -> hands 5..10 pile in one by one. Every hand = its own colour.
# Own layered arrangement over bars 1-4 (A minor). Ends on A minor (loops).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
PK = 1.2
MEL = [("B4",0,1),("A4",1,1),("G#4",2,1),("A4",3,1),("C5",4,4),("D5",8,1),("C5",9,1),("B4",10,1),("C5",11,1),("E5",12,4),("F5",16,1),("E5",17,1),("D#5",18,1),("E5",19,1),
       ("B5",20,1),("A5",21,1),("G#5",22,1),("A5",23,1),("B5",24,1),("A5",25,1),("G#5",26,1),("A5",27,1),("C6",28,4)]
def H(k):
    """one hand's part over 32 sixteenths: (midi, beat, dur, vel)"""
    if k == 1: return [(P(n), b, d, .84) for n, b, d in MEL]
    if k == 2: return [(P("A2" if b % 8 == 4 else "E2"), b, 1.7, .62) for b in range(4, 32, 4)]
    if k == 3: return [(P(n) - 12, b, d, .56) for n, b, d in MEL]
    if k == 4: return [(P(x), b, 1.3, .44) for b in range(6, 32, 4) for x in ("C4", "E4")]
    if k == 5: return [(P(["A3", "C4", "E4", "A4"][b % 4]), b, .8, .4) for b in range(0, 32)]
    if k == 6: return [(P(x), b, 1.2, .46) for b in range(0, 32, 4) for x in ("E5", "A5")]
    if k == 7: return [(P(["A5", "E5", "C5", "A4"][b % 4]), b, .8, .4) for b in range(0, 32)]
    if k == 8: return [(P(["A2", "C3", "E3", "A3", "C4", "E4", "A4", "C5"][b % 8]), b, .8, .44) for b in range(0, 32)]
    if k == 9: return [(P(x), b, 1.2, .42) for b in range(2, 32, 4) for x in ("C5", "E5")]
    if k == 10: return [(P(["C6", "A5"][b % 2]), b / 2, .45, .36) for b in range(0, 64)]
notes = []
def put(k, t0, q, sec, b0=0, b1=99, win=1e9):
    for m, b, d, v in H(k):
        if b0 <= b < b1 and (b - b0) * q < win: notes.append(dict(m=m, t=round(t0 + (b - b0) * q, 4), d=round(min(d, b1 - b) * q * .88, 4), rel=round(t0 + (b - b0 + d) * q + .04, 4), h=str(k), v=v, sec=sec))
Q = [.112, .112, .108, .106, .104]
for k in range(1, 11): put(k, 0, Q[4], "pk", 16, 32, PK - .05)
t = PK; st = [t]
put(1, t, Q[0], "s1"); t += 32 * Q[0]; st.append(t)
for k in (1, 2): put(k, t, Q[1], "s2")
t += 32 * Q[1]; st.append(t)
for k in (1, 2, 3, 4): put(k, t, Q[2], "s3")
t += 32 * Q[2]; st.append(t)
IN = {5: 0, 6: 5, 7: 10, 8: 15, 9: 20, 10: 25}; join = {}
for k in range(1, 11): put(k, t, Q[3], "s4", 0, 99) if k < 5 else [notes.append(dict(m=m, t=round(t + b * Q[3], 4), d=round(d * Q[3] * .88, 4), rel=round(t + (b + d) * Q[3] + .04, 4), h=str(k), v=v, sec="s4")) for m, b, d, v in H(k) if b >= IN[k]]
for k in IN: join[k] = t + IN[k] * Q[3]
t += 32 * Q[3]; st.append(t)
for k in range(1, 11): put(k, t, Q[4], "s5")
t += 32 * Q[4]; E = t; DUR = round(E + 1.9, 3)
CH = [36, 40, 45, 48, 52, 57, 60, 64, 69, 72, 76, 81, 84]
for j, m in enumerate(CH): notes.append(dict(m=m, t=round(E + j * .022, 4), d=1.7, rel=DUR, h=str(j % 10 + 1), v=.86, sec="s5"))
ids = ["pk", "s1", "s2", "s3", "s4", "s5"]; sts = [0] + st[:5]
sky = dict(pk=("#3A0640", "#D8264E"), s1=("#0E1A4A", "#2F62C8"), s2=("#123A5A", "#1FA3A8"), s3=("#2E1470", "#8A4BE0"), s4=("#5A1060", "#F0508C"), s5=("#3A0640", "#D8264E"))
cams = dict(pk=[[0, 5.0, 12.8, 2.8], [0, 4.7, 12.3, 2.7]], s1=[[1.4, 3.2, 7.0, 1.7], [1.2, 3.7, 8.2, 2.0]], s2=[[.3, 4.5, 11.6, 2.5], [0, 4.7, 12.2, 2.6]],
            s3=[[-.3, 4.6, 12.0, 2.6], [.2, 4.7, 12.4, 2.7]], s4=[[0, 4.6, 12.2, 2.7], [0, 5.0, 12.9, 2.8]], s5=[[.4, 4.5, 12.4, 2.7], [-.2, 5.2, 13.2, 2.9]])
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 5 else DUR, 4), sky=sky[k], cam=cams[k]) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s5" else s["end"] + .08) for s in secs})
add(mix, whoosh(.4), PK - .3, .05); add(mix, boom(.8), PK, .02)
for x in st[1:3]: add(mix, whoosh(.35), x - .25, .02); add(mix, boom(.8), x, .03)
for k in join: add(mix, boom(.6), join[k], .035); add(mix, pop(500 + 90 * k), join[k], .05)
add(mix, riser(.9), st[4] - .9, .03); add(mix, boom(), st[4], .08)
for b in range(4, 32, 4): add(mix, kick(), st[3] + b * Q[3], .05); add(mix, kick(), st[4] + b * Q[4], .08)
add(mix, boom(), E, .12)
master(reverb(mix, wet=.18, dec=.32), DUR, f"{HERE}/audio.wav", fade=.5)
r = lambda x: round(x, 3); C = ["#FFD23F", "#4CC3FF", "#FF5FA2", "#7DFF9B", "#FF9A3C", "#C38BFF", "#4DF0E0", "#FF6464", "#FFFFFF", "#B6F03C"]
hd = lambda n: f"{n} hand" + ("s" if n > 1 else "")
ui = dict(plan=dict(at=r(E+.15), top=720, scale=.62, day='Week 1 · Day 1 · 20 min', piece='Turkish March', sub='Mozart', chips=['Bars 1–4','Right hand'], mins=[5,10,5], tempo=40, bpm=53, milestone='Bars 1–4 even at 50%'), chord=r(E), colors={str(i + 1): c for i, c in enumerate(C)},
  head=[dict(t=0, html="Can <b>10 hands</b> play<br>1 piano?"), dict(t=r(st[0]), html="Turkish March"), dict(t=r(st[3]), html="Keep adding hands..."), dict(t=r(st[4]), html="<b>ALL 10</b> 🤯"), dict(t=r(E), html="")],
  num=[dict(t=0, html="")] + [dict(t=r(st[i]), html=hd(n), color=C[n - 1]) for i, n in enumerate((1, 2, 4))] + [dict(t=r(join[k]), html=hd(k), color=C[k - 1]) for k in join] + [dict(t=r(st[4]), html="")],
  line=[dict(t=0, html="")],
  flash=[[r(PK), .5]] + [[r(x), .22] for x in st[1:4]] + [[r(st[4]), .55], [r(E), .5]],
  punch=[[0, .08], [r(PK), .06]] + [[r(x), .07] for x in st[1:4]] + [[r(join[k]), .07 + .008 * k] for k in join] + [[r(st[4]), .18], [r(E), .22]] + [[r(st[4] + b * Q[4]), .045] for b in range(4, 32, 4)])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False); print("DUR", DUR, [r(x) for x in st], r(E), len(notes), min(n["m"] for n in notes), max(n["m"] for n in notes))
