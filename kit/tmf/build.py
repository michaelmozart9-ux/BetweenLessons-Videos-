# Turkish March (Mozart, Piano Sonata K.331, Rondo alla Turca, 1783; public domain): 1 finger -> 2 hands -> Grade 5 -> Grade 8, bars 1-4 (+ pickup).
# Beat unit = one 16th note. No quiz -> no think beat. 1 s sneak peek of Grade 8. Ends on A minor (loops to the first B).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import P
from gx import build
MEL = [("B4",0,1),("A4",1,1),("G#4",2,1),("A4",3,1),("C5",4,2),("D5",8,1),("C5",9,1),("B4",10,1),("C5",11,1),("E5",12,2),
       ("F5",16,1),("E5",17,1),("D#5",18,1),("E5",19,1),("B5",20,1),("A5",21,1),("G#5",22,1),("A5",23,1),("B5",24,1),("A5",25,1),("G#5",26,1),("A5",27,1),("C6",28,4)]
DOWN = {4, 12, 20, 28}
def harm(b): return "E" if 20 <= b < 28 else "Am"
BASS = {"Am": 45, "E": 40}; DY = {"Am": (48, 52), "E": (44, 47)}; ARP = {"Am": [45, 52, 57, 60, 57, 52], "E": [40, 47, 52, 56, 52, 47]}
def mel(v, octs=False):
    ev = []
    for n, b, d in MEL:
        a = "R" if b in DOWN else "r"; m = P(n); ev.append((m, b, d * 0.9, v, a))
        if octs: ev.append((m - 12, b, d * 0.9, v - 0.14, "r"))
    return ev
def lv1(): return mel(0.66)
def lv2(): return mel(0.66) + [(BASS[harm(b)], b, 3.6, 0.5, "L") for b in (4, 8, 12, 16, 20, 24, 28)]
def lv3():
    ev = mel(0.7)
    for b in range(4, 32, 2):
        h = harm(b)
        if b % 4 == 0: ev.append((BASS[h], b, 1.8, 0.52, "L"))
        else: ev += [(DY[h][0], b, 1.6, 0.42, "L"), (DY[h][1], b, 1.6, 0.42, "L")]
    return ev
def lv4():
    ev = mel(0.78, octs=True)
    for b in range(0, 32):
        h = harm(b)
        if b % 4 == 0 and b >= 4: ev += [(BASS[h] - 12, b, 3.6, 0.62, "L"), (BASS[h], b, 3.6, 0.55, "L")]
        ev.append((ARP[h][b % 6], b, 0.9, 0.38, "L"))
    return ev
LV = [("1 finger", lv1(), 340), ("2 hands", lv2(), 380), ("Grade 5", lv3(), 430), ("Grade 8", lv4(), 500)]
secs = [dict(ev=e, bpm=bpm, length=32, label=l, letter=str(i + 1)) for i, (l, e, bpm) in enumerate(LV)]
build(HERE, secs, "Am", dict(piece="Turkish March 🎹", q="1 finger → Grade 8"), peek_idx=3, gap=0.3, down_every=8)
