# Cartoon AWARENESS ad (Charlie VO, vidIQ job_19286acb): Max stuck on Moonlight for months -> types the piece -> 6 weekly milestones (staircase) -> tempo 40% rising -> full speed -> Day 1 free.
# Music: Moonlight Sonata 1st mvt triplets (Beethoven, public domain). VO added at compose time.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(HERE); sys.path.insert(0, K); sys.path.insert(0, K + "/ck")
from music import *
VO = [(0.0, 3.318, "Stuck on the same piece for months?"), (3.318, 2.116, "Type it into Between Lessons."), (5.433, 3.553, "You get 6 weeks, with one milestone every week."),
      (8.986, 3.631, "The tempo goes up bit by bit, from 40%..."), (12.617, 2.273, "...all the way to full speed!"), (14.89, 3.396, "Day 1 is free. betweenlessons.org")]
T0 = 0.15
B = {k: round(v + T0, 3) for k, v in {"stuck": -0.15, "type": 3.318, "weeks": 5.433, "tempo": 8.986, "full": 12.617, "end": 14.89}.items()}
DUR = 19.0
tr = Track()
TRI = ["G#3", "C#4", "E4"]
def moon(t0, t1, bpm, who, v=0.5, wrong_every=0, bass=True):
    t = t0; i = 0; q = 60 / bpm
    while t < t1 - 0.05:
        for j, n in enumerate(TRI):
            if t >= t1 - 0.05: break
            w = wrong_every and i % wrong_every == wrong_every - 1 and j == 2
            tr.mel([(n, 1)], t, bpm, who=who, v=v, wrong=(0,) if w else ())
            t += q
        if bass and i % 4 == 0: tr.mel([(["C#2", "C#3"], 12)], t - 3 * q, bpm, v=v * 0.8)
        i += 1
    return t
moon(0.05, B["type"] - 0.1, 300, "max", 0.45, wrong_every=3)
moon(B["type"], B["tempo"], 260, None, 0.28)
moon(B["tempo"] + 0.05, B["tempo"] + 1.25, 220, "max", 0.45)
moon(B["tempo"] + 1.25, B["tempo"] + 2.5, 300, "max", 0.5)
moon(B["tempo"] + 2.5, B["full"] - 0.05, 380, "max", 0.55)
e = moon(B["full"], B["end"] - 0.3, 560, "max", 0.65)
tr.mel([(["C#2", "G#2", "C#3", "E3", "G#3", "C#4", "E4", "G#4"], 10)], B["end"] - 0.25, 260, v=0.55)
moon(B["end"] + 1.6, DUR - 0.8, 260, None, 0.25, bass=False)
wr = [k["t"] for k in tr.keys if k["x"]]
sfx = [(buzz(), w + 0.02, 0.03) for w in wr] + [(whoosh(0.4), B[b] - 0.2, 0.012) for b in ["type", "weeks", "tempo", "end"]]
sfx += [(pop(900 + 120 * i), B["weeks"] + 0.4 + i * 0.45, 0.03) for i in range(6)] + [(riser(0.9), B["full"] - 0.9, 0.02), (ding(2093, 1.0), B["full"], 0.03), (tap(), B["type"] + 1.2, 0.04)]
finish(tr, DUR, f"{HERE}/audio.wav", sfx=sfx)
caps = [{"t": round(a + T0, 3), "d": d, "text": s} for a, d, s in VO]
json.dump({"duration": DUR, "fps": 30, "beats": B, "caps": caps, "keys": tr.keys, "wrong": wr}, open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("ok", B)
