# "pppppppp to ffffffff on piano": same A minor chord, each mark louder (1.3 s each)
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
marks = ["pppppppp", "pppppp", "pppp", "pp", "p", "mf", "f", "ff", "ffff", "ffffff", "ffffffff"]
STEP, DUR = 1.3, 17.0; L = len(marks)
mix = np.zeros(int((DUR + 1) * SR), np.float32)
chord = ["A2", "E3", "A3", "C4", "E4", "A4"]
mix2 = np.zeros_like(mix)
for i, m in enumerate(marks):
    t0 = i * STEP; d = (DUR - t0) if i == L - 1 else STEP; gdb = -30 + 30 * i / (L - 1); g = 10 ** (gdb / 20)
    buf = np.zeros(int((d + 0.6) * SR), np.float32)
    notes = chord + (["A1"] if i >= 8 else []) + (["A5"] if i >= 9 else [])
    for k, n in enumerate(notes): piano(buf, n, k * 0.004 * (i >= 7), d - 0.05, 1.0)
    add(mix2, buf / (np.max(np.abs(buf)) + 1e-9) * g, t0, 1.0)
mix2 = reverb(mix2, wet=0.18, dec=0.4)
finish(mix2, DUR, HERE, dict(step=STEP, marks=marks))
print("ok")
