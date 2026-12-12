# Cartoon SALES ad (Charlie VO, vidIQ job_438114cf) for busy adults: no time -> pick 20-min sessions + days -> timer & metronome built in -> print plan as PDF -> bundle EUR 13.60, 20% off till 20 Dec -> Day 1 free.
# Music: Canon in D chords bed + Dad playing Ode to Joy (public domain). VO added at compose time.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(HERE); sys.path.insert(0, K); sys.path.insert(0, K + "/ck")
from music import *
VO = [(0.0, 1.724, "No time to practise piano?"), (1.724, 3.396, "Pick 20-minute sessions, on the days that suit you."), (5.12, 2.926, "The timer and metronome are built right in."),
      (8.046, 2.769, "And you can print the whole plan as a PDF."), (10.815, 4.911, "The Christmas bundle is €13.60, 20% off till 20 Dec."), (15.726, 2.769, "Day 1 is free. Try it tonight!")]
T0 = 0.15
B = {k: round(v + T0, 3) for k, v in {"hook": -0.15, "pick": 1.724, "tm": 5.12, "pdf": 8.046, "price": 10.815, "off": 12.3, "try": 15.726}.items()}
DUR = 19.2
tr = Track()
CANON = [["D3", "F#3", "A3"], ["A2", "E3", "C#4"], ["B2", "D3", "F#3"], ["F#2", "C#3", "A3"], ["G2", "B2", "D3"], ["D3", "F#3", "A3"], ["G2", "B2", "D3"], ["A2", "C#3", "E3"]]
def bed(t0, t1, v=0.32):
    t = t0; i = 0
    while t < t1 - 0.3:
        c = CANON[i % 8]; tr.mel([(c[0], 1), (c[1], 1), (c[2], 1), (c[1], 1)], t, 210, v=v); t += 4 * 60 / 210; i += 1
bed(0, B["tm"]); bed(B["pdf"], B["try"])
ODE = [("F#4", 1), ("F#4", 1), ("G4", 1), ("A4", 1), ("A4", 1), ("G4", 1), ("F#4", 1), ("E4", 1), ("D4", 1), ("D4", 1), ("E4", 1), ("F#4", 1), ("F#4", 1.5), ("E4", 0.5), ("E4", 2)]
tr.mel(ODE, B["tm"] + 0.1, 190, who="dad", v=0.55)
tr.mel([(["D3", "A3"], 4), (["A2", "E3"], 4), (["B2", "F#3"], 4), (["A2", "E3"], 4)], B["tm"] + 0.1, 190, v=0.35)
tr.mel(ODE[:12] + [("E4", 1.5), ("D4", 0.5), (["D4", "F#4", "A4", "D5"], 3)], B["try"] + 0.1, 220, who="dad2", v=0.55)
sfx = [(whoosh(0.4), B[b] - 0.2, 0.012) for b in ["pick", "tm", "pdf", "price", "try"]]
sfx += [(tap(), B["pick"] + 0.9, 0.05), (tap(), B["pick"] + 1.8, 0.04), (tap(), B["pick"] + 2.2, 0.04), (tap(), B["pick"] + 2.6, 0.04), (tap(), B["pick"] + 3.0, 0.04)]
sfx += [(click(i % 4 == 0), B["tm"] + 0.1 + i * 60 / 190, 0.05) for i in range(9)] + [(scratch(0.6), B["pdf"] + 0.4, 0.02), (boom(0.6), B["price"] + 0.05, 0.05), (ding(2093, 1.0), B["off"], 0.03)]
finish(tr, DUR, f"{HERE}/audio.wav", sfx=sfx)
caps = [{"t": round(a + T0, 3), "d": d, "text": s} for a, d, s in VO]
json.dump({"duration": DUR, "fps": 30, "beats": B, "caps": caps, "keys": tr.keys, "bpm": 190}, open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("ok", B)
