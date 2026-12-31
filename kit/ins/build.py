# 3D falling notes (f3/) NEW (trend "My 2027 intro song", Fast Company 28 Dec): "PAUSE the video: that's your 2027 intro song".
# A piano roulette: 6 public-domain pieces flash by, each slot a little longer (like a wheel slowing down), each with a 2027 mood line.
# Glimpse at frame 0 = the wheel at full speed. Payoff: the wheel stops on Ode to Joy ("didn't pause? this one"), C major, loops.
# Pieces: Mountain King (Grieg 1875), Für Elise (Beethoven WoO 59), Turkish March (Mozart K.331), Fifth Symphony (Beethoven 1808),
# Gymnopédie No. 1 (Satie 1888), Ode to Joy (Beethoven, 9th Symphony 1824). Note lists reused from kit/mkw, fe8, tmh10, mon, nyd, hum.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
def nt(m, t, d, h, sec, v=.7): notes.append(dict(m=int(P(m) if isinstance(m, str) else m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=v, sec=sec))
def seq(lst, t0, q, h, sec, v=.74, win=1e9, sus=.9):
    for n, b, d in lst:
        if b * q < win: nt(n, t0 + b * q, d * q * sus, h, sec, v)
def toks(s):
    out, b = [], 0
    for tk in s.split():
        n = tk.rstrip("_"); L = 1 + tk.count("_"); out.append((n, b, L)); b += L
    return out
MK = toks("B4 C#5 D5 E5 F#5 D5 F#5_ F5 C#5 F5_ E5 C5 E5_ B4 C#5 D5 E5 F#5 D5 F#5 B5")
MKB = [("B2", b, 1) for b in range(0, 32, 2)]
FE = [("E5",0,1),("D#5",1,1),("E5",2,1),("D#5",3,1),("E5",4,1),("B4",5,1),("D5",6,1),("C5",7,1),("A4",8,3),("C4",11,1),("E4",12,1),("A4",13,1),("B4",14,3),("E4",17,1),("G#4",18,1),("B4",19,1),("C5",20,3)]
FEL = [("A2",8,6),("E3",9,5),("A3",10,4),("E2",14,6),("E3",15,5),("G#3",16,4),("A2",20,4),("E3",21,3)]
TM = [("B4",0,1),("A4",1,1),("G#4",2,1),("A4",3,1),("C5",4,4),("D5",8,1),("C5",9,1),("B4",10,1),("C5",11,1),("E5",12,4),("F5",16,1),("E5",17,1),("D#5",18,1),("E5",19,1),
      ("B5",20,1),("A5",21,1),("G#5",22,1),("A5",23,1),("B5",24,1),("A5",25,1),("G#5",26,1),("A5",27,1),("C6",28,4)]
TML = [("A3",4,2),("C4",6,1),("E4",7,1),("A3",8,2),("C4",10,1),("E4",11,1),("A3",12,2),("C4",14,1),("E4",15,1),("A3",20,2),("C4",22,1),("E4",23,1),("A3",28,4)]
B5 = [("G4",1,1),("G4",2,1),("G4",3,1),("D#4",4,7),("F4",12,1),("F4",13,1),("F4",14,1),("D4",15,8)]
B5L = [("G3",1,1),("G3",2,1),("G3",3,1),("D#3",4,7),("C3",4,7),("F3",12,1),("F3",13,1),("F3",14,1),("D3",15,8),("B2",15,8)]
GY = [("F#5",1,1),("A5",2,1),("G5",3,1),("F#5",4,1),("C#5",5,1),("B4",6,1),("C#5",7,1),("D5",8,1),("A4",9,3)]
GYL = [("G2",0,3),("B3",1,2),("D4",1,2),("F#4",1,2),("D2",3,3),("A3",4,2),("C#4",4,2),("F#4",4,2),("G2",6,3),("B3",7,2),("D4",7,2),("F#4",7,2),("D2",9,3),("A3",10,2),("C#4",10,2),("F#4",10,2)]
OD = [(n, b, 1) for b, n in enumerate("E5 E5 F5 G5 G5 F5 E5 D5 C5 C5 D5 E5".split())] + [("D5", 12, 1.5), ("C5", 13.5, .5), ("C5", 14, 2)]
ODL = [("C3",0,4),("G3",0,4),("C3",4,4),("G3",4,4),("C3",8,4),("A3",8,4),("G2",12,2),("G3",12,2),("C3",14,2),("E3",14,2)]
# slots: (id, title, mood, notes R, notes L, q, sky)
SL = [("mk", "In the Hall of the<br>Mountain King", "2027: chaos… but you WIN 😈", MK, MKB, .115),
      ("fe", "Für Elise", "2027: you finally FINISH it 🎯", FE, FEL, .13),
      ("tm", "Turkish March", "2027: busy, fast, fun ⚡", TM, TML, .105),
      ("b5", "Beethoven's 5th", "2027: big entrance 💥", B5, B5L, .16),
      ("gy", "Gymnopédie No. 1", "2027: calm, finally 🌙", GY, GYL, .30),
      ("od", "Ode to Joy", "2027: pure JOY 🎆", OD, ODL, .30)]
LEN = [2.15, 2.35, 2.55, 2.75, 3.15, 4.8]
# glimpse 0-1.1 s: wheel at full speed, 0.18 s per piece
PK = 1.1; st = []; t = 0
peekcues = []
for i, (sid, ti, mo, R, L, q) in enumerate(SL[:6]):
    a = i * .18; peekcues.append((a, ti)); seq(R, a, .07, "1", "pk", .66, win=.17)
t = PK
for i, (sid, ti, mo, R, L, q) in enumerate(SL):
    st.append(t); w = LEN[i] - .05 if i < 5 else 9
    seq(R, t, q, "1", sid, .76, win=w); seq(L, t, q, "L", sid, .52, win=w)
    t += LEN[i]
OD_END = st[5] + 16 * .30
for n in ("C3", "G3", "C4", "E4", "G4", "C5"): nt(n, OD_END, 1.6, "L" if P(n) < 60 else "1", "od", .74)
END = OD_END; DUR = round(END + 1.6, 3)
ids = ["pk"] + [s[0] for s in SL]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(sts[i + 1] if i + 1 < len(sts) else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "od" else s["end"] + .04) for s in secs})
for a, _ in peekcues: add(mix, tap(), a, .05)
add(mix, whoosh(.4), PK - .3, .05)
for i, a in enumerate(st): add(mix, click(True), a, .09); add(mix, whoosh(.25, seed=i + 2), a - .12, .025)
add(mix, ding(), st[5], .03); add(mix, sparkle(), END, .03); add(mix, boom(1.2), END, .02)
master(reverb(mix, wet=.26, dec=.55), DUR, f"{HERE}/audio.wav", fade=.4)
sky = dict(pk=("#0B1A4A", "#3FA9FF"), mk=("#2A0A40", "#B03AFF"), fe=("#0B2A5A", "#3FA9FF"), tm=("#3A2006", "#FF8A1E"), b5=("#3A0612", "#E8264E"), gy=("#06243A", "#2EC4D6"), od=("#3A2A06", "#FFC21E"))
cams = dict(pk=[[.5, 3.2, 7.4, 1.6], [.4, 3.4, 7.8, 1.7]], mk=[[-.6, 3.0, 6.8, 1.5], [-.3, 3.2, 7.2, 1.6]], fe=[[.4, 3.2, 7.2, 1.6], [.2, 3.0, 6.8, 1.5]],
            tm=[[.8, 3.0, 6.8, 1.5], [.5, 3.3, 7.4, 1.6]], b5=[[-.4, 3.4, 7.8, 1.7], [-.2, 3.0, 6.6, 1.5]], gy=[[1.0, 3.4, 7.6, 1.7], [.6, 3.2, 7.2, 1.6]], od=[[.6, 3.2, 7.4, 1.6], [.2, 4.0, 9.4, 2.2]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
head = [dict(t=0, html="<b>PAUSE</b> = your<br>2027 intro song ⏸️")]
num = [dict(t=r(a), html=f'<span style="font-size:96px;display:inline-block;line-height:1.05">{ti}</span>', color="#FFFFFF") for a, ti in peekcues]
line = [dict(t=0, html="it spins… stop it anywhere 👇")]
for i, (sid, ti, mo, *_ ) in enumerate(SL):
    num.append(dict(t=r(st[i]), html=f'<span style="font-size:{96 if "<br>" in ti else 112}px;display:inline-block;line-height:1.05">{ti}</span>', color="#FFFFFF"))
    line.append(dict(t=r(st[i] + .05), html=mo))
head += [dict(t=r(st[0]), html="<b>PAUSE</b> now ⏸️"), dict(t=r(st[3]), html="slowing down… ⏸️"), dict(t=r(st[5]), html="didn't pause?<br>yours is <b>THIS</b> 👇"), dict(t=r(END), html="")]
num.append(dict(t=r(END), html="")); line.append(dict(t=r(END), html=""))
ui = dict(chord=r(END + .15), colors={"1": "#FFD23F", "L": "#B48CFF"}, head=head, num=num, line=line,
  flash=[[r(a), .07] for a in st] + [[r(END), .12]], punch=[[0, .04], [r(PK), .05]] + [[r(a), .05] for a in st[1:]] + [[r(END), .14]])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "END", r(END), len(notes))
