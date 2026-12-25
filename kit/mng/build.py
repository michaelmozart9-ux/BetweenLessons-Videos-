# Product-led (Practice, IG): "Minuet in G: tap it. Can your hands do this?" (Anna Magdalena Bach Notebook, 1725, public domain), G major, 3/4, slot = 8th (6 per bar).
# Left hand (bars 1-4) -> right hand (bars 1-4) -> both (bars 1-4) -> the real thing (bars 5-8, fuller). New-keyboard week angle.
# Payoff: left hand = one note a bar, the right hand dances over it -> plan: hands separate, tempo 40% (example). 1 s sneak peek of step 3. Ends on G.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
RH = [("D5",0,2),("G4",2,1),("A4",3,1),("B4",4,1),("C5",5,1),("D5",6,2),("G4",8,2),("G4",10,2),
      ("E5",12,2),("C5",14,1),("D5",15,1),("E5",16,1),("F#5",17,1),("G5",18,2),("G4",20,2),("G4",22,2),
      ("C5",24,2),("D5",26,1),("C5",27,1),("B4",28,1),("A4",29,1),("B4",30,2),("C5",32,1),("B4",33,1),("A4",34,1),("G4",35,1),
      ("F#4",36,2),("G4",38,1),("A4",39,1),("B4",40,1),("G4",41,1),("A4",42,6)]
LH = [("G3",0,4),("A3",4,2),("B3",6,6),("C4",12,6),("B3",18,6),("A3",24,6),("G3",30,6),("D4",36,4),("B3",40,2),("C4",42,2),("D4",44,2),("D3",46,2)]
NOTES = [dict(h="R", n=n, k=k, d=d, m=[n]) for n, k, d in RH] + [dict(h="L", n=n, k=k, d=d, m=[n]) for n, k, d in LH]
NOTES.sort(key=lambda x: x["k"]); TOT = 48
mix = np.zeros(int(30 * SR), np.float32)
def play(t0, a, b, u, hands, tick=False, real=False):
    ev = []
    for x in NOTES:
        if not (a <= x["k"] < b) or x["h"] not in hands: continue
        tt = t0 + (x["k"] - a) * u
        for n in x["m"]: piano(mix, n, tt, x["d"] * u * 1.15, .9 if x["h"] == "R" else .65)
        if real:
            if x["h"] == "R" and x["d"] >= 2: piano(mix, x["n"][:-1] + str(int(x["n"][-1]) - 1), tt, x["d"] * u, .35)
            elif x["h"] == "L": piano(mix, x["n"][:-1] + str(int(x["n"][-1]) - 1), tt, x["d"] * u * 1.3, .5)
        ev.append(dict(t=round((x["k"] - a) * u, 3), h=x["h"], n=x["n"], k=x["k"]))
    if tick:
        for k in range(a, b, 2): add(mix, click(k % 6 == 0), t0 + (k - a) * u, .025)
    return ev
STEPS = [dict(lab="1 · left hand", a=0, b=24, u=.15, hands="L"), dict(lab="2 · right hand", a=0, b=24, u=.15, hands="R"),
         dict(lab="3 · both!", a=0, b=24, u=.15, hands="RL"), dict(lab="4 · the real thing", a=24, b=48, u=.15, hands="RL")]
play(0, 0, 8, .15, "RL"); PEEK = 1.0
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .012)
t = PEEK + .05; S = []
for i, s in enumerate(STEPS):
    st = t; ev = play(st, s["a"], s["b"], s["u"], s["hands"], tick=i < 3, real=i == 3)
    t = st + (s["b"] - s["a"]) * s["u"]; S.append(dict(**s, st=round(st, 3), ev=ev))
    if i < 2: t += .14
END = t
for n in ["G2", "G3", "D4", "G4", "B4", "D5", "G5"]: piano(mix, n, END, 1.6, .75)
add(mix, boom(), END, .03)
DUR = round(END + 1.4, 3)
mix = reverb(mix, wet=.22, dec=.5)
finish(mix, DUR, HERE, dict(steps=S, peek=PEEK, end=round(END, 3), notes=NOTES))
print("ok", DUR, [x["st"] for x in S], END)
