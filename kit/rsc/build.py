# 3D falling notes (f3/): "This rhythm is secretly a chord". Three pitchless clicks tap 4, 5 and 6 times per beat (a 4:5:6 polyrhythm),
# lanes A3 / C#4 / E4. Speed up: 3/3.75/4.5 taps/s -> 10/12.5/15 -> 32/40/48 -> 80/100/120 -> 220/275/330 taps/s.
# Physics: a click repeated f times a second is heard as pitch f Hz; 220:275:330 = 4:5:6 = a just A major triad (A3, C#4, E4).
# Clicks are the SAME noise burst every time (no pitch of their own). Payoff: real piano A major chord. Halving-a-note curiosity mechanism (6.7k).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
rng = np.random.default_rng(7); BURST = (rng.standard_normal(int(.0025 * SR)) * np.exp(-np.arange(int(.0025 * SR)) / SR / .0006)).astype(np.float32)
LANES = [(P("A3"), 4, "1"), (P("C#4"), 5, "2"), (P("E4"), 6, "3")]
PK = 1.2
LV = [(.75, 4.0), (2.5, 3.2), (8.0, 3.2), (20.0, 3.0), (55.0, 3.4)]       # beats per second, seconds
GAIN = [1.0, .8, .6, .5, .42]
notes = []; DURX = 30; mix = np.zeros(int(DURX * SR), np.float32)
def train(t0, d, rate, g, fin=.03, fout=.06):
    n = int(d * rate)
    env = lambda x: min(1, x / fin, (d - x) / fout) if d - x > 0 else 0
    for k in range(n):
        x = k / rate; i = int(round((t0 + x) * SR)); e = env(x)
        if e > 0: mix[i:i + len(BURST)] += BURST * g * e
def lvl(i, t0, d, sec, win=1e9):
    b, _ = LV[i]; d = min(d, win)
    for m, mult, h in LANES:
        rate = b * mult; train(t0, d, rate, GAIN[i])
        if rate <= 60:
            for k in range(int(d * rate)):
                notes.append(dict(m=m, t=round(t0 + k / rate, 4), d=round(min(.09, .45 / rate), 4), rel=round(t0 + k / rate + .05, 4), h=h, v=.7, sec=sec))
        else:
            notes.append(dict(m=m, t=round(t0, 4), d=round(d, 4), rel=round(t0 + d, 4), h=h, v=.7, sec=sec))
lvl(4, 0, PK - .02, "pk")
st = []; t = PK
for i in range(5): st.append(t); lvl(i, t, LV[i][1], f"s{i + 1}"); t += LV[i][1]
E = t; DUR = round(E + 2.0, 3)
chord = [dict(m=P(n), t=round(E + j * .02, 4), d=1.8, rel=DUR, h=h, v=.85, sec="s5") for j, (n, h) in enumerate([("A2", "1"), ("A3", "1"), ("C#4", "2"), ("E4", "3"), ("A4", "1"), ("C#5", "2"), ("E5", "3")])]
notes += chord
pn = render([dict(n) for n in chord], DUR, {"s5": DUR}); L = min(len(mix), len(pn)); mix[:L] += pn[:L] * 8
add(mix, whoosh(.4), PK - .3, .04)
for x in st[1:4]: add(mix, whoosh(.35), x - .25, .015)
add(mix, riser(.9), st[4] - .9, .025); add(mix, boom(), E, .1)
master(reverb(mix, wet=.14, dec=.3), DUR, f"{HERE}/audio.wav", fade=.5)
r = lambda x: round(x, 3)
rates = [f"<b>{LV[i][0] * 6:g}</b> taps/sec" for i in range(5)]
ui = dict(plan=dict(at=r(E + .15), top=720, scale=.62, day='Week 1 · Day 1 · 20 min', piece='Your piece', sub='any grade', chips=['Warm-up', 'Main work'], mins=[5, 10, 5], tempo=40, bpm=48, milestone='One milestone a week'),
  chord=r(E), colors={"1": "#FFD23F", "2": "#4CC3FF", "3": "#FF5FA2"}, hands=False,
  head=[dict(t=0, html="This rhythm is<br>secretly a <b>CHORD</b> 🤯"), dict(t=r(st[0]), html="3 clicks: <b>4</b>, <b>5</b> and <b>6</b><br>taps per beat"), dict(t=r(st[1]), html="Faster…"),
        dict(t=r(st[2]), html="Faster… 😳"), dict(t=r(st[3]), html="Now it <b>hums</b>…"), dict(t=r(st[4]), html="Which <b>chord</b><br>is it? 🤔"), dict(t=r(E), html="<b>A MAJOR</b> 🤯")],
  num=[dict(t=0, html="")] + [dict(t=r(st[i]), html=rates[i], color="#FFFFFF") for i in range(5)] + [dict(t=r(E), html="")],
  line=[dict(t=0, html=""), dict(t=r(st[4] + .3), html="same clicks, just faster"), dict(t=r(E), html="")],
  flash=[[r(PK), .12], [r(st[4]), .12], [r(E), .15]],
  punch=[[0, .05], [r(PK), .05]] + [[r(x), .04 + .02 * i] for i, x in enumerate(st[1:])] + [[r(E), .2]])
json.dump(dict(duration=DUR, fps=30, secs=[], notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
sky = dict(pk=("#3A0640", "#D8264E"), s1=("#0E1A4A", "#2F62C8"), s2=("#123A5A", "#1FA3A8"), s3=("#2E1470", "#8A4BE0"), s4=("#5A1060", "#F0508C"), s5=("#3A0640", "#D8264E"))
cams = dict(pk=[[.4, 3.0, 6.8, 1.6], [.4, 2.9, 6.4, 1.5]], s1=[[.4, 2.6, 5.8, 1.3], [.4, 2.8, 6.2, 1.4]], s2=[[.4, 2.8, 6.2, 1.4], [.4, 3.0, 6.6, 1.5]],
            s3=[[.4, 3.0, 6.6, 1.5], [.4, 3.2, 7.0, 1.6]], s4=[[.4, 3.2, 7.0, 1.6], [.4, 3.4, 7.6, 1.7]], s5=[[.4, 3.4, 7.6, 1.7], [.2, 4.6, 11.4, 2.5]])
ids = ["pk", "s1", "s2", "s3", "s4", "s5"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 5 else DUR, 4), sky=sky[k], cam=cams[k]) for i, k in enumerate(ids)]
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "E", r(E), len(notes))
