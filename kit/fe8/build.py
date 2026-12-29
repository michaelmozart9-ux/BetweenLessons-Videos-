# PROMO 3D falling notes (f3/): "Why can you only play the FIRST bars of Für Elise?" Problem: you always restart at bar 1, so the middle part never gets practised.
# Fix shown on screen with real product features: each session = Warm-up / Main work / Run-through, a tempo target %, "too easy" = next session 5% faster.
# The 47 attempts / bar counts are an ILLUSTRATION (labelled). Für Elise (Beethoven WoO 59, public domain). Plan card = EXAMPLE plan.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
def nt(m, t, d, h, sec, v=.7): notes.append(dict(m=int(P(m) if isinstance(m, str) else m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=v, sec=sec))
MEL = [("E5",0,1),("D#5",1,1),("E5",2,1),("D#5",3,1),("E5",4,1),("B4",5,1),("D5",6,1),("C5",7,1),("A4",8,3),("C4",11,1),("E4",12,1),("A4",13,1),
       ("B4",14,3),("E4",17,1),("G#4",18,1),("B4",19,1),("C5",20,3),("E4",23,1)]
LH = [(8, ["A2", "E3", "A3"]), (14, ["E2", "E3", "G#3"]), (20, ["A2", "E3", "A3"])]
MID = [("B4",0,1),("C5",1,1),("D5",2,1),("E5",3,3),("G4",6,1),("F5",7,1),("E5",8,1),("D5",9,3),("F4",12,1),("E5",13,1),("D5",14,1),("C5",15,3),("E4",18,1),("D5",19,1),("C5",20,1),("B4",21,3)]
MLH = [(3, ["C3", "G3", "C4"]), (9, ["G2", "G3", "B3"]), (15, ["A2", "E3", "A3"]), (21, ["E2", "E3", "G#3"])]
def opening(t0, q, sec, upto=24, v=.72):
    for n, b, d in MEL:
        if b < upto: nt(n, t0 + b * q, d * q * .95, "1", sec, v)
    for b, tri in LH:
        if b < upto:
            for j, n in enumerate(tri):
                if b + j < upto: nt(n, t0 + (b + j) * q, (6 - j) * q * .9, "L", sec, .5)
    return t0 + upto * q
def middle(t0, q, sec, upto=24, v=.7):
    for n, b, d in MID:
        if b < upto: nt(n, t0 + b * q, d * q * .95, "1", sec, v)
    for b, tri in MLH:
        if b < upto:
            for j, n in enumerate(tri): nt(n, t0 + (b + j) * q, (6 - j) * q * .9, "L", sec, .5)
    return t0 + upto * q
PK = 1.0
opening(0, .125, "pk", upto=8)
st = [PK]; t = PK
# s1 attempt 1: the opening, then the middle part breaks (red wrong note) -> stop
t = opening(t, .16, "s1")
for n, b in (("B4", 0), ("C5", 1), ("D5", 2)): nt(n, t + b * .16, .15, "1", "s1", .68)
CR = t + 3 * .16 + .05
for n in ("F5", "F#5", "E5"): nt(n, CR, .55, "X", "s1", .9)
for n in ("C3", "C#3"): nt(n, CR, .55, "X", "s1", .7)
t = CR + .8; st.append(t)
# s2 back to bar 1, again and again (counter 2 -> 47)
S2 = t
for k in range(3): t = opening(t, .105, "s2", upto=14) + .12
st.append(t)
# s3 think beat (1.5 s): A play it more / B start where it breaks
THINK = 1.6; t += THINK; st.append(t)
# s4 the fix: main work = the middle part, slow (tempo target 40%)
t = middle(t, .21, "s4") + .1; st.append(t)
# s5 too easy -> next session 5% faster ... later sessions: same part at speed, ends A minor (loops to E5)
t = middle(t, .13, "s5"); END = t
for n in ("A2", "E3", "A3", "C4", "E4", "A4"): nt(n, END, 1.5, "L" if P(n) < 57 else "1", "s5", .78)
DUR = round(END + 1.6, 3)
ids = ["pk", "s1", "s2", "s3", "s4", "s5"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 5 else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s5" else s["end"] + .06) for s in secs})
add(mix, whoosh(.4), PK - .3, .04); add(mix, buzz(), CR + .02, .05); add(mix, scratch(.5), S2 - .45, .05)
for k in range(3): add(mix, click(True), st[2] + .15 + k * .5, .06)
add(mix, ding(), st[3], .02); add(mix, kick(), st[4], .006); add(mix, boom(1.2), END, .03)
master(reverb(mix, wet=.24, dec=.55), DUR, f"{HERE}/audio.wav", fade=.4)
sky = dict(pk=("#0B2A5A", "#3FA9FF"), s1=("#0B2A5A", "#3FA9FF"), s2=("#3A0640", "#E8264E"), s3=("#160A3A", "#4A2AA8"), s4=("#123A1A", "#3FBF5A"), s5=("#3A2A06", "#E8A20E"))
cams = dict(pk=[[.6, 3.0, 6.8, 1.5], [.5, 3.2, 7.4, 1.6]], s1=[[.8, 3.2, 7.2, 1.6], [.6, 3.0, 6.6, 1.5]], s2=[[1.4, 2.8, 6.2, 1.4], [1.0, 3.0, 6.8, 1.5]],
            s3=[[0, 4.0, 9.8, 2.2], [0, 4.2, 10.2, 2.3]], s4=[[-1.6, 3.4, 7.8, 1.7], [-1.2, 3.2, 7.4, 1.6]], s5=[[.4, 3.2, 7.4, 1.6], [.2, 4.0, 9.6, 2.2]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
cnt = [dict(t=r(S2 + k * (st[2] - S2) / 46), html=f'<span style="font-size:124px">Attempt {k + 2}</span>', color="#FF8AA8") for k in range(46)]
ui = dict(chord=r(END + .1), noglove=["X"], colors={"1": "#FFD23F", "L": "#B48CFF", "X": "#FF3B3B"},
  head=[dict(t=0, html="Why can you only<br>play the <b>start</b>?"), dict(t=r(st[0]), html="Für Elise:<br>you know <b>this</b> bit"), dict(t=r(CR), html="then <b>THIS</b> bit 💥"),
        dict(t=r(S2), html="so… back to <b>bar 1</b>"), dict(t=r(st[2]), html="the fix?"), dict(t=r(st[3]), html="<b>B</b>: start where<br>it breaks ✅"), dict(t=r(st[4]), html="too easy? next<br>session <b>+5%</b>"), dict(t=r(END), html="")],
  num=[dict(t=0, html="")] + [dict(t=r(st[0]), html='<span style="font-size:124px">Attempt 1</span>', color="#FFFFFF")] + cnt + [dict(t=r(st[2] + .15 + k * .5), html=str(3 - k), color="#FFFFFF") for k in range(3)]
      + [dict(t=r(st[3]), html="40%", color="#7DFF9B"), dict(t=r(st[4]), html='<span style="font-size:124px">45% → 50%</span>', color="#FFD23F"), dict(t=r(END), html="")],
  line=[dict(t=0, html="")] + [dict(t=r(S2 + .2), html="Illustration: start played 47×<br>the middle part: 0×"),
        dict(t=r(st[2]), html="A: play it more<br>B: start where it breaks 👇"), dict(t=r(st[3] + .2), html="Between Lessons · main work:<br>the part that breaks, slow"), dict(t=r(st[4] + .2), html="tempo target every session"), dict(t=r(END), html="")],
  flash=[[r(PK), .08], [r(CR), .15], [r(st[3]), .1], [r(END), .12]],
  punch=[[0, .04], [r(PK), .04], [r(CR), .2], [r(S2), .05], [r(st[3]), .08], [r(st[4]), .06], [r(END), .16]],
  plan=dict(at=r(st[3] + .3), out=r(END), top=330, scale=.5, dx=250, day='Week 1 · Day 3 · 20 min', piece='Für Elise', sub='Beethoven', chips=['Main work: the middle part', 'Right hand'], mins=[5, 10, 5], tempo=40, bpm=24, milestone='Middle part hands together'))
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "CR", r(CR), "END", r(END), len(notes))
