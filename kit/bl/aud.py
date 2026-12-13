# helpers for bl-style Shorts
import os, sys, json, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plib import *
def finish(mix, dur, HERE, extra, fps=30, peak=0.9, fade=0.25):
    mix = mix[: int(dur * SR)]; n = int(dur * SR)
    if len(mix) < n: mix = np.pad(mix, (0, n - len(mix)))
    mix = mix * np.clip((dur - np.arange(n) / SR) / fade, 0, 1)
    pk = float(np.max(np.abs(mix))) or 1; mix = mix / pk * peak
    sf.write(f"{HERE}/audio.wav", mix.astype(np.float32), SR)
    hop = SR // fps; env = [float(np.sqrt(np.mean(mix[i:i + hop] ** 2))) for i in range(0, n, hop)]
    m = max(env) or 1; env = [round(min(1, (e / m) ** 0.6), 3) for e in env]
    json.dump(dict(duration=dur, fps=fps, env=env, **extra), open(f"{HERE}/timing.json", "w"))
