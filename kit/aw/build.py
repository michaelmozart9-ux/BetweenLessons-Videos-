# Cartoon AWARENESS ad (voiceover: Charlie, vidIQ job_e64fb269): Zoe confused -> types her piece -> 6-week plan pops up -> warm-up/main work/run-through -> Christmas bundle 20% off -> Day 1 free.
# Real facts only. Music: Carol of the Bells ostinato (public domain) + Zoe playing Fur Elise (public domain). Voiceover is added at compose time (vidIQ).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(HERE); sys.path.insert(0, K); sys.path.insert(0, K + "/ck")
from music import *
VO = [(0.0, 1.489, "Learning piano?"), (1.489, 1.306, "Type in your piece..."), (2.795, 2.194, "and get a 6-week practice plan!"),
      (4.989, 3.971, "Every day: warm-up, main work, run-through."), (8.96, 3.553, "And right now, the Christmas bundle is 20% off!"),
      (12.513, 3.396, "Day 1 is free. betweenlessons.org")]
VO_T0 = 0.15  # voiceover starts 0.15 s in
B = {"hook": 0, "type": 1.489, "plan": 2.795, "warm": 4.989, "main": 6.35, "run": 7.65, "sale": 8.96, "price": 10.9, "end": 12.513}
B = {k: round(v + VO_T0, 3) if k != "hook" else 0 for k, v in B.items()}
DUR = 16.9
tr = Track()
OST = [("Bb4", 2), ("A4", 1), ("Bb4", 1), ("G4", 2)]
t = 0.0
while t < B["warm"] - 0.1: t = tr.mel(OST, t, 330, v=0.42)
t = B["sale"]
while t < DUR - 0.6: t = tr.mel([(["Bb4", "D5"], 2), ("A4", 1), (["Bb4", "D5"], 1), (["G4", "D4"], 2)], t, 360, v=0.46)
for n, o in [("G2", 0), ("F2", 1), ("Eb2", 2), ("D2", 3)]: tr.mel([(n, 6)], B["sale"] + o * 1.0, 360, v=0.4)
tr.mel([(["G2", "D3", "G3", "Bb3", "D4", "G4"], 8)], DUR - 2.3, 300, v=0.45)
# Zoe: warm-up scale, main work slow, run-through fast (Fur Elise)
tr.mel([(n, 1) for n in ["C4", "D4", "E4", "F4", "G4", "A4", "B4", "C5"]], B["warm"] + 0.15, 420, who="zoe", v=0.5)
FE = [("E5", 1), ("D#5", 1), ("E5", 1), ("D#5", 1), ("E5", 1), ("B4", 1), ("D5", 1), ("C5", 1), ("A4", 2)]
tr.mel(FE, B["main"] + 0.1, 330, who="zoe", v=0.55)
e = tr.mel(FE + [("C4", 1), ("E4", 1), ("A4", 1), ("B4", 2)], B["run"] + 0.05, 560, who="zoe", v=0.62)
finish(tr, DUR, f"{HERE}/audio.wav", sfx=[(whoosh(0.4), B["type"] - 0.2, 0.012), (pop(1200), B["plan"], 0.03), (tap(), B["type"] + 0.9, 0.04),
                                         (whoosh(0.5), B["sale"] - 0.2, 0.014), (pop(900), B["sale"] + 0.35, 0.04), (ding(2093, 1.0), B["price"], 0.03), (ding(1568, 1.0), e, 0.025)])
caps = [{"t": round(a + VO_T0, 3), "d": d, "text": s} for a, d, s in VO]
json.dump({"duration": DUR, "fps": 30, "beats": B, "caps": caps, "keys": tr.keys, "vo_t0": VO_T0}, open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("ok", B)
