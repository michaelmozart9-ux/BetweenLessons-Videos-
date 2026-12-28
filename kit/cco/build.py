# PRACTICE concept test (clap-along HIT mechanism 7.0k/5.3k, new twist): "Can-Can: can you clap BETWEEN the beats?"
# Galop infernal (Offenbach, Orpheus in the Underworld, 1858, public domain), C major 2/4. Melody from ccg/.
# 4 clap lines over a steady beat click: 1 on the beat -> 2 between the beats -> 3 every 3rd eighth (3 against 2) -> 4 double off-beat 16ths.
# Sneak peek: 1 s of line 4. Ends on C chord (loops to the first C).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
from scipy.signal import butter, lfilter
def clap():
    rng = np.random.default_rng(5); t = T(0.16); nz = rng.standard_normal(len(t))
    b, a = butter(2, [900 / (SR / 2), 3200 / (SR / 2)], "band"); nz = lfilter(b, a, nz)
    env = np.zeros_like(t)
    for o in (0, .009, .019): env += np.where(t >= o, np.exp(-(t - o) * 140), 0) * (t >= o)
    env += np.where(t >= .026, np.exp(-(t - .026) * 32), 0)
    return (nz * env).astype(np.float32)
CL = clap(); CL /= np.max(np.abs(CL))
M = [("C5",0,4), ("D5",4,1),("F5",5,1),("E5",6,1),("D5",7,1), ("G5",8,2),("G5",10,2), ("G5",12,1),("A5",13,1),("E5",14,1),("F5",15,1),
     ("D5",16,2),("D5",18,2), ("D5",20,1),("F5",21,1),("E5",22,1),("D5",23,1), ("C5",24,1),("C6",25,1),("B5",26,1),("A5",27,1), ("G5",28,1),("F5",29,1),("E5",30,1),("D5",31,1)]
H = ["C", "G7", "C", "C", "G7", "G7", "C", "G7"]
CH = {"C": ("C3", ["E3", "G3"], "G2"), "G7": ("G2", ["F3", "B3"], "D3")}
mix = np.zeros(int(30 * SR), np.float32)
LV = [dict(lab="on the beat", bpm=120, claps=[float(b) for b in range(8)]),
      dict(lab="between beats", bpm=120, claps=[b + .5 for b in range(8)]),
      dict(lab="3 against 2", bpm=138, claps=[k * 1.5 for k in range(6)]),
      dict(lab="impossible", bpm=152, claps=[b + o for b in range(8) for o in (.5, .75)])]
def tune(t0, B, half, v=.7, full=False):
    ns = []
    for n, u, d in M:
        if half * 16 <= u < half * 16 + 16:
            st = t0 + (u - half * 16) * B / 2; piano(mix, n, st, d * B / 2 * .85, v); ns.append([round(st, 3), P(n), round(d * B / 2, 3)])
    for bar in range(4):
        r, c, alt = CH[H[half * 4 + bar]]; bt = t0 + bar * 2 * B
        for j, x in ((0, r), (1, alt)):
            piano(mix, x, bt + j * B, B * .8, .5); ns.append([round(bt + j * B, 3), P(x), round(B * .8, 3)])
            for y in c:
                piano(mix, y, bt + (j + .5) * B, B * .4, .36 if not full else .44); ns.append([round(bt + (j + .5) * B, 3), P(y), round(B * .4, 3)])
    return ns
def claps(t0, B, cl, g=.34):
    for c in cl: add(mix, CL, t0 + c * B, g)
def clicks(t0, B, n=8):
    for k in range(n): add(mix, click(k % 2 == 0), t0 + k * B, .06)
# sneak peek: 1.0 s of level 4
B4 = 60 / LV[3]["bpm"]; tune(0, B4, 1, .72, True); claps(0, B4, LV[3]["claps"]); clicks(0, B4); PEEK = 1.0
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .05)
t = PEEK + .05; S = []
for i, L in enumerate(LV):
    B = 60 / L["bpm"]; st = t
    ns = tune(st, B, i % 2, .66 + .03 * i, i >= 2); claps(st, B, L["claps"]); clicks(st, B)
    t = st + 8 * B
    S.append(dict(lab=L["lab"], bpm=L["bpm"], st=round(st, 3), end=round(t, 3), beat=B, claps=L["claps"], notes=ns))
    if i < 3: t += .12
END = t
fin = []
for k, n in enumerate(["C2", "C3", "G3", "C4", "E4", "G4", "C5"]): piano(mix, n, END + k * .02, 1.6, .8); fin.append([round(END + k * .02, 3), P(n), 1.2])
add(mix, CL, END, .34); add(mix, boom(1.0), END, .015)
mix = reverb(mix, wet=.18, dec=.4)
# spoken pitch (Practice rule, 28 Dec)
sys.path.insert(0, os.path.join(HERE, "..", "pitch")); from pitch import pitch
main = mix; mix = np.zeros(int(16 * SR), np.float32); tune(0, .5, 0); tune(4, .5, 1); tune(8, .5, 0); bed = mix; mix = main
mix, PI, DUR = pitch(HERE, mix, round(END + .45, 3), [
    ("Got stuck? You need a plan.", "Got stuck?|You need a plan", "plan"),
    ("Between Lessons tells you exactly what to practise, every session.", "Exactly what|to practise", "tempo"),
    ("Day one is free. Just tap our name.", "Day 1 is free", "cta")], bed,
    today="Can-Can · Week 1 · Day 1", rows=[["Warm-up", "clap the off-beats"], ["Main work", "right hand · built-in metronome"], ["Run-through", "play it once, no stopping"]], tempo="40%")
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, end=round(END, 3), fin=fin, pitch=PI))
print("ok", DUR, [x["st"] for x in S], END)
