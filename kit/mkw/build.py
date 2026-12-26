# 3D falling notes (f3/): In the Hall of the Mountain King (Grieg, Peer Gynt, 1875). "1 note is WRONG. Can you hear it?"
# Wrong-note mechanism (Jingle Bells wrong note 4.4k), one round: glimpse of the loud ending -> theme once with ONE wrong note (bar 3, F#4 -> G4)
# -> 2.0 s think beat (ticking) -> bar 3 again with the wrong note in red -> bar 3 correct -> loud bars 3-4 -> B minor chord (loops to glimpse).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
PK = 1.2
B1 = "B3 C#4 D4 E4 F#4 D4 F#4_".split(); B2 = "F4 C#4 F4_ E4 C4 E4_".split(); B3 = "B3 C#4 D4 E4 F#4 D4 F#4 B4".split(); B4 = "A4 F#4 D4 F#4 A4___".split()
WRONG_I = 4                                                    # bar 3, 5th note: F#4 played as G4
def bar(toks, b0, wrong=False):
    out, b = [], b0
    for i, tk in enumerate(toks):
        n = tk.rstrip("_"); L = 1 + tk.count("_"); h = "1"
        if wrong and i == WRONG_I: n, h = "G4", "X"
        out.append((P(n), b, L, h)); b += L
    return out
BASS = {0: ["B2", "F#2"], 1: ["F#2", "C#3"], 2: ["B2", "F#2"], 3: ["B2", "F#2"]}
def bass(bi, b0): return [(P(BASS[bi][q % 2]), b0 + 2 * q, 1, "B") for q in range(4)]
notes = []
def put(lst, t0, q, sec, vel, win=1e9, oct_=False):
    for m, b, L, h in lst:
        if b * q >= win: continue
        v = vel * (.72 if h == "B" else 1)
        notes.append(dict(m=m, t=round(t0 + b * q, 4), d=round(L * q * (.5 if h == "B" else .86), 4), rel=round(t0 + (b + L) * q + .03, 4), h=h, v=v, sec=sec))
        if oct_ and h != "B": notes.append(dict(m=m + 12, t=round(t0 + b * q, 4), d=round(L * q * .86, 4), rel=round(t0 + (b + L) * q + .03, 4), h=h, v=v * .8, sec=sec))
        if oct_ and h == "B": notes.append(dict(m=m - 12 if m - 12 >= 36 else m + 12, t=round(t0 + b * q, 4), d=round(L * q * .5, 4), rel=round(t0 + (b + L) * q, 4), h=h, v=v * .8, sec=sec))
loud = bar(B3, 0) + bar(B4, 8) + bass(2, 0) + bass(3, 8)
Q1, QR, Q5 = .22, .30, .20
put(loud, 0, Q5, "pk", .9, PK - .05, True)
t = PK; st = [t]
put(bar(B1, 0) + bar(B2, 8) + bar(B3, 16, True) + bar(B4, 24) + bass(0, 0) + bass(1, 8) + bass(2, 16) + bass(3, 24), t, Q1, "s1", .72)
wrong_t = t + (16 + WRONG_I) * Q1
t += 32 * Q1; st.append(t)                                   # s2 think beat
THINK = 2.0; t += THINK; st.append(t)
put(bar(B3, 0, True) + bass(2, 0), t, QR, "s3", .74); wrong_r = t + WRONG_I * QR; t += 8 * QR; st.append(t)
put(bar(B3, 0) + bass(2, 0), t, QR, "s4", .74); right_r = t + WRONG_I * QR; t += 8 * QR; st.append(t)
put(loud, t, Q5, "s5", .9, 1e9, True); t += 16 * Q5; E = t; DUR = round(E + 1.9, 3)
for j, n in enumerate(["B1", "F#2", "B2", "D3", "F#3", "B3", "D4", "F#4", "B4"]):
    m = P(n); m = m if m >= 36 else m + 12
    notes.append(dict(m=m, t=round(E + j * .03, 4), d=1.7, rel=DUR, h="1" if j > 4 else "B", v=.85, sec="s5"))
