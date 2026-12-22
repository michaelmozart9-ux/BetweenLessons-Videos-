# Product-led (Practice, IG): "Silent Night: tap it. Can your hands do this?" (Gruber 1818, public domain), C major, 3/4, slot = 8th (6 per bar).
# Left hand waltz (bass + 2 chords) -> right hand melody (bars 1-4) -> both (bars 1-4) -> the real thing (bars 5-8, fuller).
# Payoff: left hand = 1-2-3, the melody floats over it -> plan: hands separate, tempo 40% (example). 1 s sneak peek of step 3. Ends on C.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
RH = [("G4",0,3),("A4",3,1),("G4",4,2),("E4",6,6),("G4",12,3),("A4",15,1),("G4",16,2),("E4",18,6),
      ("D5",24,4),("D5",28,2),("B4",30,6),("C5",36,4),("C5",40,2),("G4",42,6)]
CH = {0:("C3",["E3","G3"]),1:("C3",["E3","G3"]),2:("C3",["E3","G3"]),3:("C3",["E3","G3"]),4:("G2",["F3","B3"]),5:("G2",["F3","B3"]),6:("C3",["E3","G3"]),7:("C3",["E3","G3"])}
NOTES = [dict(h="R", n=n, k=k, d=d, m=[n]) for n, k, d in RH]
for bar, (b, ch) in CH.items():
    k = bar * 6; NOTES += [dict(h="L", n=b, k=k, d=1.7, m=[b]), dict(h="L", n=ch[1], k=k + 2, d=1.7, m=ch), dict(h="L", n=ch[1], k=k + 4, d=1.7, m=ch)]
NOTES.sort(key=lambda x: x["k"]); TOT = 48
mix = np.zeros(int(30 * SR), np.float32)
def play(t0, a, b, u, hands, tick=False, real=False):
    ev = []
    for x in NOTES:
        if not (a <= x["k"] < b) or x["h"] not in hands: continue
        tt = t0 + (x["k"] - a) * u
        for n in x["m"]: piano(mix, n, tt, x["d"] * u * 1.2, .9 if x["h"] == "R" else (.6 if len(x["m"]) == 1 else .4))
        if real:
            if x["h"] == "R": piano(mix, x["n"][:-1] + str(int(x["n"][-1]) + 1), tt, x["d"] * u * 1.1, .4)
            elif len(x["m"]) == 1: piano(mix, x["n"][:-1] + str(int(x["n"][-1]) - 1), tt, x["d"] * u * 2.5, .5)
        ev.append(dict(t=round((x["k"] - a) * u, 3), h=x["h"], n=x["n"], k=x["k"]))
    if tick:
        for k in range(a, b, 2): add(mix, click(k % 6 == 0), t0 + (k - a) * u, .025)
    return ev
STEPS = [dict(lab="1 · left hand", a=0, b=12, u=.17, hands="L"), dict(lab="2 · right hand", a=0, b=24, u=.15, hands="R"),
         dict(lab="3 · both!", a=0, b=24, u=.15, hands="RL"), dict(lab="4 · the real thing", a=24, b=48, u=.15, hands="RL")]
play(0, 0, 8, .15, "RL"); PEEK = 1.0
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .012)
t = PEEK + .05; S = []
for i, s in enumerate(STEPS):
    st = t; ev = play(st, s["a"], s["b"], s["u"], s["hands"], tick=i < 3, real=i == 3)
    t = st + (s["b"] - s["a"]) * s["u"]; S.append(dict(**s, st=round(st, 3), ev=ev))
    if i < 2: t += .14
END = t
for n in ["C2", "C3", "G3", "C4", "E4", "G4", "C5", "E5"]: piano(mix, n, END, 1.6, .75)
add(mix, boom(), END, .03)
DUR = round(END + 1.4, 3)
mix = reverb(mix, wet=.22, dec=.5)
finish(mix, DUR, HERE, dict(steps=S, peek=PEEK, end=round(END, 3), notes=NOTES))
print("ok", DUR, [x["st"] for x in S], END)
