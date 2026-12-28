# 3D falling notes (f3/): Moonlight Sonata (Beethoven, Sonata Op. 27 No. 2, 1801, public domain): Grade 1 -> Grade 4 -> Grade 8.
# Grade 1 vs Grade 8 mechanism (Carol G1 vs G8 3.6k, Beethoven 5th G1 vs G8 3.0k). Own arrangements:
# G1 = 1st movement opening, right-hand triplets + single bass notes, slower. G4 = same opening at full tempo + bass octaves + the G# melody on top.
# G8 = the 3rd movement (Presto agitato) rising C# minor arpeggios + sforzando chords over bass octaves. 1.0 s glimpse of G8, ends C# minor (loops).
# PACING: levels 6.5 / 4.3 / 6.2 s, no quiz (self-assessment "which grade are you?") so no think beat.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
def nt(n, t, d, h, sec, v=.7): m = P(n) if isinstance(n, str) else n; notes.append(dict(m=m, t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=v, sec=sec))
TRI = [("C#2", ["G#3", "C#4", "E4"]), ("B1", ["G#3", "C#4", "E4"]), ("A1", ["A3", "C#4", "E4"]), ("F#1", ["A3", "D4", "F#4"])]
def g1(t0, sec):            # bars 1-3: 12 triplet 8ths a bar (bar 3 split A / F#), single bass notes an octave up (keyboard C2..C6)
    q = .19; t = t0
    for b in range(3):
        groups = [TRI[0]] * 4 if b == 0 else [TRI[1]] * 4 if b == 1 else [TRI[2]] * 2 + [TRI[3]] * 2
        bass = {0: "C#3", 1: "B2", 2: "A2"}[b]; nt(bass, t, 12 * q * (.5 if b == 2 else 1) - .03, "L", sec, .6)
        if b == 2: nt("F#2", t + 6 * q, 6 * q - .03, "L", sec, .6)
        for g, (_, tri) in enumerate(groups):
            for k, n in enumerate(tri): nt(n, t + (g * 3 + k) * q, q * 1.4, "1", sec, .55)
        t += 12 * q
    return t
def g4(t0, sec):            # bars 1-2 at tempo, octave bass, melody G#4 (dotted 8th + 16th) on top
    q = .165; t = t0
    for b in range(2):
        lo, tri = TRI[b]; nt(lo.replace("1", "2"), t, 12 * q - .03, "L", sec, .66); nt(lo.replace("2", "3").replace("1", "2") if "2" in lo else lo.replace("1", "3"), t, 12 * q - .03, "L", sec, .6)
        for g in range(4):
            for k, n in enumerate(tri): nt(n, t + (g * 3 + k) * q, q * 1.4, "L2", sec, .5)
        t += 12 * q
    for n, u, d in [("G#4", 9, 2.25), ("G#4", 11.25, .75), ("G#4", 12, 7.5), ("G#4", 20.25 - .0, .75 * 2), ("A4", 21.75, .75), ("G#4", 22.5, 1.5)]:
        nt(n, t0 + u * q, d * q, "1", sec, .82)
    return t
ARP = [("C#2", "C#3", ["C#3", "E3", "G#3", "C#4", "E4", "G#4", "C#5", "E5", "G#5"], ["C#5", "E5", "G#5"]),
       ("C2", "C3", ["C3", "D#3", "F#3", "G#3", "C4", "D#4", "F#4", "G#4", "C5"], ["C5", "D#5", "F#5", "G#5"]),
       ("C#2", "C#3", ["C#3", "E3", "G#3", "C#4", "E4", "G#4", "C#5", "E5", "G#5"], ["C#5", "E5", "G#5"]),
       ("F#2", "F#3", ["A3", "C#4", "F#4", "A4", "C#5", "F#5", "A5"], ["C#5", "F#5", "A5"]),
       ("G#2", "G#3", ["G#3", "C4", "D#4", "F#4", "G#4", "C5", "D#5", "F#5", "G#5"], ["C5", "D#5", "F#5", "G#5"])]