ids = ["pk", "s1", "s2", "s3", "s4", "s5"]; sts = [0] + st[:5]
sky = dict(pk=("#3A0640", "#D8264E"), s1=("#0E1A4A", "#2F62C8"), s2=("#2E1470", "#8A4BE0"), s3=("#160A3A", "#4A2AA8"), s4=("#0B3A2A", "#2FBF7A"), s5=("#3A0640", "#D8264E"))
cams = dict(pk=[[.6, 4.2, 10.8, 2.4], [.4, 4.0, 10.2, 2.3]], s1=[[.2, 3.6, 8.8, 2.0], [.5, 4.0, 9.8, 2.2]], s2=[[.5, 4.0, 9.8, 2.2], [.5, 4.3, 10.6, 2.4]],
            s3=[[.4, 2.9, 6.6, 1.5], [.5, 3.1, 7.0, 1.6]], s4=[[.4, 2.9, 6.6, 1.5], [.5, 3.1, 7.0, 1.6]], s5=[[.4, 4.3, 11.0, 2.5], [0, 4.8, 12.4, 2.7]])
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 5 else DUR, 4), sky=sky[k], cam=cams[k]) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s5" else s["end"] + .08) for s in secs})
add(mix, whoosh(.4), PK - .3, .05); add(mix, boom(.8), PK, .02)
for i in range(8): add(mix, click(i % 4 == 0), st[1] + .1 + i * .25, .05)       # think-beat ticks
add(mix, buzz(), wrong_r, .035); add(mix, ding(), right_r, .03)
add(mix, riser(.9), st[4] - .9, .03); add(mix, boom(), st[4], .08)
for b in range(0, 16, 2): add(mix, kick(), st[4] + b * Q5, .06)
add(mix, boom(), E, .12)
master(reverb(mix, wet=.2, dec=.34), DUR, f"{HERE}/audio.wav", fade=.5)
r = lambda x: round(x, 3)
ui = dict(plan=dict(at=r(E + .15), top=720, scale=.62, day='Week 1 · Day 1 · 20 min', piece='Mountain King', sub='Grieg', chips=['Bars 1–4', 'Right hand'], mins=[5, 10, 5], tempo=40, bpm=55, milestone='Bars 1–4 even at 50%'),
  chord=r(E), colors={"1": "#FFD23F", "B": "#4CC3FF", "X": "#FF3B3B"}, noglove=["X"],
  head=[dict(t=0, html="1 note is <b>WRONG</b>.<br>Can you hear it?"), dict(t=r(st[0]), html="Mountain King<br><b>listen…</b> 👂"), dict(t=r(st[1]), html="Which note<br>was <b>wrong?</b> 🤔"),
        dict(t=r(st[2]), html="Again, slower.<br>Watch for <b>red</b> 👀"), dict(t=r(wrong_r), html="<b>This one</b> ❌"), dict(t=r(st[3]), html="It should be<br><b>this</b> ✅"), dict(t=r(st[4]), html="Did <b>you</b> catch it?"), dict(t=r(E), html="")],
  num=[dict(t=0, html=""), dict(t=r(st[1]), html="2", color="#FFD23F"), dict(t=r(st[1] + 1), html="1", color="#FFD23F"), dict(t=r(st[2]), html=""),
       dict(t=r(wrong_r), html="G ❌", color="#FF5A5A"), dict(t=r(st[3]), html=""), dict(t=r(right_r), html="F# ✅", color="#7DFF9B"), dict(t=r(st[4]), html="")],
  line=[dict(t=0, html=""), dict(t=r(wrong_r), html="bar 3, note 5"), dict(t=r(st[4]), html="")],
  flash=[[r(PK), .15], [r(wrong_r), .15], [r(st[4]), .15], [r(E), .15]],
  punch=[[0, .06], [r(PK), .06], [r(wrong_r), .12], [r(right_r), .06], [r(st[4]), .14], [r(E), .2]] + [[r(st[4] + b * Q5), .04] for b in range(2, 16, 2)])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "E", r(E), "wrong in s1 at", r(wrong_t), "notes", len(notes), min(n["m"] for n in notes), max(n["m"] for n in notes))
