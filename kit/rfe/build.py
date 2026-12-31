# 3D falling notes (f3/) NEW (review 31 Dec idea #7, troll payoff; virlo week of 21 Dec: "BEST PIANO TROLLING OF 2026" 44.3M): "This piano REFUSES to play Für Elise".
# Every try starts Für Elise (Beethoven WoO 59) and, right where the A should come, swerves into another public-domain piece, all in A minor:
# try 1 -> Turkish March (Mozart K.331, real key A minor), try 2 -> Beethoven's 5th motif moved to A minor (E E E C / D D D B),
# try 3 -> In the Hall of the Mountain King (Grieg 1875) moved to A minor. 1.6 s YES/NO think beat, try 4 = the real Für Elise A section, A minor, loops.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
def nt(m, t, d, h, sec, v=.7): notes.append(dict(m=int(P(m) if isinstance(m, str) else m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=v, sec=sec))
def seq(lst, t0, q, h, sec, v=.74, sus=.9, sh=0):
    for n, b, d in lst: nt(P(n) + sh, t0 + b * q, d * q * sus, h, sec, v)
def toks(s, sh=0):
    out, b = [], 0
    for tk in s.split():
        n = tk.rstrip("_"); L = 1 + tk.count("_"); out.append((n, b, L)); b += L
    return out
HEADM = [("E5",0,1),("D#5",1,1),("E5",2,1),("D#5",3,1),("E5",4,1),("B4",5,1),("D5",6,1),("C5",7,1)]   # 8 notes, then the swerve
A1 = [("A4",0,3),("C4",3,1),("E4",4,1),("A4",5,1),("B4",6,3),("E4",9,1),("G#4",10,1),("B4",11,1),("C5",12,3),("E4",15,1)]
A2 = [("E5",0,1),("D#5",1,1),("E5",2,1),("D#5",3,1),("E5",4,1),("B4",5,1),("D5",6,1),("C5",7,1),("A4",8,3),("C4",11,1),("E4",12,1),("A4",13,1),("B4",14,3),("E4",17,1),("C5",18,1),("B4",19,1),("A4",20,4)]
FULL = HEADM + [(n, b + 8, d) for n, b, d in A1] + [(n, b + 24, d) for n, b, d in A2]
FULL_L = [(b + o, n, 6 - o) for b, tri in [(8, ["A2", "E3", "A3"]), (14, ["E2", "E3", "G#3"]), (20, ["A2", "E3", "A3"]), (32, ["A2", "E3", "A3"]), (38, ["E2", "E3", "G#3"])] for o, n in enumerate(tri)]
TM = [("B4",0,1),("A4",1,1),("G#4",2,1),("A4",3,1),("C5",4,4),("D5",8,1),("C5",9,1),("B4",10,1),("C5",11,1),("E5",12,4),("F5",16,1),("E5",17,1),("D#5",18,1),("E5",19,1),
      ("B5",20,1),("A5",21,1),("G#5",22,1),("A5",23,1),("B5",24,1),("A5",25,1),("G#5",26,1),("A5",27,1),("C6",28,4)]
TML = [("A3",4,2),("C4",6,1),("E4",7,1),("A3",8,2),("C4",10,1),("E4",11,1),("A3",12,2),("C4",14,1),("E4",15,1),("A3",20,2),("C4",22,1),("E4",23,1),("A2",28,4),("A3",28,4)]
FIF = [("E5",1,1),("E5",2,1),("E5",3,1),("C5",4,6),("D5",11,1),("D5",12,1),("D5",13,1),("B4",14,7)]
FIFL = [("E3",1,1),("E3",2,1),("E3",3,1),("C3",4,6),("A2",4,6),("D3",11,1),("D3",12,1),("D3",13,1),("B2",14,7),("G#2",14,7)]
MKA = toks("A4 B4 C5 D5 E5 C5 E5_ D#5 B4 D#5_ D5 A#4 D5_ A4 B4 C5 D5 E5 C5 E5 A5 G5 E5 C5 E5 G5___")
MKAL = [("A2", b, 1) for b in range(0, 16, 2)] + [("A2", b, 1) for b in range(16, 24, 2)] + [("E2", 24, 4), ("E3", 24, 4)]
QF = .14            # Für Elise sixteenth
PK = 1.1
# glimpse: Für Elise -> Mountain King (fast, loud), no answer
seq(HEADM, 0, .07, "1", "pk", .7); seq(MKA[:10], 8 * .07, .07, "2", "pk", .8)
t = PK; st = []
TRIES = [("t1", TM, TML, .105, 30), ("t2", FIF, FIFL, .14, 19), ("t3", MKA, MKAL, .105, 30)]
SW = []
for sid, R, L, q, nb in TRIES:
    st.append(t); seq(HEADM, t, QF, "1", sid, .72)
    s0 = t + 8 * QF; SW.append(s0); seq(R, s0, q, "2", sid, .8); seq(L, s0, q, "L", sid, .55)
    t = s0 + nb * q + .15
st.append(t); THINK = 1.6; t += THINK
st.append(t); T4 = t; Q4 = .125
seq(FULL, t, Q4, "1", "t4", .74)
for b, n, d in FULL_L: nt(n, t + b * Q4, d * Q4 * .9, "L", "t4", .52)
END = t + 44 * Q4
for n in ("A2", "E3", "A3", "C4", "E4", "A4"): nt(n, END, 1.5, "L" if P(n) < 57 else "1", "t4", .74)
DUR = round(END + 1.6, 3)
ids = ["pk", "t1", "t2", "t3", "th", "t4"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(sts[i + 1] if i + 1 < len(sts) else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "t4" else s["end"] + .05) for s in secs})
add(mix, whoosh(.4), PK - .3, .05)
for a in SW: add(mix, scratch(.35), a - .05, .035)
for k in range(3): add(mix, click(True), st[3] + .1 + k * .5, .07)
add(mix, ding(), st[4], .02); add(mix, sparkle(), END, .03); add(mix, boom(1.2), END, .02)
master(reverb(mix, wet=.24, dec=.55), DUR, f"{HERE}/audio.wav", fade=.4)
sky = dict(pk=("#3A0612", "#E8264E"), t1=("#3A2006", "#FF8A1E"), t2=("#3A0612", "#E8264E"), t3=("#2A0A40", "#B03AFF"), th=("#160A3A", "#4A2AA8"), t4=("#123A1A", "#3FBF5A"))
cams = dict(pk=[[.5, 3.0, 6.8, 1.5], [.4, 3.2, 7.2, 1.6]], t1=[[.8, 3.2, 7.2, 1.6], [.5, 3.0, 6.8, 1.5]], t2=[[.2, 3.0, 6.8, 1.5], [.0, 3.4, 7.6, 1.7]],
            t3=[[.6, 3.2, 7.2, 1.6], [.4, 3.0, 6.6, 1.5]], th=[[0, 4.0, 9.8, 2.2], [0, 4.2, 10.2, 2.3]], t4=[[.4, 3.2, 7.2, 1.6], [.2, 4.0, 9.4, 2.2]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
H = "This piano <b>REFUSES</b><br>to play Für Elise 😤"
ui = dict(chord=r(END + .15), colors={"1": "#FFD23F", "2": "#FF4FA3", "L": "#B48CFF"},
  head=[dict(t=0, html=H), dict(t=r(st[0]), html="try 1: Für Elise…")] + [dict(t=r(SW[0]), html="…Turkish March?!"), dict(t=r(st[1]), html="try 2: Für Elise…"), dict(t=r(SW[1]), html="…Beethoven's <b>5th</b>?!"),
        dict(t=r(st[2]), html="try 3: Für Elise…"), dict(t=r(SW[2]), html="…Mountain King?!"), dict(t=r(st[3]), html="try 4: will it<br>play Für Elise?"), dict(t=r(T4), html="FINALLY ✅<br>Für Elise"), dict(t=r(END), html="")],
  num=[dict(t=0, html="❌", color="#FFFFFF"), dict(t=r(st[0]), html="")] + [dict(t=r(a), html="❌", color="#FF4FA3") for a in SW] + [dict(t=r(st[0] + 0.01 + 0), html="")][:0]
      + [dict(t=r(st[1]), html=""), dict(t=r(st[2]), html="")][:0] + [dict(t=r(st[3] + .1 + k * .5), html=str(3 - k), color="#FFFFFF") for k in range(3)] + [dict(t=r(T4), html=""), dict(t=r(END), html="")],
  line=[dict(t=0, html="will it EVER play it? 👀")] + [dict(t=r(a + .02), html=x) for a, x in [(st[0], "E D♯ E D♯ E B D C…"), (SW[0], "Mozart · same key, A minor"), (st[1], "E D♯ E D♯ E B D C…"), (SW[1], "Beethoven trolling Beethoven"), (st[2], "E D♯ E D♯ E B D C…"), (SW[2], "Grieg, moved to A minor"), (st[3], "YES or NO? 👇"), (T4, "the real thing, all 8 bars")]] + [dict(t=r(END), html="")],
  flash=[[r(a), .1] for a in SW] + [[r(T4), .1], [r(END), .12]],
  punch=[[0, .04], [r(PK), .04]] + [[r(a), .12] for a in SW] + [[r(T4), .06], [r(END), .14]])
# keep the ❌ only during each swerve
num = [dict(t=0, html="")]
for i, a in enumerate(SW): num += [dict(t=r(a), html="❌", color="#FF4FA3"), dict(t=r(st[i + 1] - .02), html="")]
num += [dict(t=r(st[3] + .1 + k * .5), html=str(3 - k), color="#FFFFFF") for k in range(3)] + [dict(t=r(T4), html="")]
ui["num"] = num
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "SW", [r(x) for x in SW], "END", r(END), len(notes))