def g8(t0, sec, upto=99):   # 3rd movement: 16ths (.094 s) rising, two sforzando 8th chords, bass octaves in 8ths
    s = .094; t = t0
    for i, (b1, b2, arp, ch) in enumerate(ARP):
        if i >= upto: break
        n16 = len(arp) + 4 + (1 if len(arp) < 9 else 0)
        for k in range(0, n16, 2): nt(b1, t + k * s, s * 1.7, "L", sec, .7); nt(b2, t + k * s, s * 1.7, "L", sec, .62)
        for k, n in enumerate(arp): nt(n, t + (k + 1) * s, s * 1.3, "1", sec, .64 + .02 * k)
        a = t + (len(arp) + 1) * s
        for j in range(2):
            for n in ch: nt(n, a + j * 2 * s, s * 1.6, "1", sec, .95)
        t += (len(arp) + 5) * s
    return t
PK = 1.0
g8(0, "pk", upto=1)
st = [PK]; t = g1(PK, "s1") + .25; st.append(t); t = g4(t, "s2") + .2; st.append(t); E = g8(t, "s3") + .02
DUR = round(E + 1.6, 3)
for j, n in enumerate(["C#2", "C#3", "G#3", "C#4", "E4", "G#4", "C#5", "E5", "G#5"]): nt(n, E + j * .02, 1.5, "L" if j < 3 else "1", "s3", .9)
ids = ["pk", "s1", "s2", "s3"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 3 else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s3" else s["end"] + .06) for s in secs})
add(mix, whoosh(.4), PK - .3, .05); add(mix, boom(.8), PK, .015)
add(mix, whoosh(.35), st[1] - .25, .02); add(mix, riser(.9), st[2] - .9, .03); add(mix, boom(), st[2], .07); add(mix, boom(), E, .11)
master(reverb(mix, wet=.26, dec=.55), DUR, f"{HERE}/audio.wav", fade=.5)
sky = dict(pk=("#3A0640", "#E8264E"), s1=("#0B1A4A", "#5A8BE0"), s2=("#1A0B4A", "#8A4BE0"), s3=("#3A0640", "#E8264E"))
cams = dict(pk=[[.9, 2.9, 6.6, 1.5], [.8, 3.1, 7.2, 1.6]], s1=[[.4, 3.8, 9.2, 2.1], [.5, 3.6, 8.6, 2.0]], s2=[[.2, 3.5, 8.4, 1.9], [.1, 3.3, 7.8, 1.8]], s3=[[.3, 3.0, 7.0, 1.6], [.2, 4.3, 10.8, 2.4]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
d8 = [n["t"] for n in notes if n["sec"] == "s3" and n["v"] >= .95]
ui = dict(plan=dict(at=r(st[2] + 1.2), top=330, scale=.45, day='Week 1 · Day 1 · 30 min', piece='Moonlight Sonata', sub='Beethoven', chips=['Bars 1–4', 'Right hand'], mins=[5, 20, 5], tempo=40, bpm=22, milestone='One milestone a week'),
  chord=r(E), colors={"1": "#FFD23F", "L": "#4CC3FF", "L2": "#C9A0FF"}, noglove=["L2"],
  head=[dict(t=0, html="Moonlight Sonata 🌙<br><b>Grade 8</b> 👀"), dict(t=r(st[0]), html="Moonlight Sonata 🌙<br><b>Grade 1</b>"), dict(t=r(st[1]), html="Moonlight Sonata 🌙<br><b>Grade 4</b>"), dict(t=r(st[2]), html="Moonlight Sonata 🌙<br><b>Grade 8</b> 🔥"), dict(t=r(E), html="")],
  num=[dict(t=0, html="8", color="#FF5A5A"), dict(t=r(st[0]), html="1", color="#7DD8FF"), dict(t=r(st[1]), html="4", color="#C9A0FF"), dict(t=r(st[2]), html="8", color="#FF5A5A"), dict(t=r(E), html="")],
  line=[dict(t=0, html=""), dict(t=r(st[0] + .3), html="1st movement · slow triplets"), dict(t=r(st[1] + .3), html="+ the melody on top"), dict(t=r(st[2] + .3), html="3rd movement · Presto agitato"), dict(t=r(st[2] + 2.6), html="")],
  flash=[[r(PK), .12], [r(st[2]), .15]] + [[r(x), .08] for x in d8[::8][1:]] + [[r(E), .15]],
  punch=[[0, .06], [r(PK), .06], [r(st[1]), .05]] + [[r(x), .05] for x in d8[::4]] + [[r(E), .2]])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "E", r(E), len(notes), min(n["m"] for n in notes), max(n["m"] for n in notes))
