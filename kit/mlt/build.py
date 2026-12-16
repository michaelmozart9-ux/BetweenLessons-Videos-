# Product-led: "Moonlight Sonata: can your hands do this?" (Beethoven, public domain), C# minor.
# Tap-along: triplets (left hand) -> dotted melody (right hand) -> both -> the real music. Payoff: in the score the RIGHT hand plays both parts.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
B = .75; TR = B / 3; CM = ["G#3","C#4","E4"]
mix = np.zeros(int(30 * SR), np.float32); S = []; t = 0
def trip(ch, t0, v): [piano(mix, n, t0 + k * TR, TR * 1.5, v) for k, n in enumerate(ch)]
def step(lab, L, Rr):
    global t; st = t; l = []; r = []
    for b in range(4):
        if L: trip(CM, st + b * B, .72); l += [round(b * B + k * TR, 3) for k in range(3)]
        if not Rr: continue
        if b % 2 == 0: piano(mix, "G#4", st + b * B, B * .75, .95); piano(mix, "G#4", st + (b + .75) * B, B * .25, .9); r += [round(b * B, 3), round((b + .75) * B, 3)]
        else: piano(mix, "G#4", st + b * B, B, .95); r.append(round(b * B, 3))
        if Rr and not L: add(mix, click(False), st + b * B, .08)
    t = st + 4 * B; S.append(dict(lab=lab, st=round(st, 3), l=l, r=r))
step("1 · left hand", True, False); step("2 · right hand", False, True); step("3 · both!", True, True)
# real music, bars 5-7: pickup, G#7 bar, F#m / E
st = t; l = []; r = []
ch = [CM] + [["G#3","D#4","F#4"]] * 4 + [["A3","C#4","F#4"]] * 2 + [["G#3","B3","E4"]] * 2
for b, c in enumerate(ch): trip(c, st + b * B, .62); l += [round(b * B + k * TR, 3) for k in range(3)]
for b, d, nm in [(0,.75,"G#4"),(.75,.25,"G#4"),(1,3,"G#4"),(4,.75,"G#4"),(4.75,.25,"G#4"),(5,2,"A4"),(7,2,"G#4")]:
    piano(mix, nm, st + b * B, d * B, .98); r.append(round(b * B, 3))
for b, d, m in [(0,1,["C#2","C#3"]),(1,4,["C2","C3"]),(5,2,["F#2","F#3"]),(7,2,["E2","E3"])]: [piano(mix, n, st + b * B, d * B, .6) for n in m]
END = st + 9 * B; S.append(dict(lab="4 · the real thing", st=round(st, 3), l=l, r=r))
for j, m in enumerate(["C#2","G#2","C#3","G#3","C#4","E4","G#4"]): piano(mix, m, END + j * .02, 1.5, .7)
DUR = round(END + 1.45, 3)
mix = reverb(mix, wet=.22, dec=.5)
finish(mix, DUR, HERE, dict(segs=S, beat=B, end=round(END, 3)))
print("ok", DUR, [s["st"] for s in S], END)
