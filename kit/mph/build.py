# PRACTICE (30 Dec): "Mirror vs parallel: can your hands do this?" Fingers on a table (L 5 4 3 2 1 | R 1 2 3 4 5).
# 1 mirror (same finger numbers, easy) -> 2 parallel (same direction, different fingers) -> 3 parallel faster -> 4 canon: right hand one note late.
# Five-finger pattern in C (an everyday piano warm-up). Problem shown: hands won't go together. Pitch: hands separate first + tempo target.
# Sneak peek: 1 s of level 4. Ends on C major (loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
LN = {1: "G3", 2: "F3", 3: "E3", 4: "D3", 5: "C3"}; RN = {1: "C4", 2: "D4", 3: "E4", 4: "F4", 5: "G4"}
UP = [1, 2, 3, 4, 5, 4, 3, 2]
LV = [dict(lab="mirror", L=UP, R=UP, dt=.38, lag=0), dict(lab="parallel", L=[6 - f for f in UP], R=UP, dt=.38, lag=0),
      dict(lab="parallel · faster", L=[6 - f for f in UP] * 2, R=UP * 2, dt=.27, lag=0), dict(lab="canon · right hand 1 note late", L=([6 - f for f in UP] * 2)[:12], R=(UP * 2)[:12], dt=.33, lag=1)]
mix = np.zeros(int(32 * SR), np.float32)
def play(t0, L, n=None, g=1.0):
    ev = []; n = n or len(L["L"])
    for k in range(n):
        tt = t0 + k * L["dt"]; f = L["L"][k]; piano(mix, LN[f], tt, L["dt"] * 1.1, .75 * g); ev.append(dict(t=round(tt, 3), h="L", f=f, m=P(LN[f])))
        kr = k - L["lag"]
        if kr >= 0: f = L["R"][kr]; piano(mix, RN[f], tt, L["dt"] * 1.1, .8 * g); ev.append(dict(t=round(tt, 3), h="R", f=f, m=P(RN[f])))
        if k % 4 == 0: add(mix, click(k % 8 == 0), tt, .03)
    return ev
PEEK = 1.0
pk = play(0, LV[3], 3)
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .03)
t = PEEK + .1; S = []
for i, L in enumerate(LV):
    st = t; ev = play(st, L, g=.9 + .04 * i); t = st + len(L["L"]) * L["dt"]
    S.append(dict(lab=L["lab"], st=round(st, 3), end=round(t, 3), dt=L["dt"], lag=L["lag"], Lf=L["L"], Rf=L["R"], ev=ev))
    if i < 3: t += .15
END = t
fin = []
for j, n in enumerate(["C2", "C3", "G3", "C4", "E4", "G4", "C5"]): piano(mix, n, END + j * .02, 1.6, .8); fin.append(dict(t=round(END + j * .02, 3), h="X", f=0, m=P(n)))
add(mix, boom(1.0), END, .015)
mix = reverb(mix, wet=.2, dec=.45)
sys.path.insert(0, os.path.join(HERE, "..", "pitch")); from pitch import pitch
main = mix; mix = np.zeros(int(16 * SR), np.float32); play(0, LV[1], g=.7); play(3.1, LV[0], g=.7); play(6.2, LV[1], g=.7); play(9.3, LV[0], g=.7); bed = mix; mix = main
mix, PI, DUR = pitch(HERE, mix, round(END + .45, 3), [
    ("Hands won't go together?", "Hands won't|go together?", "plan"),
    ("Between Lessons starts you hands separate, then together.", "Hands separate|first", "tempo"),
    ("Day one is free. Just tap our name.", "Day 1 is free", "cta")], bed,
    today="Five-finger pattern · Week 1 · Day 1", rows=[["Warm-up", "five-finger pattern, hands separate"], ["Main work", "hands together · tempo target"], ["Run-through", "play it once, no stopping"]], tempo="40%", speed=1.12)
mix[: int((PI['lines'][0]['st'] - .25) * SR)] *= 0.5
_a = int((PI['lines'][0]['st'] - .25) * SR); _pk = float(np.max(np.abs(mix[_a:]))); mix[_a:] = np.tanh(mix[_a:] / _pk * 2.5) / np.tanh(2.5) * _pk  # voice compression
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, peekev=pk, end=round(END, 3), fin=fin, pitch=PI))
print("ok", DUR, [x["st"] for x in S], END)
