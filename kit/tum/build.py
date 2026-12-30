# PRACTICE (31 Dec): "Thumb-under test: can your fingers play a scale?" Right hand on a table, finger pads 1-5.
# 1 C major, 1 octave up, slow (thumb UNDER after 3) -> 2 up AND down (3 crosses OVER) -> 3 two octaves, faster (thumb under twice)
# -> 4 two octaves DOWN at 16th speed, the kind of run Mozart wrote in his Sonata facile (K.545, 1788).
# Problem shown: the thumb-under bump in scales. Pitch: warm-up every session + too easy = +5%.
# Sneak peek: 1 s of level 4. Ends on C major (loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
UP1 = list(zip("C4 D4 E4 F4 G4 A4 B4 C5".split(), [1, 2, 3, 1, 2, 3, 4, 5]))
UPDN = UP1 + list(zip("B4 A4 G4 F4 E4 D4 C4".split(), [4, 3, 2, 1, 3, 2, 1]))
UP2 = list(zip("C4 D4 E4 F4 G4 A4 B4 C5 D5 E5 F5 G5 A5 B5 C6".split(), [1, 2, 3, 1, 2, 3, 4, 1, 2, 3, 1, 2, 3, 4, 5]))
DN2 = list(zip("C6 B5 A5 G5 F5 E5 D5 C5 B4 A4 G4 F4 E4 D4 C4".split(), [5, 4, 3, 2, 1, 3, 2, 1, 4, 3, 2, 1, 3, 2, 1]))
LV = [dict(lab="1 octave · thumb UNDER", N=UP1, dt=.42), dict(lab="up AND down · 3 crosses OVER", N=UPDN, dt=.25),
      dict(lab="2 octaves · faster", N=UP2, dt=.22), dict(lab="2 octaves DOWN · Mozart speed", N=DN2 + DN2[-1:] * 0, dt=.15)]
def cross(N, k):  # thumb under / finger over marker
    if k == 0: return ""
    a, b = N[k - 1], N[k]; up = P(b[0]) > P(a[0])
    if up and b[1] == 1: return "under"
    if not up and a[1] == 1 and b[1] >= 3: return "over"
    return ""
mix = np.zeros(int(34 * SR), np.float32)
def play(t0, L, n=None, g=1.0):
    ev = []; N = L["N"]; n = n or len(N)
    for k in range(n):
        tt = t0 + k * L["dt"]; nm, f = N[k]; piano(mix, nm, tt, L["dt"] * 1.15, .8 * g); ev.append(dict(t=round(tt, 3), h="R", f=f, m=P(nm), x=cross(N, k)))
        if k % 4 == 0:
            add(mix, click(k % 8 == 0), tt, .025)
            for b in (("C3", "G3") if k % 8 == 0 else ("G2", "G3")): piano(mix, b, tt, L["dt"] * 4, .38 * g)
    return ev
PEEK = 1.0
pk = play(0, LV[3], 7)
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .03)
t = PEEK + .1; S = []
for i, L in enumerate(LV):
    st = t; ev = play(st, L, g=.9 + .04 * i); t = st + len(L["N"]) * L["dt"]
    if i == 3: t += .35  # hold the last C
    S.append(dict(lab=L["lab"], st=round(st, 3), end=round(t, 3), dt=L["dt"], N=[[a, b] for a, b in L["N"]], ev=ev))
    if i < 3: t += .3
END = t
fin = []
for j, n in enumerate(["C2", "C3", "G3", "C4", "E4", "G4", "C5"]): piano(mix, n, END + j * .02, 1.6, .8); fin.append(dict(t=round(END + j * .02, 3), h="X", f=0, m=P(n), x=""))
add(mix, boom(1.0), END, .015)
mix = reverb(mix, wet=.2, dec=.45)
sys.path.insert(0, os.path.join(HERE, "..", "pitch")); from pitch import pitch
main = mix; mix = np.zeros(int(16 * SR), np.float32); play(0, LV[0], g=.6); play(3.5, LV[0], g=.6); play(7.0, LV[0], g=.6); play(10.5, LV[0], g=.6); bed = mix; mix = main
mix, PI, DUR = pitch(HERE, mix, round(END + .45, 3), [
    ("Thumb bumps on every scale?", "Bumpy thumb?|Every scale?", "plan"),
    ("Between Lessons starts each session with a warm-up, and goes five percent faster when it's easy.", "Warm-up first|too easy = +5%", "tempo"),
    ("Day one is free. Just tap our name.", "Day 1 is free", "cta")], bed,
    today="C major scale · Week 1 · Day 1", rows=[["Warm-up", "C major scale, right hand"], ["Main work", "thumb under · tempo target"], ["Run-through", "play it once, no stopping"]], tempo="40%", speed=1.15)
mix[: int((PI['lines'][0]['st'] - .25) * SR)] *= 0.5
_a = int((PI['lines'][0]['st'] - .25) * SR); _pk = float(np.max(np.abs(mix[_a:]))); mix[_a:] = np.tanh(mix[_a:] / _pk * 2.5) / np.tanh(2.5) * _pk  # voice compression
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, peekev=pk, end=round(END, 3), fin=fin, pitch=PI))
print("ok", DUR, [x["st"] for x in S], END)
