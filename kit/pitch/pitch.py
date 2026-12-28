"""PRACTICE CHANNEL PITCH ENDING (Michael, 28 Dec): the format plays first, then am_puck says why Between Lessons fixes the problem just shown.
In build.py AFTER reverb():   from pitch import pitch
  mix, P, DUR = pitch(HERE, mix, at, [(say, caption, view), ...], bed=array_or_None, today="...", rows=[...], tempo="...")
  then finish(mix, DUR, HERE, dict(..., pitch=P))
view: "plan" (today's session rows tick in) | "tempo" (tempo target + too easy / too hard) | "cta" (free Day 1 · tap our name).
say = what the voice reads; caption = what is on screen (use "|" for a line break). Real product facts only. Keep all lines <= 7 s together, whole video <= 24 s."""
import os, sys, numpy as np, soundfile as sf
from scipy.signal import resample_poly
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(K, "..", "tts"))
SR = 48000
def pitch(HERE, mix, at, lines, bed=None, today="", rows=(), tempo="", speed=1.05, gap=.12, tail=.45):
    from say import say
    d = say([l[0] for l in lines], f"{HERE}/vo", speed=speed)
    t = at + .25; out = []; top = float(np.percentile(np.abs(mix[: int(at * SR)]), 99.9)); vo = np.zeros(int((at + sum(d) + 6) * SR), np.float32)
    for i, l in enumerate(lines):
        y, sr = sf.read(f"{HERE}/vo/l{i}.wav"); y = resample_poly(y, SR, sr).astype(np.float32); y = y / np.max(np.abs(y)) * top * .95
        a = int(t * SR); vo[a:a + len(y)] += y; e = t + len(y) / SR
        out.append(dict(st=round(t, 3), end=round(e, 3), cap=l[1], view=l[2])); t = e + gap
    dur = round(t - gap + tail, 3); n = int(dur * SR); m = np.zeros(n, np.float32); k = min(n, len(mix)); m[:k] = mix[:k]
    if bed is not None:
        a = int(at * SR); b = bed[: n - a]; b = b / (np.max(np.abs(b)) or 1) * top * .16; m[a:a + len(b)] += b
    m += vo[:n]
    return m, dict(at=round(at, 3), lines=out, today=today, rows=list(rows), tempo=tempo), dur
