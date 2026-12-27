# "A million computers vs Beethoven" (Op. 67). Script v3 (Michael, 26 Dec). Voice = Kokoro am_puck via ../tts/say.py -> VO_DIR.
# Waits = expected value for 1,000,000 computers, 10 random keys a second each, 88 keys: 88^4/1e7 = 6.0 s (4 notes), 88^12/1e7 = 683 million years (4 + 8 more). sim.c checks the 4-note case (68.5 steps = 6.9 s average over 300 runs).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
from scipy.signal import resample_poly
LINES = ["A million monkeys would eventually write Shakespeare.", "So I gave a million computers a piano, to see how long they'd take to play Beethoven.", "The answer blew me away.", "You'd guess years.", "It took... six seconds!", "So I asked for just eight more notes.", "Six hundred and eighty-three MILLION years!", "If they'd started before the dinosaurs, they'd still be going.", "You could learn those notes tonight."]
VD = os.environ.get("VO_DIR", os.path.join(HERE, "vo"))
VO = [0.05, 2.2] + [round(x - .9, 2) for x in (9.12, 10.4, 11.27, 12.6, 14.4, 16.45, 19.5)]
MORPH, STOP, HIT, RST, C1, C2, MET, C3, FIN, DUR = [2.15] + [round(x - .9, 2) for x in (7.27, 7.47, 12.5, 14.34, 16.38, 18.45, 19.4, 21.1, 23.6)]
TX = [["A million <b>monkeys</b>", "would eventually", "write <b>Shakespeare</b>"], ["So I gave a <b>million</b>", "<b>computers</b> a piano", "to see how long", "they'd take to play", "<b>BEETHOVEN</b>"], ["The answer", "<b>BLEW ME AWAY</b> 🤯"], ["You'd guess <b>years</b>"], ["It took...", ""], ["So I asked for just", "<b>8 more notes</b>"], [""], ["If they'd started", "before the <b>dinosaurs</b>", "they'd <b>STILL</b> be going"], ["You could learn", "those notes <b>tonight</b>"]]
FR = [[0, .38, .66], [0, .2, .47, .64, .85], [0, .38], [0], [0, .5], [0, .55], [0], [0, .3, .66], [0, .42]]
mix = np.zeros(int((DUR + 2) * SR), np.float32); vo = np.zeros_like(mix); cap = []; lens = []
for i, t in enumerate(VO):
    y, sr = sf.read(f"{VD}/l{i}.wav"); y = resample_poly(y, SR, sr).astype(np.float32); y /= np.abs(y).max(); add(vo, y, t, .64); L = len(y) / SR; lens.append(L)
    for x, f in zip(TX[i], FR[i]): cap.append(dict(t=round(t + f * L, 3) if i or f else 0, html=x))
for a, b in [(STOP, VO[2] - .05)]: cap.append(dict(t=a, html="DUN DUN DUN<br><b>DUNNNNN</b>"))
cap.append(dict(t=round(VO[4] - .02, 3), html="It took...")); cap.sort(key=lambda c: c["t"])
rng = np.random.default_rng(4)
for _ in range(80): add(mix, tap(), rng.uniform(0, MORPH), rng.uniform(.05, .13))
for x in (.6, 1.4): add(mix, ding(2100, .7), x, .03)
add(mix, whoosh(.5), MORPH - .25, .05); add(mix, boom(), MORPH + .1, .08)
def chaos(a, b, r0, r1, v0, v1):
    t = a
    while t < b: k = (t - a) / (b - a); piano(mix, int(rng.integers(36, 88)), t, .16, v0 + (v1 - v0) * k); t += rng.exponential(1 / (r0 + (r1 - r0) * k))
