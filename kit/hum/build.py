# 3D falling notes (f3/): "Give every human ONE piano key. How long is the piano?" (idea bank #7, review R5 8.5).
# Facts: 8.24 billion people (PRB 2026 World Population Data Sheet); white key ~23.5 mm (octave ~165 mm / 7);
# 8.24e9 x 23.5 mm = 193,640 km; Moon average distance 384,400 km -> 50% = "halfway to the Moon"; Earth circumference 40,075 km -> 4.8x around.
# Ode to Joy (Beethoven 1824, public domain) first line uses only 5 keys C D E F G -> "5 people can play it".
# 1.1 s glimpse (wash of every key) -> 1 person -> 5 people (Ode to Joy) -> 88 people (whole piano) -> 8.24 billion: 1.6 s think A/B/C -> reveal on C chord (loops).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
rng = np.random.default_rng(3)
notes = []
def nt(m, t, d, h, sec, v=.75): notes.append(dict(m=int(m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .05, 4), h=h, v=v, sec=sec))
WH = [m for m in range(36, 85) if (m % 12) in (0, 2, 4, 5, 7, 9, 11)]
PK = 1.1
for i, m in enumerate(WH): nt(m, i * .018, PK - i * .018 - .05, "abcde"[i % 5], "pk", .6)
st = [PK]; t = PK
# s1: 1 person, 1 key: middle C, 4 hits (crotchet 0.5 s) + hold
for k in range(6): nt(60, t + k * .5, .45 if k < 5 else .8, "a", "s1", .7 + .03 * k)
t += 3.6; st.append(t)
# s2: 5 people, one key each -> Ode to Joy line 1 (quarter = .36 s)
ODE = [("E", 1), ("E", 1), ("F", 1), ("G", 1), ("G", 1), ("F", 1), ("E", 1), ("D", 1), ("C", 1), ("C", 1), ("D", 1), ("E", 1), ("E", 1.5), ("D", .5), ("D", 2)]
who = dict(C="a", D="b", E="c", F="d", G="e"); q = .3; b = 0
for n, d in ODE: nt(P(n + "4"), t + b * q, d * q * .92, who[n], "s2", .78); b += d
for m in (48, 55): nt(m, t, 8 * q - .05, "L", "s2", .5); nt(m, t + 8 * q, 8 * q - .05, "L", "s2", .5)
t += b * q + .1; st.append(t)
# s3: 88 people: the whole piano, gliss up, gliss down, big C chord
g = .028
for i, m in enumerate(WH): nt(m, t + i * g, .5, "abcde"[i % 5], "s3", .62)
t2 = t + len(WH) * g + .05
for i, m in enumerate(WH[::-1]): nt(m, t2 + i * g, .5, "abcde"[i % 5], "s3", .62)
t3 = t2 + len(WH) * g + .05
for m in (36, 48, 55, 60, 64, 67, 72, 76, 79, 84): nt(m, t3, 1.2, "L" if m < 60 else "c", "s3", .82)
t = t3 + 1.35; st.append(t)
# s3m: 1 million people: 23.5 km piano, waves of C-E-G over every octave
CEG = [m for m in WH if m % 12 in (0, 4, 7)]
for j in range(3):
    for i, m in enumerate(CEG): nt(m, t + j * 1.05 + i * .045, .4, "abcde"[(i + j) % 5], "s3m", .55 + .08 * j)
t += 3.3; st.append(t)
# s4: 8.24 billion people -> camera flies out, every key ripples, think beat
THINK = 2.1
for k in range(3): pass
for j in range(5):
    for i, m in enumerate(WH): nt(m, t + j * .45 + i * .006, .3, "abcde"[(i + j) % 5], "s4", .35)
