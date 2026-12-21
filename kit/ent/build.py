# Product-led (Practice): "The Entertainer: tap it. Can your hands do this?" (Scott Joplin, 1902, public domain), C major, 2/4, slot = 16th.
# Left hand (steady 8ths) -> right hand (syncopated) -> both -> the real thing. Payoff: LH = metronome, RH lands BETWEEN the beats -> plan: hands separate, tempo 40%.
# 1 s sneak peek of step 3. Ends on C. LH is a simplified stride bass.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
RH = [("D5",0,1),("D#5",1,1),("E5",2,1),("C6",3,2),("E5",5,1),("C6",6,2),("E5",8,1),("C6",9,6),
      ("C6",15,1),("D6",16,1),("D#6",17,1),("E6",18,1),("C6",19,1),("D6",20,1),("E6",21,2),("B5",23,1),("D6",24,2)]
LH = [("C3",2,["E3","G3","C4"]),("G2",6,["E3","G3","C4"]),("F2",10,["F3","A3","C4"]),("E2",14,["E3","G3","C4"]),("G2",18,["E3","G3","C4"]),("G2",22,["F3","G3","B3"])]
NOTES = [dict(h="R", n=n, k=k, d=d, m=[n]) for n, k, d in RH]
for b, k, ch in LH: NOTES += [dict(h="L", n=b, k=k, d=1.7, m=[b]), dict(h="L", n=ch[1], k=k + 2, d=1.7, m=ch)]
NOTES.sort(key=lambda x: x["k"]); TOT = 26
mix = np.zeros(int(30 * SR), np.float32)
def play(t0, a, b, u, hands, tick=False, real=False):
    ev = []
    for x in NOTES:
        if not (a <= x["k"] < b) or x["h"] not in hands: continue
        tt = t0 + (x["k"] - a) * u
        for n in x["m"]: piano(mix, n, tt, x["d"] * u * 1.15, .9 if x["h"] == "R" else (.62 if len(x["m"]) == 1 else .42))
        if real:
            if x["h"] == "R": piano(mix, x["n"][:-1] + str(int(x["n"][-1]) - 1), tt, x["d"] * u * 1.1, .55)
            elif len(x["m"]) == 1: piano(mix, x["n"][:-1] + str(int(x["n"][-1]) - 1), tt, x["d"] * u, .5)
        ev.append(dict(t=round((x["k"] - a) * u, 3), h=x["h"], n=x["n"], k=x["k"]))
    if tick:
        for k in range(2, b, 4):
            if k >= a: add(mix, click(False), t0 + (k - a) * u, .03)
    return ev
STEPS = [dict(lab="1 · left hand", a=2, b=18, u=.145, hands="L"), dict(lab="2 · right hand", a=0, b=26, u=.14, hands="R"),
         dict(lab="3 · both!", a=0, b=26, u=.14, hands="RL"), dict(lab="4 · the real thing", a=0, b=26, u=.125, hands="RL")]
play(0, 2, 9, .14, "RL"); PEEK = 1.0
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .012)
t = PEEK + .05; S = []
for i, s in enumerate(STEPS):
    st = t; ev = play(st, s["a"], s["b"], s["u"], s["hands"], tick=i < 3, real=i == 3)
    t = st + (s["b"] - s["a"]) * s["u"]; S.append(dict(**s, st=round(st, 3), ev=ev))
    if i < 3: t += .14
END = t
for n in ["C2", "C3", "E3", "G3", "C4", "E4", "G4", "C5", "C6"]: piano(mix, n, END, 1.6, .75)
add(mix, boom(), END, .035)
DUR = round(END + 1.4, 3)
mix = reverb(mix, wet=.18, dec=.4)
finish(mix, DUR, HERE, dict(steps=S, peek=PEEK, end=round(END, 3), notes=NOTES))
print("ok", DUR, [x["st"] for x in S], END)
