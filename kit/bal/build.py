# 3D simulation (idea bank #18): "Can the ball escape 88 piano keys?" A REAL deterministic simulation (bal/sim.py, results printed):
# ball in a slowly turning ring of 88 keys, gravity, each bounce breaks the key it hits and plays the next note of
# In the Hall of the Mountain King (Grieg 1875, public domain). The ball only escapes through a gap at least as wide as the ball.
# Video: 1.1 s glimpse of the chaos near the end (no escape shown) -> full run -> slow motion think beat before the escape -> ESCAPED + B minor chord.
import os, sys, json, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from plib import *
from sim import run
S = run(HP=1, omega=0.6, v0=(3.0, 0), g=6.0, vmax=6, boost=1.02, tmax=19)
ESC = S["esc"]; EV = S["ev"]; print("escape", ESC, "bounces", len(EV))
PK = 1.1; SLOW = 0.55; SF = 0.3; TAIL = 1.9
# piecewise map video t -> sim s
M = [[0, PK, ESC - 2.7, ESC - 2.7 + PK], [PK, PK + ESC - SLOW, 0, ESC - SLOW]]
v1 = PK + ESC - SLOW; v2 = v1 + (SLOW + .12) / SF; M.append([v1, v2, ESC - SLOW, ESC + .12]); v3 = v2 + TAIL; M.append([v2, v3, ESC + .12, ESC + .12 + TAIL])
def s2v(s, seg):
    a, b, s0, s1 = M[seg]; return a + (s - s0) / (s1 - s0) * (b - a)
B1 = "B3 C#4 D4 E4 F#4 D4 F#4 F4 C#4 F4 E4 C4 E4 B3 C#4 D4 E4 F#4 D4 F#4 B4 A4 F#4 D4 F#4 A4".split()
MEL = B1 + [n[:-1] + str(int(n[-1]) + 1) for n in B1]
notes = []
def nt(m, t, d, sec, v): notes.append(dict(m=int(m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .05, 4), h="1", v=v, sec=sec))
hits = []
for i, (s, k, hp, ang) in enumerate(EV):
    seg = 1 if s < ESC - SLOW else 2; vt = s2v(s, seg); m = P(MEL[i % len(MEL)])
    nt(m, vt, .3, "main", .55 + .35 * i / len(EV)); hits.append(dict(s=s, k=k, a=ang, i=i))
    if i % 4 == 0: nt(m - 24 if m - 24 >= 36 else m - 12, vt, .5, "main", .45)
    if s >= ESC - 2.7 and s < ESC - 2.7 + PK: nt(m, s2v(s, 0), .3, "pk", .8)
EV_V = v2 - (.12 / SF)
for n in ("B1", "B2", "F#3", "B3", "D4", "F#4", "B4"): nt(P(n), EV_V, 1.7, "end", .85)
DUR = round(v3, 3)
secs = [dict(id="pk", start=0, end=PK), dict(id="main", start=PK, end=EV_V), dict(id="end", start=EV_V, end=DUR)]
mix = render([dict(n) for n in notes], DUR, {"pk": PK + .05, "main": EV_V + .3, "end": DUR})
add(mix, whoosh(.4), PK - .3, .05)
for h in hits:
    if h["s"] < ESC - SLOW: add(mix, tap(), s2v(h["s"], 1), .05)
for k in range(3): add(mix, click(True), v1 + .2 + k * .55, .07)
add(mix, boom(1.6), EV_V, .045); add(mix, sparkle(), EV_V, .03)
master(reverb(mix, wet=.22, dec=.5), DUR, f"{HERE}/audio.wav", fade=.4)
traj = [x for x in S["traj"] if x[0] <= ESC + .12 + TAIL]
# extend the flight after escape (simple ballistic) so the ball keeps flying out
t0, x0, y0 = traj[-1]
r = lambda x: round(x, 3)
nleft = lambda s: 88 - sum(1 for h in hits if h["s"] <= s)
left_cues = [dict(t=r(PK), html="88")] + [dict(t=r(s2v(h["s"], 1 if h["s"] < ESC - SLOW else 2)), html=str(87 - h["i"])) for h in hits]
ui = dict(map=M, esc=ESC, omega=S["omega"], rb=0.055, chord=r(EV_V + .5),
  head=[dict(t=0, html="Can the ball escape<br><b>88 piano keys</b>?"), dict(t=r(PK), html="every bounce <b>breaks</b> a key"), dict(t=r(PK + 4), html="…and plays <b>Mountain King</b> 🎵"),
        dict(t=r(PK + 9), html="the gap must fit<br>the <b>whole</b> ball"), dict(t=r(v1), html="wait… does it <b>fit</b>? 👀"), dict(t=r(EV_V), html="<b>ESCAPED</b> 🚀")],
  num=left_cues, numlabel="keys left",
  line=[dict(t=0, html="YES or NO? comment 👇"), dict(t=r(PK + 2), html="real simulation, real result"), dict(t=r(PK + 9.5), html="YES or NO? comment 👇"), dict(t=r(v1), html="slow motion ⏳"), dict(t=r(EV_V + .1), html=f"after {len(EV)} bounces")],
  flash=[[r(PK), .08], [r(EV_V), .15]], punch=[[0, .04], [r(PK), .05], [r(EV_V), .2]])
json.dump(dict(duration=DUR, fps=30, traj=traj, hits=hits, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, "v1", r(v1), "EV_V", r(EV_V), "left at end", 88 - len(EV))
