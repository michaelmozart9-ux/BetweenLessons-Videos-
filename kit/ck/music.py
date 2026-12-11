# shared music helpers for the cartoon ads: place melodies, record key events for the cartoon, quiet bed under the voiceover
import numpy as np, soundfile as sf
from plib import *
class Track:
    def __init__(self): self.notes = []; self.keys = []
    def mel(self, seq, t0, bpm, who=None, v=0.6, legato=0.95, wrong=()):
        """seq: list of (note, beats). Returns end time."""
        q = 60 / bpm; t = t0
        for i, (n, d) in enumerate(seq):
            if n is not None:
                ns = n if isinstance(n, (list, tuple)) else [n]
                for nn in ns:
                    m = P(nn) + (1 if i in wrong else 0)
                    self.notes.append({"m": m, "t": t, "rel": t + d * q * legato, "v": v + (0.1 if i in wrong else 0), "sec": "s"})
                    if who: self.keys.append({"t": round(t, 3), "who": who, "m": m, "x": i in wrong})
            t += d * q
        return t
def finish(tr, dur, path, sfx=(), gain=0.42):
    mix = reverb(render(tr.notes, dur, {"s": dur}), wet=0.2)
    for sig, t, g in sfx: add(mix, sig, t, g)
    master(mix, dur, path, fade=0.3)
    y, sr = sf.read(path); sf.write(path, (y * gain).astype(np.float32), sr)
