# Product-led (Practice): "Für Elise: tap it. Can your hands do this?" (Beethoven, public domain), A minor, 3/8.
# Tap-along: right hand -> left hand -> both -> the real thing. Payoff: it's ONE stream of 16ths passed between the hands -> plan: hands separate, tempo 40%.
# Sneak peek: 1 s of step 3 (both). Ends on A minor (loops back to the E-D# opening).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
R, L = "R", "L"
def bar_turn(top, low, up):  # [RH top + LH low], LH up x2, RH up x3
    return [[(R, top), (L, low)], [(L, up[0])], [(L, up[1])], [(R, up[2])], [(R, up[3])], [(R, up[4])]]
SL = [[(R, "E5")], [(R, "D#5")]]
RUN = [[(R, n)] for n in ["E5", "D#5", "E5", "B4", "D5", "C5"]]
SL += RUN
SL += bar_turn("A4", "A2", ["E3", "A3", "C4", "E4", "A4"])
SL += bar_turn("B4", "E2", ["E3", "G#3", "E4", "G#4", "B4"])
SL += bar_turn("C5", "A2", ["E3", "A3", "E4", "E5", "D#5"])
SL += RUN
SL += bar_turn("A4", "A2", ["E3", "A3", "C4", "E4", "A4"])
SL += bar_turn("B4", "E2", ["E3", "G#3", "E4", "C5", "B4"])
SL += [[(R, "A4"), (L, "A2")], [(L, "E3")], [(L, "A3")]]
mix = np.zeros(int(30 * SR), np.float32)
def play(t0, a, b, u, hands, last=False, tick=False):
    ev = []
    for k in range(a, b):
        for h, n in SL[k]:
            if h not in hands: continue
            end = (b == len(SL) and k >= b - 3)
            piano(mix, n, t0 + (k - a) * u, (2.0 if end else u * (2 if n in ("A4", "B4", "C5") and k % 6 == 2 else 1.4)), .9 if h == R else .62)
            ev.append(dict(t=round((k - a) * u, 3), h=h, n=n, k=k))
    if tick:
        for k in range(0, b - a, 2): add(mix, click(False), t0 + k * u, .03)
    return ev
STEPS = [dict(lab="1 · right hand", a=0, b=20, u=.15, hands="R"),
         dict(lab="2 · left hand", a=8, b=20, u=.15, hands="L"),
         dict(lab="3 · both!", a=0, b=20, u=.15, hands="RL"),
         dict(lab="4 · the real thing", a=0, b=len(SL), u=.115, hands="RL")]
# sneak peek: first 1.0 s of step 3
play(0, 0, 7, .15, "RL"); PEEK = 1.0
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .05)
t = PEEK + .05; S = []
for i, s in enumerate(STEPS):
    st = t; ev = play(st, s["a"], s["b"], s["u"], s["hands"], tick=i < 3)
    t = st + (s["b"] - s["a"]) * s["u"]
    S.append(dict(lab=s["lab"], st=round(st, 3), a=s["a"], b=s["b"], u=s["u"], hands=s["hands"], ev=ev))
    if i < 3: t += .12
END = S[3]["st"] + (len(SL) - 3) * STEPS[3]["u"]
for n in ["A1", "A2", "E3", "A3", "C4", "E4", "A4"]: piano(mix, n, END, 1.6, .72)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=.22, dec=.5)
finish(mix, DUR, HERE, dict(steps=S, peek=PEEK, end=round(END, 3), slots=[[list(x) for x in s] for s in SL]))
print("ok", DUR, [x["st"] for x in S], END)
