# PROTOTYPE "a million computers vs Beethoven's Fifth" (Beethoven Op. 67, 1804-1808). Voice = Kokoro-82M (Apache 2.0, free; pip kokoro-onnx + model files from github.com/thewh1teagle/kokoro-onnx releases model-files-v1.0), wavs in VO_DIR, made by ../tts/say.py.
# Waits = expected value for 1,000,000 computers, 10 random keys a second each, 88 keys: 88^4/1e7 = 6.0 s, 88^8/1e7 = 11.4 years, 88^12/1e7 = 683 million years. sim.c checks the 4-note case (68.5 steps = 6.9 s average over 300 runs).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
from scipy.signal import resample_poly
VO = [0.05, 3.25, 5.65, 8.6, 9.65, 13.0, 13.75, 15.45, 15.95, 18.0, 20.45]
TX = [["A million monkeys", "with typewriters", "would eventually", "write <b>Shakespeare</b>"], ["So I gave a <b>million</b>", "<b>computers</b>...", "a <b>PIANO</b>"], ["Totally random notes", "We're waiting for", "<b>Beethoven's Fifth</b>"],
      ["The first 4 notes?"], [""], ["8 notes?"], [""], ["12 notes?"], [""], ["The whole symphony?", "<b>The universe ends first</b>"], ["Beethoven needed", "<b>4 years</b>"]]
FR = [[0, .3, .56, .72], [0, .5, .76], [0, .47, .7], [0], [0], [0], [0], [0], [0], [0, .48], [0, .5]]
DUR = 24.2; mix = np.zeros(int((DUR + 2) * SR), np.float32); vo = np.zeros_like(mix); cap = []; lens = []
for i, t in enumerate(VO):
    y, sr = sf.read(os.environ.get("VO_DIR", "/tmp/kk/am_puck") + f"/l{i}.wav"); y = resample_poly(y, SR, sr).astype(np.float32); y /= np.abs(y).max(); add(vo, y, t, .62); L = len(y) / SR; lens.append(L)
    for x, f in zip(TX[i], FR[i]): cap.append(dict(t=round(t + f * L, 3), html=x))
rng = np.random.default_rng(4)
# monkeys: typewriter clatter + bell
for _ in range(95): add(mix, tap(), rng.uniform(0, 3.2), rng.uniform(.05, .13))
for x in (.7, 1.6, 2.5): add(mix, ding(2100, .7), x, .03)
MORPH = 3.3
add(mix, whoosh(.5), MORPH - .25, .05); add(mix, boom(), MORPH + .1, .08)
# computers: random notes, denser and denser, then dead stop
STOP = 10.72; t = MORPH + .15; ch = []
while t < STOP:
    k = (t - MORPH) / (STOP - MORPH); m = int(rng.integers(36, 88)); piano(mix, m, t, .16, .30 + .16 * k); ch.append(round(t, 3)); t += rng.exponential(1 / (11 + 24 * k))
add(mix, riser(1.6), STOP - 1.6, .035)
i0 = int((STOP) * SR); mix[i0:i0 + 2400] *= np.linspace(1, 0, 2400); mix[i0 + 2400:] = 0
notes = []
def mot(t0, seq, u, hold, v, octs, tag):
    x = t0
    for i, n in enumerate(seq):
        d = hold if i % 4 == 3 else u * .82
        for o in octs: piano(mix, P(n) + o, x, d, v)
        notes.append(dict(n=n, t=round(x, 3), d=round(d, 3), g=tag)); x += hold + .06 if i % 4 == 3 else u
    return x
HIT = 11.05; e1 = mot(HIT, ["G4"] * 3 + ["Eb4"], .2, 1.15, .95, (0, -12), "a"); add(mix, boom(), HIT + .6, .10)
e2 = mot(13.62, ["G4"] * 3 + ["Eb4"] + ["F4"] * 3 + ["D4"], .155, .42, .66, (0, -12), "b")
for k in range(12): add(mix, click(k % 2 == 0), 13.7 + k * .14, .02)
add(mix, whoosh(.9), 15.3, .05); t = T(2.6); add(mix, (np.sin(2 * np.pi * 55 * t) * np.sin(np.pi * t / 2.6) ** 2).astype(np.float32), 15.6, .10)
add(mix, whoosh(1.2, 9), 17.6, .04); t = T(2.4); add(mix, (np.sin(2 * np.pi * np.cumsum(90 - 26 * t) / SR) * (1 - t / 2.4) * .8).astype(np.float32), 18.0, .10)
FIN = 21.92; add(mix, riser(.5), FIN - .5, .02); mot(FIN, ["G4"] * 3 + ["Eb4"], .21, 1.55, 1.0, (0, -12, -24, 12), "f")
for i in range(3): add(mix, kick(), FIN + .21 * i, .12)
add(mix, boom(), FIN + .63, .20); add(mix, boom(2.0), FIN + .63, .10)
wet = reverb(mix, wet=.22, dec=.42); env = np.convolve(np.abs(vo), np.ones(4800) / 4800, "same"); duck = 1 - .62 * np.clip(env / .06, 0, 1)
wet = wet / np.percentile(np.abs(wet), 99.95) * .62
master(wet * duck + vo * .95, DUR, f"{HERE}/audio.wav", fade=.35)
json.dump(dict(duration=DUR, fps=30, cap=cap, notes=notes, ch=ch, VO=VO, L=lens, MORPH=MORPH, STOP=STOP, HIT=HIT, FIN=FIN), open(f"{HERE}/timing.json", "w"), ensure_ascii=False); print("DUR", DUR, e1, e2, [round(a + b, 2) for a, b in zip(VO, lens)])
