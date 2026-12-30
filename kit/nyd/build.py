# PROMO 3D falling notes (f3/), New Year's Eve: "Resolution: piano in 2027. Tomorrow is Day 1. What do you play?"
# Problem: no plan -> random notes. Fix with REAL features: day-by-day sessions (Warm-up / Main work / Run-through), pick 20-min sessions,
# tempo target % + BPM, hands separate, "too easy" = next session 5% faster, one milestone a week. Plan card = EXAMPLE plan (labelled).
# Gymnopedie No. 1 (Satie 1888, public domain): LH G2 + B3 D4 F#4 / D2 + A3 C#4 F#4; melody (bar 5) - F#5 A5 | G5 F#5 C#5 | B4 C#5 D5 | A4 | F#4.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
def nt(m, t, d, h, sec, v=.7): notes.append(dict(m=int(P(m) if isinstance(m, str) else m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .05, 4), h=h, v=v, sec=sec))
LHB = [("G2", ["B3", "D4", "F#4"]), ("D2", ["A3", "C#4", "F#4"])]
def lh(t0, q, bars, sec, v=.55):
    for b in range(bars):
        bass, ch = LHB[b % 2]; t = t0 + b * 3 * q; nt(bass, t, 3 * q * .95, "L", sec, v + .05)
        for n in ch: nt(n, t + q, 2 * q * .95, "L", sec, v - .08)
    return t0 + bars * 3 * q
MEL = [(None, 0), ("F#5", 1), ("A5", 2), ("G5", 3), ("F#5", 4), ("C#5", 5), ("B4", 6), ("C#5", 7), ("D5", 8), ("A4", 9), ("F#4", 12)]
def mel(t0, q, sec, v=.75):
    for n, b in MEL:
        if n: nt(n, t0 + b * q, (3 if b >= 9 else 1) * q * .95, "1", sec, v)
PK = 1.1
mel(-.25 * 3 + .1, .25, "pk"); lh(-.25 * 3 + .1, .25, 2, "pk")
st = [PK]; t = PK
# s1: no plan: random notes (red), stop
import random; random.seed(4)
RND = ["C4", "E5", "G#3", "D5", "F4", "B3", "A#4", "C5", "F#3", "D#5", "G4", "C#4"]
for i, n in enumerate(RND): nt(n, t + .3 + i * .2 + random.random() * .05, .18, "X", "s1", .62)
CR = t + .3 + len(RND) * .2
t = CR + .9; st.append(t)
# s2: think beat A / B
THINK = 1.6; t += THINK; st.append(t)
# s3: B: Day 1 = left hand only, slow
S3 = t; t = lh(t, .42, 4, "s3") + .05; st.append(t)
# s4: too easy -> +5% ... both hands, melody bars 5-9
S4 = t; mel(t, .36, "s4"); t = lh(t, .36, 5, "s4"); END = t
for n in ("D2", "A3", "D4", "F#4", "A4", "D5"): nt(n, END, 1.5, "L" if P(n) < 60 else "1", "s4", .72)
DUR = round(END + 1.7, 3)
ids = ["pk", "s1", "s2", "s3", "s4"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 4 else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes if n["t"] >= 0], DUR, {s["id"]: (DUR if s["id"] == "s4" else s["end"] + .06) for s in secs})
add(mix, whoosh(.4), PK - .3, .05); add(mix, buzz(), CR, .05)
for k in range(3): add(mix, click(True), st[1] + .1 + k * .5, .07)
add(mix, ding(), st[2], .02); add(mix, kick(), S4, .006); add(mix, sparkle(), END, .03); add(mix, boom(1.2), END, .02)
master(reverb(mix, wet=.28, dec=.6), DUR, f"{HERE}/audio.wav", fade=.4)
notes = [n for n in notes if n["t"] >= 0]
sky = dict(pk=("#0B1A4A", "#3FA9FF"), s1=("#3A0640", "#E8264E"), s2=("#160A3A", "#4A2AA8"), s3=("#123A1A", "#3FBF5A"), s4=("#3A2A06", "#E8A20E"))
cams = dict(pk=[[.5, 3.2, 7.4, 1.6], [.4, 3.4, 7.8, 1.7]], s1=[[0, 3.4, 8.0, 1.8], [.3, 3.0, 7.0, 1.6]], s2=[[0, 4.0, 9.8, 2.2], [0, 4.2, 10.2, 2.3]],
            s3=[[-1.6, 3.2, 7.2, 1.6], [-1.2, 3.0, 6.8, 1.5]], s4=[[.6, 3.2, 7.4, 1.6], [.2, 4.0, 9.4, 2.2]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
ui = dict(chord=r(END + .15), noglove=["X"], colors={"1": "#FFD23F", "L": "#B48CFF", "X": "#FF3B3B"},
  head=[dict(t=0, html="Piano in <b>2027</b>?<br>Tomorrow is Day 1"), dict(t=r(st[0]), html="1 Jan: what do<br>you <b>play</b>? 🤔"), dict(t=r(CR), html="random notes 😬"),
        dict(t=r(st[1]), html="what helps?"), dict(t=r(S3), html="<b>B</b>: today's plan ✅<br>left hand, slow"), dict(t=r(S4), html="too easy? next<br>session <b>+5%</b>"), dict(t=r(END), html="")],
  num=[dict(t=0, html="🎆", color="#FFFFFF"), dict(t=r(st[0]), html="Day 1", color="#FFFFFF"), dict(t=r(CR), html="")]
      + [dict(t=r(st[1] + .1 + k * .5), html=str(3 - k), color="#FFFFFF") for k in range(3)]
      + [dict(t=r(S3), html="40%", color="#7DFF9B"), dict(t=r(S4), html='<span style="font-size:124px">45% → 50%</span>', color="#FFD23F"), dict(t=r(END), html="")],
  line=[dict(t=0, html="Gymnopédie No. 1 (Satie)"), dict(t=r(st[0] + .3), html="no plan = no idea where to start"),
        dict(t=r(st[1]), html="A: 10 random tutorials<br>B: one plan for today 👇"), dict(t=r(S3 + .2), html="20 min: warm-up · main work<br>· run-through"), dict(t=r(S4 + .2), html="one milestone a week · 6 weeks"), dict(t=r(END), html="")],
  flash=[[r(PK), .08], [r(CR), .12], [r(S3), .1], [r(END), .12]],
  punch=[[0, .04], [r(PK), .04], [r(CR), .15], [r(S3), .08], [r(S4), .06], [r(END), .14]],
  plan=dict(at=r(S3 + .3), out=r(END), top=330, scale=.5, dx=250, day='Week 1 · Day 1 · 20 min', piece='Gymnopédie No. 1', sub='Satie', chips=['Left hand', 'Bars 1–4'], mins=[5, 10, 5], tempo=40, bpm=29, milestone='Bars 1–8 hands together'))
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "END", r(END), len(notes))