def cut(t, n=2400): i = int(t * SR); mix[i:i + n] *= np.linspace(1, 0, n); mix[i + n:] = 0
chaos(MORPH + .15, STOP, 11, 34, .30, .46); add(mix, riser(1.5), STOP - 1.5, .035); cut(STOP)
notes = []
def mot(t0, u, hold, v, octs, tag):
    for i, n in enumerate(["G4", "G4", "G4", "Eb4"]):
        d = hold if i == 3 else u * .82
        for o in octs: piano(mix, P(n) + o, t0 + i * u, d, v)
        notes.append(dict(n=n, t=round(t0 + i * u, 3), d=round(d, 3), g=tag))
mot(HIT, .2, 1.0, .95, (0, -12), "a"); add(mix, boom(), HIT + .6, .10)
for k in range(8): add(mix, click(k % 2 == 0), VO[3] + k * .11, .03)
add(mix, pop(700), VO[2], .06)
for k in range(9): add(mix, boing(320 + 40 * (k % 3), 800, .22), VO[2] + .1 + k * .242, .022)
SIX = VO[4] + .55 * lens[4]; add(mix, boom(.9), SIX, .13); add(mix, ding(1320, 1.0), SIX, .05)
add(mix, whoosh(.4), RST - .2, .05); chaos(RST, C1, 26, 48, .34, .5); add(mix, riser(1.2), C1 - 1.2, .04); cut(C1)
add(mix, boom(), C1, .13); t = T(2.0)
for k in range(26): add(mix, click(k % 4 == 0), C1 + 1.55 * (k / 26) ** .8, .022)
add(mix, (np.sin(2 * np.pi * np.cumsum(70 + 60 * t) / SR) * np.sin(np.pi * t / 2.0) ** 2).astype(np.float32), C1, .07); add(mix, boom(), VO[6] + .62 * lens[6], .10)
add(mix, whoosh(.4), C2 - .2, .05); chaos(C2, MET, 9, 9, .22, .22)
for k in range(5): add(mix, kick(80, 30, .4), C2 + .15 + k * .42, .16)
t = T(.9); roar = (np.sign(np.sin(2 * np.pi * np.cumsum(120 - 60 * t + 14 * np.sin(2 * np.pi * 23 * t)) / SR)) * .3 + lp_noise(.9, .1, .03, 5) * 1.6) * np.sin(np.pi * t / .9) ** .7; add(mix, roar.astype(np.float32), C2 + .15, .035)
t = T(.8); add(mix, (np.sin(2 * np.pi * np.cumsum(1500 - 1300 * t / .8) / SR) * (t / .8)).astype(np.float32), MET - .8, .03); add(mix, boom(1.2), MET, .28); add(mix, whoosh(.8, 8), MET - .1, .09)
chaos(MET + .22, C3, 12, 12, .28, .3); cut(C3, 4000)
for j, n in enumerate(["C3", "G3", "C4", "Eb4", "G4", "C5"]): piano(mix, P(n), C3 + .12 + j * .13, FIN - C3 - .2 - j * .13, .40)
add(mix, riser(.6), FIN - .6, .02); mot(FIN, .21, 1.6, 1.0, (0, -12, -24, 12), "f")
for i in range(3): add(mix, kick(), FIN + .21 * i, .12)
add(mix, boom(), FIN + .63, .20); add(mix, boom(2.0), FIN + .63, .10)
wet = reverb(mix, wet=.22, dec=.42); env = np.convolve(np.abs(vo), np.ones(4800) / 4800, "same"); duck = 1 - .64 * np.clip(env / .06, 0, 1)
wet = wet / np.percentile(np.abs(wet), 99.95) * .62
master(wet * duck + vo * .95, DUR, f"{HERE}/audio.wav", fade=.35)
json.dump(dict(duration=DUR, fps=30, cap=cap, notes=notes, VO=VO, L=lens, MORPH=MORPH, STOP=STOP, HIT=HIT, RST=RST, C1=C1, C2=C2, MET=MET, C3=C3, FIN=FIN, SIX=SIX), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, "line ends", [round(a + b, 2) for a, b in zip(VO, lens)], "next", VO[1:] + [FIN])
