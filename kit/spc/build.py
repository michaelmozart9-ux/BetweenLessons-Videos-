# 3D falling notes (f3/): "Tchaikovsky wrote this for ONE instrument. Which?" Dance of the Sugar Plum Fairy (The Nutcracker, 1892, public domain).
# Guess-the-instrument mechanism (Carol guess the instrument 1.9k, 23 Dec), ONE question with a stake, answer only in the last ~3 s.
# 1.1 s glimpse (celesta, no label) -> A piano -> B music box -> C celesta -> D organ (same phrase, same soft piano bass) -> 1.6 s ticking think beat
# -> reveal "C = celesta" + C again -> E minor chord (loops to the glimpse). Melody sounds are synths except A (real piano samples): said on screen + caption.
# Fact: the celesta was patented by Auguste Mustel in Paris in 1886; Tchaikovsky heard it there in 1891 and asked his publisher to keep it secret until the premiere (Dec 1892).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def env_ad(n, a, k): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t * k)
def musicbox(m, d):
    t = T(d + .6); f = hz(m + 12)
    y = np.sin(2*np.pi*f*t) + .35*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*9) + .15*np.sin(2*np.pi*5.2*f*t)*np.exp(-t*14)
    return (y * env_ad(len(t), .002, 5.5) * .55).astype(np.float32)
def celesta(m, d):                       # felt hammer on a steel bar over a resonator: soft attack, round tone, an octave above written
    t = T(1.4); f = hz(m + 12)
    y = np.sin(2*np.pi*f*t) * np.exp(-t*2.4) + .22*np.sin(2*np.pi*2.0*f*t)*np.exp(-t*6) + .08*np.sin(2*np.pi*4.1*f*t)*np.exp(-t*16) + .05*np.sin(2*np.pi*f*.5*t)*np.exp(-t*3)
    e = np.minimum(1, t / .006) * np.clip((d + .9 - t) / .3, 0, 1); return (y * e * .6).astype(np.float32)
def organ(m, d):
    t = T(d + .08); f = hz(m); y = sum(w*np.sin(2*np.pi*f*h*t) for h, w in [(.5,.5),(1,1),(2,.6),(3,.35),(4,.3),(6,.15),(8,.12)])
    e = np.minimum(1, t/.015) * np.clip((d + .08 - t)/.08, 0, 1); return (y * e * .22 * (1 + .04*np.sin(2*np.pi*5.5*t))).astype(np.float32)
FN = {"musicbox": musicbox, "celesta": celesta, "organ": organ}
M = [("G5",0,1),("E5",1,1),("G5",2,2),("F#5",4,2),("D#5",6,2),("E5",8,2),("D5",10,1),("D5",11,1),("D5",12,2),("C#5",14,1),("C#5",15,1),("C#5",16,2),
     ("C5",18,1),("C5",19,1),("C5",20,2),("B4",22,1),("E5",23,1),("C5",24,1),("E5",25,1),("B4",26,4)]
