# Für Elise (Beethoven, WoO 59, c. 1810; public domain): Grade 1 vs Grade 8, A section bars 1-8 (both endings of the phrase).
# Beat unit = one 16th note (score is 3/8). G1 = right hand only. G8 = motif in octaves + 32nd-note left-hand arpeggios + bass octaves.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import P
from gx import build
MEL = [("E5",0,1),("D#5",1,1),("E5",2,1),("D#5",3,1),("E5",4,1),("B4",5,1),("D5",6,1),("C5",7,1),("A4",8,3),("C4",11,1),("E4",12,1),("A4",13,1),
       ("B4",14,3),("E4",17,1),("G#4",18,1),("B4",19,1),("C5",20,3),("E4",23,1),
       ("E5",24,1),("D#5",25,1),("E5",26,1),("D#5",27,1),("E5",28,1),("B4",29,1),("D5",30,1),("C5",31,1),("A4",32,3),("C4",35,1),("E4",36,1),("A4",37,1),
       ("B4",38,3),("E4",41,1),("C5",42,1),("B4",43,1),("A4",44,4)]
DOWN = {0, 8, 14, 20, 24, 32, 38, 44}
def g1():
    return [(P(n), b, d * 0.95, 0.62, "R" if b in DOWN else "r") for n, b, d in MEL]
HARM = [(8, 14, "A"), (14, 20, "E"), (20, 24, "A"), (32, 38, "A"), (38, 44, "E"), (44, 48, "A")]
ARP = {"A": [45, 52, 57, 60, 64, 60, 57, 52], "E": [40, 47, 52, 56, 59, 56, 52, 47]}
def g8():
    ev = []
    for n, b, d in MEL:
        m = P(n); acc = "R" if b in DOWN else "r"
        if m >= 69 and not (8 < b < 14 or 32 < b < 38):  # motif + long notes: octave above, third below on long notes
            ev += [(m, b, d * 0.9, 0.78, acc), (m + 12, b, d * 0.9, 0.62, "r")]
        else: ev.append((m + 12, b, d * 0.9, 0.66, acc))  # pickup notes an octave higher (left hand takes the low register)
    for s, e, c in HARM:  # 32nd-note arpeggios under every harmony + bass octave on the downbeat
        root = 45 if c == "A" else 40
        ev += [(root, s, 3, 0.7, "L"), (root + 12, s, 3, 0.6, "L")]
        k = 0; t = s + 0.5
        while t < e - 0.25: ev.append((ARP[c][k % 8], t, 0.45, 0.5, "L")); k += 1; t += 0.5
    for b in (0, 24):  # under the motif: soft E pedal tremolo
        for j in range(16): ev.append(((52, 56)[j % 2], b + j * 0.5, 0.45, 0.38, "L"))
    return ev
secs = [dict(ev=g1(), bpm=280, length=48, label="Grade 1"), dict(ev=g8(), bpm=330, length=48, label="Grade 8")]
build(HERE, secs, "Am", dict(piece="Für Elise 🎹", q="Grade 1 vs Grade 8", peek="Grade 8 👀 wait for it"), peek_idx=1, gap=0.35, down_every=6)
