# Cartoon GROWTH video (voiceover: Charlie, vidIQ job_f1755fa0, 4 lines placed with gaps at compose time): practising when parents are home (slow scales) vs when they leave (Mountain King, EPIC) -> they forgot their keys -> back to scales (loops).
# Music: C major scale + In the Hall of the Mountain King (Grieg, public domain).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(HERE); sys.path.insert(0, K); sys.path.insert(0, K + "/ck")
from music import *
VO = [(0.15, 1.881, "When your parents are home..."), (2.65, 1.646, "And when they leave!"), (10.0, 3.161, "Wait... they forgot their keys."), (13.35, 2.116, "Be honest. Which one are you?")]
B = {"home": 0, "leave": 1.9, "shut": 2.55, "crack": 2.8, "epic": 3.55, "back": 9.8, "snap": 10.25, "ask": 13.35}
DUR = 15.9
tr = Track()
SC = ["C4", "D4", "E4", "F4", "G4", "A4", "B4", "C5"]
tr.mel([(n, 1) for n in SC[:5]], 0.05, 110, who="zoe", v=0.45)
up = SC + SC[-2::-1] + SC[1:]
tr.mel([(n, 1) for n in up[:11]], B["snap"], 110, who="zoe", v=0.45)
MK = [("B3", 1), ("C#4", 1), ("D4", 1), ("E4", 1), ("F#4", 1), ("D4", 1), ("F#4", 2), ("F4", 1), ("C#4", 1), ("F4", 2), ("E4", 1), ("C4", 1), ("E4", 2),
      ("B3", 1), ("C#4", 1), ("D4", 1), ("E4", 1), ("F#4", 1), ("D4", 1), ("F#4", 1), ("B4", 1), ("A4", 1), ("F#4", 1), ("D4", 1), ("F#4", 1), ("A4", 2)]
t = B["epic"]; bpm = 330; rep = 0
while t < B["back"] - 0.2:
    sh = 12 if rep % 2 else 0
    seq = [(None if n is None else (["%s" % n] if rep < 1 else [n, n.replace("3", "4").replace("4", "5") if False else n]), d) for n, d in MK]
    q = 60 / bpm; t0 = t
    for n, d in MK:
        if t >= B["back"] - 0.05: break
        m = P(n) + sh
        tr.notes.append({"m": m, "t": t, "rel": t + d * q * 0.9, "v": min(0.85, 0.5 + rep * 0.1), "sec": "s"}); tr.keys.append({"t": round(t, 3), "who": "zoe", "m": m, "x": False})
        if rep >= 1: tr.notes.append({"m": m + 12, "t": t, "rel": t + d * q * 0.9, "v": 0.5, "sec": "s"})
        t += d * q
    for j in range(int((t - t0) / (2 * q))):
        bt = t0 + j * 2 * q
        if bt < B["back"] - 0.05: tr.notes.append({"m": P("B2") if (j // 4) % 2 == 0 else P("F#2"), "t": bt, "rel": bt + q * 1.6, "v": min(0.8, 0.45 + rep * 0.1), "sec": "s"})
    bpm *= 1.28; rep += 1
sfx = [(boom(0.5), B["shut"], 0.06), (kick(), B["shut"], 0.08)] + [(tap(), B["crack"] + i * 0.18, 0.05) for i in range(3)]
sfx += [(whoosh(0.3), B["back"] - 0.15, 0.02), (buzz(), B["back"] + 0.02, 0.05), (pop(700), B["snap"] - 0.05, 0.03), (riser(0.8), B["epic"] + 4.5, 0.02)]
finish(tr, DUR, f"{HERE}/audio.wav", sfx=sfx, gain=0.5)
caps = [{"t": a, "d": d, "text": s} for a, d, s in VO]
json.dump({"duration": DUR, "fps": 30, "beats": B, "caps": caps, "keys": tr.keys, "vo": [a for a, d, s in VO]}, open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("ok", len(tr.keys), round(t, 2))
