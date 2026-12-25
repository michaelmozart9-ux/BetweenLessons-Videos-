# 3D falling notes (f3/): Canon in D (Pachelbel, d. 1706). Hook: "how do 8 boring notes become THIS?" The ground bass (8 notes) repeats 28 times in the piece (Wikipedia, "Pachelbel's Canon").
# Voices enter late with the same tune = a real canon. 5 passes of the bass, climax = the fast variation; the bass never changes. Ends on D (loops).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
U = 0.44; LOOP = 8 * U; PK = 1.25
BASS = ["D3", "A2", "B2", "F#2", "G2", "D2", "G2", "A2"]
V1 = [(n, i, 1) for i, n in enumerate(["F#5", "E5", "D5", "C#5", "B4", "A4", "B4", "C#5"])]
V2 = [(n, i, 1) for i, n in enumerate(["D5", "C#5", "B4", "A4", "G4", "F#4", "G4", "E4"])]
V3 = [(n, i / 2, .5) for i, n in enumerate("D5 F#5 A5 G5 F#5 D5 F#5 E5 D5 B4 D5 A5 G5 B5 A5 G5".split())]
def run(s):
    out, b = [], 0.0
    for tok in s.split():
        n, L = (tok[:-1], 2) if tok.endswith("_") else (tok, 1); out.append((n, b, L / 8)); b += L / 8
    assert abs(b - 8) < 1e-6, b; return out
V4 = run("A5_ F#5 G5 A5_ F#5 G5  A5 A4 B4 C#5 D5 E5 F#5 G5  F#5_ D5 E5 F#5_ F#4 G4  A4 B4 A4 G4 A4 F#4 G4 A4 "
         "G4_ B4 A4 G4_ F#4 E4  F#4 E4 D4 E4 F#4 G4 A4 B4  G4_ B4 A4 B4_ C#5 D5  A4 B4 C#5 D5 E5 F#5 G5 A5")
notes, secs = [], []
def voice(t0, v, h, sec, vel, o=0, win=1e9):
    for n, b, d in v:
        if b * U < win: notes.append(dict(m=P(n) + o, t=round(t0 + b * U, 4), d=round(d * U * .92, 4), rel=round(t0 + (b + d) * U + .12, 4), h=h, v=vel, sec=sec))
def bass(t0, sec, vel, win=1e9): voice(t0, [(n, i, 1) for i, n in enumerate(BASS)], "B", sec, vel, 0, win)
def full(t0, sec, win=1e9): bass(t0, sec, .72, win); voice(t0, V4, "1", sec, .74, 0, win); voice(t0, V1, "2", sec, .5, 0, win); voice(t0, V2, "3", sec, .46, 0, win)
full(0, "pk", PK - .05)
st = [PK + i * LOOP for i in range(6)]
bass(st[0], "s1", .74)
bass(st[1], "s2", .62); voice(st[1], V1, "1", "s2", .76)
bass(st[2], "s3", .62); voice(st[2], V2, "1", "s3", .66); voice(st[2], V1, "2", "s3", .66)
bass(st[3], "s4", .66); voice(st[3], V3, "1", "s4", .76); voice(st[3], V2, "2", "s4", .5); voice(st[3], V1, "3", "s4", .5)
full(st[4], "s5")
E = st[5]; DUR = round(E + 1.9, 3)
for j, (n, h) in enumerate([("D2", "B"), ("A2", "B"), ("D3", "B"), ("F#4", "3"), ("A4", "3"), ("D5", "2"), ("F#5", "2"), ("A5", "1"), ("D5", "1")]):
    notes.append(dict(m=P(n), t=round(E + j * .035, 4), d=1.7, rel=DUR, h=h, v=.82, sec="s5"))
sky = dict(pk=("#2A0E5C", "#D8488F"), s1=("#0C1230", "#24407A"), s2=("#111A52", "#2F6FC4"), s3=("#2A1266", "#7B4BD8"), s4=("#4A1068", "#E0508A"), s5=("#3A0640", "#D8264E"))
cams = dict(pk=[[.2, 4.7, 12.4, 2.7], [0, 4.4, 11.8, 2.6]], s1=[[-1.5, 2.8, 6.4, 1.4], [-1.2, 3.3, 7.6, 1.7]], s2=[[-.3, 4.5, 11.4, 2.5], [0, 4.7, 12.0, 2.6]],
            s3=[[.3, 4.7, 12.2, 2.6], [.0, 4.5, 11.8, 2.6]], s4=[[-.3, 4.6, 12.2, 2.7], [.2, 4.5, 11.9, 2.6]], s5=[[.4, 4.4, 11.8, 2.6], [0, 5.0, 12.8, 2.8]])
ends = [0] + st[:5]; ids = ["pk", "s1", "s2", "s3", "s4", "s5"]
for i, k in enumerate(ids): secs.append(dict(id=k, start=round(ends[i], 4), end=round(st[i] if i < 5 else DUR, 4), sky=sky[k], cam=cams[k]))
notes = [n for n in notes]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s5" else s["end"] + .12) for s in secs})
add(mix, whoosh(.4), PK - .3, .05); add(mix, boom(.9), PK, .03)
for i in (1, 2, 3): add(mix, whoosh(.35), st[i] - .25, .02)
add(mix, riser(1.0), st[4] - 1.0, .025); add(mix, boom(), st[4], .07)
for b in range(0, 8, 1): add(mix, kick(), st[4] + b * U, .06)
for b in range(0, 8, 2): add(mix, kick(), st[3] + b * U, .035)
add(mix, boom(), E, .10)
master(reverb(mix, wet=.24, dec=.42), DUR, f"{HERE}/audio.wav", fade=.5)
r = lambda x: round(x, 3)
num = [dict(t=0, html="")] + [dict(t=r(st[0] + i * U), html=str(i + 1), color="#5BC8FF") for i in range(8)] + [dict(t=r(st[1]), html="")]
ui = dict(plan=dict(at=r(E+.15), top=720, scale=.62, day='Week 1 · Day 1 · 20 min', piece='Canon in D', sub='Pachelbel', chips=['The 8 bass notes','Left hand'], mins=[5,10,5], tempo=40, bpm=32, milestone='Left hand steady at 50%'), chord=r(E), colors={"B": "#4CC3FF", "1": "#FFD23F", "2": "#FF5FA2", "3": "#7DFF9B"},
  head=[dict(t=0, html="How do 8 boring<br>notes become <b>THIS?</b>"), dict(t=r(PK), html="Canon in D<br><b>only 8 notes</b> 😴"), dict(t=r(st[1]), html="Now add<br><b>one tune</b>"),
        dict(t=r(st[2]), html="Pink copies yellow,<br><b>just late</b> 😳"), dict(t=r(st[3]), html="Green copies pink.<br><b>3 at once</b>"), dict(t=r(st[4]), html="Blue is STILL playing<br><b>the same 8 notes</b> 🤯"), dict(t=r(E), html="")],
  num=num, line=[dict(t=0, html="")],
  flash=[[r(PK), .5], [r(st[1]), .2], [r(st[2]), .2], [r(st[3]), .25], [r(st[4]), .55], [r(E), .5]],
  punch=[[0, .06], [r(PK), .08], [r(st[1]), .05], [r(st[2]), .06], [r(st[3]), .08], [r(st[4]), .16], [r(E), .2]] + [[r(st[4] + b * U), .035] for b in range(1, 8)])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False); print("DUR", DUR, st, len(notes))