HARM = [(0, 10, "B3"), (10, 14, "D4"), (14, 18, "C#4"), (18, 22, "C4"), (22, 30, "B3")]
col = lambda b: next(P(c) for a, z, c in HARM if a <= b < z)
Q = .19; PH = 18                          # one 16th = 0.19 s, rounds play units 0-18 (3.4 s)
ROUNDS = [("A", "piano"), ("B", "musicbox"), ("C", "celesta"), ("D", "organ")]; ANS = 2
NAMES = {"piano": "piano", "musicbox": "music box", "celesta": "CELESTA", "organ": "organ"}
mix = np.zeros(int(30 * SR), np.float32); notes = []
TARGET = .09
def play(inst, t0, u1, sec, v=.8):
    global mix
    keep = mix; mix = np.zeros_like(keep); pn = []
    for n, u, d in M:
        if u >= u1: continue
        m = P(n); t = t0 + u * Q
        notes.append(dict(m=m, t=round(t, 4), d=round(d * Q * .85, 4), rel=round(t + d * Q + .03, 4), h="1", v=v, sec=sec))
        if inst == "piano": pn.append(notes[-1])
        else: add(mix, FN[inst](m, d * Q * .9), t, 1.0)
    for b in range(2, u1, 4):              # soft piano bass on the beat + pizzicato chord off the beat, same in every round
        r = P("E3") if (b // 4) % 2 == 0 else P("B2"); t = t0 + b * Q
        notes.append(dict(m=r, t=round(t, 4), d=round(Q * 1.2, 4), rel=round(t + Q * 1.4, 4), h="L", v=.42, sec=sec)); pn.append(notes[-1])
        if b + 2 < u1:
            for x in (P("G3"), col(b + 2)):
                notes.append(dict(m=x, t=round(t + 2 * Q, 4), d=round(Q, 4), rel=round(t + 3.2 * Q, 4), h="L", v=.34, sec=sec)); pn.append(notes[-1])
    if pn:
        y = render([dict(n) for n in pn], t0 + u1 * Q + 1, {sec: t0 + u1 * Q + .25})
        add(mix, y[int(t0 * SR):] * .8, t0, 1.0)
    seg = mix[int(t0 * SR):int((t0 + u1 * Q) * SR)]; rms = float(np.sqrt(np.mean(seg ** 2))) or 1
    keep += mix * (TARGET / rms); mix = keep
PK = 1.1
play("celesta", 0, 6, "pk")
st = []; t = PK; GAP = .17
for i, (L, inst) in enumerate(ROUNDS):
    st.append(t); play(inst, t, PH, f"s{i + 1}"); t += PH * Q + GAP
st.append(t); THINK = 1.6; t += THINK                       # s5 think beat
st.append(t); play("celesta", t, 11, "s6", .85); REV = t; t += 11 * Q + .15
E = t; DUR = round(E + 1.6, 3)
fin = []
for j, n in enumerate(["E2", "B2", "E3", "G3", "B3", "E4", "G4", "B4"]):
    notes.append(dict(m=P(n), t=round(E + j * .03, 4), d=1.5, rel=DUR, h="L" if j < 4 else "1", v=.8, sec="s6")); fin.append(notes[-1])
y = render([dict(n) for n in fin], DUR, {"s6": DUR}); add(mix, y * .8, 0, 1.0)
for n in ("E5", "G5", "B5"): add(mix, celesta(P(n), 1.0), E + .05, .5)
ids = ["pk", "s1", "s2", "s3", "s4", "s5", "s6"]; sts = [0] + st
sky = dict(pk=("#2A0A50", "#8FD8FF"), s1=("#3A2A06", "#E8A20E"), s2=("#4A1060", "#D0408C"), s3=("#0B3A5A", "#1FA3C8"), s4=("#2E1470", "#8A4BE0"), s5=("#160A3A", "#4A2AA8"), s6=("#0B3A5A", "#8FD8FF"))
cams = dict(pk=[[1.4, 3.0, 7.0, 1.6], [1.3, 3.2, 7.6, 1.7]], s1=[[1.2, 3.4, 8.2, 1.9], [1.3, 3.6, 8.8, 2.0]], s2=[[1.3, 3.5, 8.4, 1.9], [1.2, 3.3, 8.0, 1.8]],
            s3=[[1.2, 3.3, 8.0, 1.8], [1.3, 3.5, 8.4, 1.9]], s4=[[1.3, 3.6, 8.8, 2.0], [1.2, 3.4, 8.2, 1.9]], s5=[[1.0, 4.0, 9.8, 2.2], [1.0, 4.3, 10.6, 2.4]], s6=[[1.3, 3.0, 7.0, 1.6], [.6, 4.2, 10.6, 2.4]])
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 6 else DUR, 4), sky=sky[k], cam=cams[k]) for i, k in enumerate(ids)]
add(mix, whoosh(.4), PK - .3, .05); add(mix, boom(.8), PK, .02)
for x in st[1:4]: add(mix, whoosh(.3), x - .2, .015)
for i in range(6): add(mix, click(i % 2 == 0), st[4] + .1 + i * .25, .05)    # think-beat ticks
add(mix, ding(), REV, .03); add(mix, sparkle(), REV, .03); add(mix, boom(), E, .09)
master(reverb(mix, wet=.24, dec=.45), DUR, f"{HERE}/audio.wav", fade=.5)
r = lambda x: round(x, 3)
ui = dict(plan=dict(at=r(REV + .9), top=720, scale=.6, day='Week 1 · Day 1 · 20 min', piece='Sugar Plum Fairy', sub='Tchaikovsky', chips=['Bars 1–4', 'Right hand'], mins=[5, 10, 5], tempo=40, bpm=32, milestone='One milestone a week'),
  chord=r(E), colors={"1": "#FFD23F", "L": "#4CC3FF"},
  head=[dict(t=0, html="Tchaikovsky chose<br><b>ONE</b> of these 4"), dict(t=r(st[0]), html="Sugar Plum Fairy ✨<br><b>which instrument?</b>"),
        dict(t=r(st[4]), html="Which one did<br>Tchaikovsky <b>pick?</b>"), dict(t=r(REV), html="<b>C: the CELESTA</b> ✅"), dict(t=r(E), html="")],
  num=[dict(t=0, html="? 👀", color="#8FD8FF")] + [dict(t=r(st[i]), html=ROUNDS[i][0], color=["#FFD23F", "#FF8FC0", "#8FD8FF", "#C9A0FF"][i]) for i in range(4)]
      + [dict(t=r(st[4]), html="A B C D", color="#FFFFFF"), dict(t=r(REV), html="C ✅", color="#7DFF9B"), dict(t=r(E), html="")],
  line=[dict(t=0, html=""), dict(t=r(st[0] + .3), html="same melody, 4 sounds<br>(piano + 3 synths)"), dict(t=r(st[4]), html="comment A, B, C or D 👇"),
        dict(t=r(REV + .2), html="new in 1886 · he kept it<br>secret until 1892"), dict(t=r(E), html="")],
  flash=[[r(PK), .12], [r(REV), .15], [r(E), .15]],
  punch=[[0, .06], [r(PK), .06]] + [[r(x), .05] for x in st[1:4]] + [[r(REV), .14], [r(E), .2]])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "REV", r(REV), "E", r(E), len(notes), min(n["m"] for n in notes), max(n["m"] for n in notes))
