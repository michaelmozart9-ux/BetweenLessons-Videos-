# Cartoon GROWTH (Charlie VO, vidIQ job_b243f06e): Types of piano students: 1 only plays the first page (loops Fur Elise opening), 2 speeds up every time, 3 everything fortissimo, 4 practises in their head. Which one are you?
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(HERE); sys.path.insert(0, K); sys.path.insert(0, K + "/ck")
from music import *
VO = [(0.0, 2.116, "Types of piano students."), (2.116, 3.396, "1. Only ever plays the first page."), (5.512, 3.239, "2. Speeds up every single time."),
      (8.751, 3.971, "3. Everything is fortissimo."), (12.722, 3.004, "4. Practises... in their head."), (15.726, 1.306, "Which one are you?")]
T0 = 0.15
B = {k: round(v + T0, 3) for k, v in {"title": -0.15, "one": 2.116, "two": 5.512, "three": 8.751, "four": 12.722, "ask": 15.726}.items()}
DUR = 17.6
tr = Track()
FE = [("E5", 1), ("D#5", 1), ("E5", 1), ("D#5", 1), ("E5", 1), ("B4", 1), ("D5", 1), ("C5", 1), ("A4", 2)]
tr.mel(FE[:5], 0.05, 330, who="title", v=0.4)
t = B["one"] + 0.05
while t < B["two"] - 0.6: t = tr.mel(FE, t, 360, who="zoe", v=0.5) + 0.12
ODE = [("E4", 1), ("E4", 1), ("F4", 1), ("G4", 1), ("G4", 1), ("F4", 1), ("E4", 1), ("D4", 1), ("C4", 1), ("C4", 1), ("D4", 1), ("E4", 1)]
t = B["two"] + 0.05; bpm = 170
while t < B["three"] - 0.15:
    q = 60 / bpm; n, d = ODE[int((t - B["two"]) * 10) % 12] if False else (None, None)
    for n, d in ODE:
        if t >= B["three"] - 0.15: break
        tr.mel([(n, d)], t, bpm, who="max", v=0.5); t += d * 60 / bpm; bpm *= 1.07
CH = [["C3", "E3", "G3", "C4", "E4", "G4"], ["F2", "A3", "C4", "F4"], ["G2", "B3", "D4", "G4"], ["C3", "E3", "G3", "C4", "E4", "G4", "C5"]]
for i in range(7): tr.mel([(CH[i % 4], 1)], B["three"] + 0.1 + i * 0.5, 120, who="leo", v=0.95)
tr.mel([(["C2", "C3", "G3", "C4", "E4", "G4", "C5"], 2)], B["three"] + 3.6, 120, who="leo", v=1.0)
tr.mel([(n, 1) for n, d in FE[:5]], B["ask"] + 0.1, 300, v=0.35)
sfx = [(boom(0.8), B["three"] + 0.1 + i * 0.5, 0.025) for i in range(7)] + [(whoosh(0.4), B[b] - 0.2, 0.012) for b in ["one", "two", "three", "four", "ask"]]
sfx += [(scratch(0.4), B["one"] + 1.6, 0.015), (boing(), B["four"] + 0.3, 0.03), (sparkle(n=5, d=1.2), B["four"] + 1.0, 0.01), (pop(1200), B["ask"] + 0.3, 0.03)]
finish(tr, DUR, f"{HERE}/audio.wav", sfx=sfx)
caps = [{"t": round(a + T0, 3), "d": d, "text": s} for a, d, s in VO]
json.dump({"duration": DUR, "fps": 30, "beats": B, "caps": caps, "keys": tr.keys}, open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("ok", B)
