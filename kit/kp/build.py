# Curiosity experiment (halving-a-note mechanism, pushed to an extreme): Beethoven's 5th opening on 1 -> 2 -> 10 -> 100 -> 1,000 pianos.
# Simulated: N copies of a real piano sample, each with its own tiny delay + detune. True payoff: N equal, unsynchronised sources = +10*log10(N) dB,
# rule of thumb +10 dB = about twice as loud -> 1,000 pianos = +30 dB = only ~8x as loud. Premiere of the 5th: Vienna, 22 Dec 1808. Ends C minor (loops).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
rng = np.random.default_rng(5)
def many(mix, m, t, dur, v, N, g):
    """N pianos play midi m at once; 24 detuned variants, each spread over its share of random delays (exact sum of N shifted copies)."""
    if N == 1: return piano(mix, m, t, dur, v * 1.0) if g == 1 else add(mix, one(m, dur, v), t, g)
    K = min(N, 24); cnt = np.full(K, N // K); cnt[: N % K] += 1; base = one(m, dur, v); sp = .006 + .008 * np.log10(N)
    for k in range(K):
        r = 2 ** (rng.normal(0, 5 + 2 * np.log10(N)) / 1200); y = np.interp(np.arange(int(len(base) / r)) * r, np.arange(len(base)), base).astype(np.float32)
        for dl in np.clip(rng.normal(0, sp, cnt[k]), -2.5 * sp, 2.5 * sp): add(mix, y, max(0, t + dl), g)
def one(m, dur, v):
    s = smp(m); L = min(len(s), int((dur + .4) * SR)); y = s[:L].copy(); r0 = int(dur * SR)
    if r0 < L: y[r0:] *= np.exp(-np.arange(L - r0) / SR / .14)
    y[-400:] *= np.linspace(1, 0, 400); return y * v ** 1.5 * .9
E8 = .15
MOT = [("G", 0, 1), ("G", 1, 1), ("G", 2, 1), ("Eb", 3, 4), ("F", 8, 1), ("F", 9, 1), ("F", 10, 1), ("D", 11, 3.6)]
OCT = lambda n: [P(n + "3"), P(n + "4")]
mix = np.zeros(int(30 * SR), np.float32); notes = []; R = []
def play(N, t0, ev, lvl, r):
    g = lvl / np.sqrt(N)
    for n, b, d in ev:
        for m in OCT(n):
            many(mix, m, t0 + b * E8, d * E8 * .97, .8, N, g); notes.append(dict(m=m, t=round(t0 + b * E8, 3), d=round(d * E8, 3), r=r))
play(1000, 0.07, MOT[:4], 1.55, -1); add(mix, whoosh(.4), .72, .008)      # sneak peek
t = 1.1; PEEK = t; LV = [1, 1.12, 1.35, 1.6, 1.9]                       # loudness rises, but squeezed (said on screen)
for i, N in enumerate([1, 2, 10, 100, 1000]):
    R.append(dict(n=N, st=round(t, 3))); play(N, t, MOT, LV[i], i); add(mix, kick(), t, .004 * i)
    t += (14.6 + (.9 if i < 4 else 0)) * E8
    if i < 4: add(mix, whoosh(.25), t - .2, .006 + .002 * i)
END = t
for x in ["C2", "G2", "C3", "Eb3", "G3", "C4", "Eb4", "G4", "C5"]: many(mix, P(x), END, 1.5, .8, 1000, 1.35 / np.sqrt(1000)); notes.append(dict(m=P(x), t=round(END, 3), d=1.4, r=4))
add(mix, boom(1.4), END, .02)
DUR = round(END + 1.5, 3); mix = reverb(mix, wet=.2, dec=.5)
finish(mix, DUR, HERE, dict(rounds=R, peek=PEEK, notes=notes, end=round(END, 3), e8=E8, downs=[round(R[4]["st"] + b * E8, 3) for b in (0, 3, 8, 11)] + [round(END, 3)], accents=[round(r["st"] + b * E8, 3) for r in R for b in (3, 11)]))
print("ok", DUR, END, [r["st"] for r in R])
