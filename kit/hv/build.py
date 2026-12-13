# "What happens if you keep halving a note on piano?" whole -> 1024th at 160 BPM (one bar = 1.5 s each)
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
BAR, L, DUR = 1.5, 11, 17.6
mix = np.zeros(int((DUR + 1) * SR), np.float32); s = smp(72)
for i in range(L):
    n = 2 ** i; d = BAR / n; t0 = i * BAR; end = DUR if i == L - 1 else t0 + BAR
    bar = np.zeros(int((end - t0 + 0.6) * SR), np.float32); k = 0
    while t0 + k * d < end - 1e-9:
        ln = int(d * SR) if i >= 5 else int(d * 0.92 * SR)
        ln = max(8, ln); g = s[:ln].copy()
        if i < 5:  # natural release for longer notes
            g = s[: ln + int(0.25 * SR)].copy(); g[ln:] *= np.exp(-np.arange(len(g) - ln) / SR / 0.08)
        f = min(48, len(g) // 4) if i >= 5 else 200
        g[-f:] *= np.linspace(1, 0, f)
        j = int(k * d * SR); e = min(len(bar), j + len(g)); bar[j:e] += g[: e - j]; k += 1
    seg = bar[: int((end - t0) * SR)]; rms = np.sqrt(np.mean(seg ** 2)) + 1e-9
    bar *= 0.12 / rms * (0.8 if i >= 6 else 1.0)
    add(mix, bar, t0, 1.0)
mix = reverb(mix, wet=0.12, dec=0.25)
names = ["whole note", "2 half notes", "4 quarter notes", "eighths", "sixteenths", "thirty-seconds", "sixty-fourths",
         "128ths", "256ths", "512ths", "1024ths"]
finish(mix, DUR, HERE, dict(bar=BAR, levels=L, names=names))
print("ok")
