# 3D falling notes (f3/) NEW original (never made on either channel): "Flip the piano upside down: does the SADDEST song turn HAPPY?"
# Mechanism = melodic inversion: the keyboard is symmetrical around D, so every note m is mirrored to 124 - m (around D4).
# A mirrored minor triad is a MAJOR triad (Bb minor Bb-Db-F -> F#-D#-B = B major), so sad pieces come out happy.
# Round 1: Beethoven's 5th opening (C minor, 1808) -> flipped = A A A C#, B B B D (A major). Round 2: Chopin, Funeral March
# (Piano Sonata No. 2, 1839, Bb minor, opening bars, own reduction) -> 1.6 s "sad or happy?" think beat -> flipped = B major. Ends on B major.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
AX = 124    # mirror around D4 (62)
def nt(m, t, d, h, sec, v=.7): notes.append(dict(m=int(m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=v, sec=sec))
def seq(lst, t0, q, h, sec, v=.74, sus=.92, flip=False):
    for n, b, d in lst: m = P(n); nt(AX - m if flip else m, t0 + b * q, d * q * sus, h, sec, v)
# Beethoven 5th, eighth units (rest, G G G Eb fermata, rest, F F F D fermata), melody + bass octave
B5 = [("G4",1,1),("G4",2,1),("G4",3,1),("Eb4",4,6),("F4",11,1),("F4",12,1),("F4",13,1),("D4",14,7)]
B5L = [("G3",1,1),("G3",2,1),("G3",3,1),("Eb3",4,6),("F3",11,1),("F3",12,1),("F3",13,1),("D3",14,7)]
# Funeral March, sixteenth units: bar 1 Bb(4) Bb(3) Bb(1) Bb(8) | bar 2 Db(3) C(1) C(3) Bb(1) Bb(3) A(1) Bb(4)
FM = [("Bb4",0,4),("Bb4",4,3),("Bb4",7,1),("Bb4",8,8),("Db5",16,3),("C5",19,1),("C5",20,3),("Bb4",23,1),("Bb4",24,3),("A4",27,1),("Bb4",28,4)]
FML = []
for b in range(0, 32, 4):   # left-hand ostinato: Bb minor / Gb major chords alternating on each beat
    ch = ["Bb2", "Db3", "F3"] if (b // 4) % 2 == 0 else ["Bb2", "Db3", "Gb3"]
    FML += [(n, b, 4) for n in ch]
QB, QF = .14, .13
PK = 1.1
# glimpse: the sad Funeral March chord + the spin (no flipped sound = no answer)
for n in ("Bb2", "Db3", "F3", "Bb4"): nt(P(n), 0, 1.0, "L" if P(n) < 60 else "1", "pk", .72)
st = []; t = PK
st.append(t); seq(B5, t, QB, "1", "r1", .8); seq(B5L, t, QB, "L", "r1", .62); t += 21 * QB + .35
st.append(t); FL1 = t; t += .6                                   # spin
st.append(t); seq(B5, t, QB, "1", "r1f", .8, flip=True); seq(B5L, t, QB, "L", "r1f", .62, flip=True); t += 21 * QB + .35
st.append(t); seq(FM, t, QF, "1", "r2", .78); seq(FML, t, QF, "L", "r2", .5); t += 32 * QF + .2
st.append(t); THINK = 1.6; t += THINK
st.append(t); FL2 = t; t += .6
st.append(t); T2F = t; seq(FM, t, QF, "1", "r2f", .8, flip=True); seq(FML, t, QF, "L", "r2f", .52, flip=True)
END = t + 32 * QF
for n in ("B3", "D#4", "F#4", "B4", "D#5", "F#5"): nt(P(n), END, 1.5, "L" if P(n) < 62 else "1", "r2f", .76)   # B major (the flipped Bb minor)
DUR = round(END + 1.6, 3)
ids = ["pk", "r1", "sp1", "r1f", "r2", "th", "sp2", "r2f"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(sts[i + 1] if i + 1 < len(sts) else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "r2f" else s["end"] + .05) for s in secs})
for f in (0.0, FL1, FL2): add(mix, whoosh(.55), f + (.35 if f == 0 else 0), .06)
for f in (FL1, FL2): add(mix, boing(700, 300, .3), f + .45, .03)
for k in range(3): add(mix, click(True), st[4] + .1 + k * .5, .07)
add(mix, ding(), T2F, .02); add(mix, sparkle(), END, .03); add(mix, boom(1.2), END, .02)
master(reverb(mix, wet=.26, dec=.6), DUR, f"{HERE}/audio.wav", fade=.4)
sky = dict(pk=("#140A30", "#3A2A8A"), r1=("#3A0612", "#E8264E"), sp1=("#2A0A40", "#B03AFF"), r1f=("#3A2A06", "#FFC21E"),
           r2=("#0A0A1E", "#3A3A6A"), th=("#160A3A", "#4A2AA8"), sp2=("#2A0A40", "#B03AFF"), r2f=("#0B3A2A", "#3FE0A0"))
cams = dict(pk=[[.0, 3.6, 8.4, 1.8], [.2, 3.2, 7.4, 1.6]], r1=[[.6, 3.2, 7.2, 1.6], [.3, 3.0, 6.8, 1.5]], sp1=[[0, 3.6, 8.2, 1.8], [0, 3.6, 8.2, 1.8]],
            r1f=[[-.6, 3.0, 6.8, 1.5], [-.3, 3.2, 7.2, 1.6]], r2=[[.8, 2.9, 6.6, 1.4], [.4, 3.1, 7.0, 1.5]], th=[[0, 4.0, 9.8, 2.2], [0, 4.2, 10.2, 2.3]],
            sp2=[[0, 3.6, 8.2, 1.8], [0, 3.6, 8.2, 1.8]], r2f=[[-.4, 3.2, 7.2, 1.6], [0, 4.0, 9.4, 2.2]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
H = "Flip the piano<br><b>UPSIDE DOWN</b> 🙃"
ui = dict(chord=r(END + .15), colors={"1": "#FFD23F", "L": "#B48CFF"}, flip=[[.25, .8], [r(FL1), .6], [r(FL2), .6]],
  head=[dict(t=0, html=H), dict(t=r(st[0]), html="Beethoven's <b>5th</b> 😱"), dict(t=r(st[1]), html="now flip it… 🙃"), dict(t=r(st[2]), html="Beethoven's 5th<br><b>upside down</b>"),
        dict(t=r(st[3]), html="the saddest song:<br>Chopin's <b>Funeral March</b> 🖤"), dict(t=r(st[4]), html="flip it:<br><b>sad</b> or <b>happy</b>?"), dict(t=r(st[5]), html="🙃"),
        dict(t=r(T2F), html="Funeral March<br><b>upside down</b>"), dict(t=r(END), html="")],
  num=[dict(t=0, html="")] + [dict(t=r(st[4] + .1 + k * .5), html=str(3 - k), color="#FFFFFF") for k in range(3)] + [dict(t=r(st[4] + 1.5), html=""), dict(t=r(T2F + 1.2), html="HAPPY 😄", color="#7DFFB9"), dict(t=r(END), html="")],
  line=[dict(t=0, html="does the saddest song turn HAPPY? 👀"), dict(t=r(st[0] + .02), html="scary · C minor"), dict(t=r(st[1]), html=""), dict(t=r(st[2] + .02), html="A A A C♯ … it's MAJOR?!"),
        dict(t=r(st[3] + .02), html="Bb minor · 1839"), dict(t=r(st[4] + .02), html="SAD or HAPPY? 👇"), dict(t=r(st[5]), html=""),
        dict(t=r(T2F + .02), html="every minor chord flips into MAJOR"), dict(t=r(END), html="")],
  flash=[[r(FL1 + .3), .1], [r(FL2 + .3), .1], [r(st[2]), .08], [r(T2F), .12], [r(END), .12]],
  punch=[[0, .04], [r(PK), .04], [r(st[2]), .08], [r(st[3]), .04], [r(T2F), .12], [r(END), .14]])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "END", r(END), len(notes), "range", min(n["m"] for n in notes), max(n["m"] for n in notes))
