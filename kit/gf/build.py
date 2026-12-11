# Cartoon SALES ad (voiceover: Charlie, vidIQ job_31898407): piano gift for parents. Dad's unused piano books -> gift with the plan -> Too hard = 5% slower -> missed day waits -> EUR 13.60, 20% off till 20 Dec, 7-day money-back -> Day 1 free.
# Real facts only. Music: Canon in D chords (public domain) + Max playing Fur Elise. Voiceover added at compose time (vidIQ).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(HERE); sys.path.insert(0, K); sys.path.insert(0, K + "/ck")
from music import *
VO = [(0.0, 3.553, "Buying a piano gift? Don't buy another book."), (3.553, 3.866, "This one tells them exactly what to practise, every day."),
      (7.419, 3.866, "Too hard? The next session goes 5% slower."), (11.285, 2.351, "Missed a day? It just waits."),
      (13.636, 6.348, "€13.60. 20% off till 20 Dec, with a 7-day money-back guarantee."), (19.984, 2.351, "Try Day 1 free first!")]
VO_T0 = 0.15
B = {"hook": 0, "nobook": 1.75, "gift": 3.553, "hard": 7.419, "tap": 9.0, "slow": 9.55, "missed": 11.285, "waits": 12.3, "price": 13.636, "off": 15.0, "mb": 17.2, "try": 19.984}
B = {k: (round(v + VO_T0, 3) if k != "hook" else 0) for k, v in B.items()}
DUR = 23.3
tr = Track()
CANON = [["D3", "F#3", "A3"], ["A2", "E3", "C#4"], ["B2", "D3", "F#3"], ["F#2", "C#3", "A3"], ["G2", "B2", "D3"], ["D3", "F#3", "A3"], ["G2", "B2", "D3"], ["A2", "C#3", "E3"]]
def bed(t0, t1, v=0.36):
    t = t0; i = 0
    while t < t1 - 0.3:
        c = CANON[i % 8]; tr.mel([(c[0], 1), (c[1], 1), (c[2], 1), (c[1], 1)], t, 200, v=v); t += 4 * 60 / 200; i += 1
bed(0, B["hard"]); bed(B["missed"], DUR - 1.2)
tr.mel([(["D2", "A2", "D3", "F#3", "A3", "D4"], 6)], DUR - 1.3, 200, v=0.42)
FE = [("E5", 1), ("D#5", 1), ("E5", 1), ("D#5", 1), ("E5", 1), ("B4", 1), ("D5", 1), ("C5", 1), ("A4", 2)]
tr.mel(FE, B["hard"] + 0.12, 380, who="max", v=0.62, wrong=(3, 6))
tr.mel(FE + [("C4", 1), ("E4", 1), ("A4", 2)], B["slow"] + 0.05, 300, who="max", v=0.55)
tr.mel(FE + [("C4", 1), ("E4", 1), ("A4", 1), ("B4", 2)], B["try"] + 0.2, 420, who="max2", v=0.42)
wr = [k["t"] for k in tr.keys if k["x"]]
sfx = [(whoosh(0.4), B[b] - 0.2, 0.012) for b in ["gift", "hard", "missed", "price", "try"]]
sfx += [(buzz(), w + 0.02, 0.04) for w in wr] + [(boom(0.6), B["nobook"] + 0.05, 0.05), (pop(900), B["gift"] + 0.4, 0.04), (tap(), B["tap"], 0.05), (pop(1300), B["tap"] + 0.05, 0.03),
        (boom(0.5), B["missed"] + 0.35, 0.04), (ding(1568, 0.8), B["waits"], 0.03), (boom(0.6), B["price"] + 0.05, 0.05), (ding(2093, 1.0), B["mb"], 0.03)]
finish(tr, DUR, f"{HERE}/audio.wav", sfx=sfx)
caps = [{"t": round(a + VO_T0, 3), "d": d, "text": s} for a, d, s in VO]
json.dump({"duration": DUR, "fps": 30, "beats": B, "caps": caps, "keys": tr.keys, "wrong": wr, "vo_t0": VO_T0}, open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("ok", B, wr)