t += THINK; REV = t; st.append(t)
for m in (36, 48, 52, 55, 60, 64, 67, 72, 76, 79, 84): nt(m, REV, 1.9, "L" if m < 60 else "c", "s5", .9)
DUR = round(REV + 2.8, 3)
ids = ["pk", "s1", "s2", "s3", "s3m", "s4", "s5"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 6 else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s5" else s["end"] + .06) for s in secs})
add(mix, whoosh(.4), PK - .3, .05)
for x in st[:3]: add(mix, kick(), x, .006)
for k in range(3): add(mix, click(True), st[4] + .3 + k * .6, .07)
add(mix, riser(.9), st[4] + 1.0, .03); add(mix, boom(1.4), REV, .04); add(mix, ding(), REV + .05, .025)
master(reverb(mix, wet=.24, dec=.55), DUR, f"{HERE}/audio.wav", fade=.4)
sky = dict(pk=("#0B1A4A", "#3FA9FF"), s1=("#123A1A", "#3FBF5A"), s2=("#3A2A06", "#E8A20E"), s3=("#3A0640", "#E8264E"), s3m=("#160A3A", "#8A4BE0"), s4=("#05081E", "#2A4AE8"), s5=("#05081E", "#BFD4FF"))
cams = dict(pk=[[0, 4.2, 10.4, 2.4], [0, 4.6, 11.6, 2.6]], s1=[[.0, 2.4, 4.6, 1.2], [.0, 2.8, 5.6, 1.4]], s2=[[-.5, 3.0, 6.6, 1.5], [-.3, 3.3, 7.4, 1.7]],
            s3=[[0, 3.8, 9.4, 2.1], [0, 4.4, 11.0, 2.5]], s3m=[[-2.5, 2.6, 6.0, 1.4], [2.5, 2.6, 6.0, 1.4]], s4=[[0, 5.0, 12.5, 2.8], [0, 9.0, 24.0, 4.0]], s5=[[0, 9.0, 24.0, 4.0], [0, 10.0, 27.0, 4.4]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
ui = dict(chord=r(REV + .25), colors={"a": "#FFD23F", "b": "#7DFF9B", "c": "#7DD8FF", "d": "#FF8AD8", "e": "#FF9A3F", "L": "#B48CFF"},
  head=[dict(t=0, html="Give every human<br><b>1 piano key</b>"), dict(t=r(st[0]), html="<b>1 person</b> = 1 key"), dict(t=r(st[1]), html="<b>5 people</b>, 1 key each"),
        dict(t=r(st[2]), html="<b>88 people</b> = a whole piano"), dict(t=r(st[3]), html="<b>1 million</b> people"), dict(t=r(st[4]), html="<b>8.24 billion</b> keys:<br>how long?"),
        dict(t=r(REV), html="<b>HALFWAY<br>TO THE MOON</b> 🌙")],
  num=[dict(t=0, html='<span style="font-size:124px">8,240,000,000</span>', color="#FFFFFF")] + [dict(t=r(st[i]), html=x, color=c) for i, (x, c) in enumerate([("1", "#FFD23F"), ("5", "#FF9A3F"), ("88", "#FF5A8A"), ("1,000,000", "#C9A0FF")])]
      + [dict(t=r(st[4]), html="A · B · C ?", color="#FFFFFF"), dict(t=r(REV), html="193,640 km", color="#BFD4FF")],
  line=[dict(t=0, html="")] + [dict(t=r(st[0] + .3), html="1.2 m for a real piano (88 keys)"), dict(t=r(st[1] + .3), html="Ode to Joy needs only 5 keys 🤯"), dict(t=r(st[2] + .3), html="one key each, 23.5 mm wide"), dict(t=r(st[3] + .3), html="23.5 km: longer than Manhattan")]
      + [dict(t=r(st[4] + .1), html="A 190 km · B 19,000 km<br>C 190,000 km · comment 👇"), dict(t=r(REV + .3), html="C ✅ 4.8× around the Earth<br>8.24 bn × 23.5 mm")],
  flash=[[r(PK), .1], [r(st[2]), .1], [r(st[2] + 2 * len(WH) * g + .1), .14], [r(REV), .15]],
  punch=[[0, .05], [r(PK), .05], [r(st[1]), .05], [r(st[2]), .08], [r(st[2] + 2 * len(WH) * g + .1), .16], [r(st[3]), .08], [r(st[4]), .1], [r(REV), .22]],
  plan=dict(at=r(st[3] + .3), out=r(st[4]), top=300, scale=.5, dx=240, day='Week 1 · Day 1 · 20 min', piece='Ode to Joy', sub='Beethoven', chips=['Right hand', 'Bars 1–4'], mins=[5, 10, 5], tempo=40, bpm=48, milestone='Bars 1–4 hands together'))
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "REV", r(REV), len(notes))
