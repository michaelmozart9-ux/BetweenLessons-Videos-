# 3D falling notes (f3/) NEW original (idea #16, review 1 Jan P6): "One wrong note is a VIRUS 🦠 what happens at 100%?"
# Turkish March (Mozart, Rondo alla Turca K.331, 1783; opening phrase, notes as kit/rfe + kit/y27). Each repeat the virus spreads:
# infected notes are moved 1 key DOWN (green). 1 -> 4 -> 11 of 23 notes: it sounds worse and worse. 1.6 s think beat: "ALL 23 infected: worse?"
# Payoff: at 100% EVERY note (and the left hand) is 1 key down = the same melody in G# minor. It sounds perfect: a tune is its intervals, not its keys.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
def nt(m, t, d, h, sec, v=.7): notes.append(dict(m=int(m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=v, sec=sec))
TM = [("B4",0,1),("A4",1,1),("G#4",2,1),("A4",3,1),("C5",4,4),("D5",8,1),("C5",9,1),("B4",10,1),("C5",11,1),("E5",12,4),("F5",16,1),("E5",17,1),("D#5",18,1),("E5",19,1),
      ("B5",20,1),("A5",21,1),("G#5",22,1),("A5",23,1),("B5",24,1),("A5",25,1),("G#5",26,1),("A5",27,1),("C6",28,4)]
TML = [("A3",4,2),("C4",6,1),("E4",7,1),("A3",8,2),("C4",10,1),("E4",11,1),("A3",12,2),("C4",14,1),("E4",15,1),("A3",20,2),("C4",22,1),("E4",23,1),("A2",28,4),("A3",28,4)]
INF = [{4}, {3, 4, 5, 12}, {1, 3, 4, 5, 8, 10, 12, 14, 16, 19, 22}, set(range(23))]
Q = .11
def play(t0, inf, sec, lh_up=False, v=.78):
    for i, (n, b, d) in enumerate(TM):
        up = i in inf; nt(P(n) + (-1 if up else 0), t0 + b * Q, d * Q * .9, "V" if up else "1", sec, v + (.04 if up else 0))
    for n, b, d in TML: nt(P(n) + (-1 if lh_up else 0), t0 + b * Q, d * Q * .9, "W" if lh_up else "L", sec, .55)
    return t0 + 32 * Q
PK = 1.1
# glimpse: repeat 3 (11 infected), the worst-sounding one, fast (no answer)
for i, (n, b, d) in enumerate(TM[:12]): nt(P(n) + (-1 if i in INF[2] else 0), b * .075, d * .075 * .9, "V" if i in INF[2] else "1", "pk", .8)
st = []; t = PK
for k in range(3):
    st.append(t); t = play(t, INF[k], f"r{k+1}") + .25
st.append(t); THINK = 1.6; t += THINK
st.append(t); T4 = t; t = play(t, INF[3], "r4", lh_up=True, v=.8)
END = t
for n in ("A2", "E3", "A3", "C4", "E4", "A4"): nt(P(n) - 1, END, 1.5, "W" if P(n) < 57 else "V", "r4", .76)   # G# minor chord
DUR = round(END + 1.6, 3)
ids = ["pk", "r1", "r2", "r3", "th", "r4"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(sts[i + 1] if i + 1 < len(sts) else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "r4" else s["end"] + .05) for s in secs})
add(mix, whoosh(.4), PK - .3, .05)
for a in st[1:3]: add(mix, buzz(), a, .015)
for k in range(3): add(mix, click(True), st[3] + .1 + k * .5, .07)
add(mix, ding(), T4, .02); add(mix, sparkle(), END, .03); add(mix, boom(1.2), END, .02)
master(reverb(mix, wet=.22, dec=.5), DUR, f"{HERE}/audio.wav", fade=.4)
sky = dict(pk=("#0A3A12", "#39E05A"), r1=("#0B2A5A", "#3FA9FF"), r2=("#1A3A06", "#8AE01E"), r3=("#0A3A12", "#39E05A"), th=("#160A3A", "#4A2AA8"), r4=("#3A2A06", "#FFC21E"))
cams = dict(pk=[[1.8, 3.0, 6.8, 1.5], [1.7, 3.2, 7.2, 1.6]], r1=[[1.9, 3.2, 7.2, 1.6], [1.6, 3.0, 6.8, 1.5]], r2=[[1.5, 3.0, 6.8, 1.5], [1.8, 3.3, 7.4, 1.7]],
            r3=[[1.9, 2.9, 6.5, 1.4], [1.7, 2.8, 6.2, 1.4]], th=[[.8, 4.0, 9.8, 2.2], [.8, 4.2, 10.2, 2.3]], r4=[[1.7, 3.2, 7.2, 1.6], [.9, 4.0, 9.4, 2.2]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
ui = dict(chord=r(END + .15), colors={"1": "#FFD23F", "V": "#39FF6A", "L": "#B48CFF", "W": "#1FD17A"}, noglove=["V", "W"],
  head=[dict(t=0, html="1 wrong note<br>is a <b>VIRUS</b> 🦠"), dict(t=r(st[0]), html="Turkish March<br><b>1</b> note infected"), dict(t=r(st[1]), html="it spreads… 🦠"),
        dict(t=r(st[2]), html="it's getting<br><b>WORSE</b> 🤢"), dict(t=r(st[3]), html="<b>ALL 23</b> infected:<br>even worse?"), dict(t=r(T4), html="100% infected 🦠"), dict(t=r(END), html="")],
  num=[dict(t=0, html="")] + [dict(t=r(st[k]), html=f"{len(INF[k])}/23", color="#39FF6A") for k in range(3)] + [dict(t=r(st[3] + .1 + k * .5), html=str(3 - k), color="#FFFFFF") for k in range(3)]
      + [dict(t=r(T4), html="23/23", color="#39FF6A"), dict(t=r(T4 + 1.5), html="PERFECT?! 😳", color="#FFD23F"), dict(t=r(END), html="")],
  line=[dict(t=0, html="what happens at 100%? 👀"), dict(t=r(st[0] + .02), html="green = 1 key too low"), dict(t=r(st[1] + .02), html="4 notes wrong"), dict(t=r(st[2] + .02), html="11 notes wrong 😵"),
        dict(t=r(st[3] + .02), html="YES or NO? 👇"), dict(t=r(T4 + .02), html="every note 1 key down = same song, G♯ minor"), dict(t=r(END), html="")],
  flash=[[r(st[2]), .06], [r(T4), .1], [r(T4 + 1.5), .1], [r(END), .12]],
  punch=[[0, .04], [r(PK), .04], [r(st[1]), .05], [r(st[2]), .1], [r(T4), .08], [r(END), .14]])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "END", r(END), len(notes), min(n["m"] for n in notes), max(n["m"] for n in notes))
