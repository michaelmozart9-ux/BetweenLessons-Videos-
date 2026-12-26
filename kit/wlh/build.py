# PRACTICE concept test: "Für Elise: which hand is late?" Beethoven (public domain). Same 4 bars, one hand is delayed:
# round 1 left hand 180 ms late -> round 2 right hand 70 ms late -> round 3 left hand 25 ms late. 1.5 s think beat before each reveal (ANSWER TIME).
# 1.0 s sneak peek of round 3 (no answer). Ends on A minor (loops to the first E).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
S16 = 0.125
# (note, start16, len16, hand)
RH = [("E5",0,1),("D#5",1,1),("E5",2,1),("D#5",3,1),("E5",4,1),("B4",5,1),("D5",6,1),("C5",7,1),("A4",8,2),
      ("C4",11,1),("E4",12,1),("A4",13,1),("B4",14,2),("E4",17,1),("G#4",18,1),("B4",19,1),("C5",20,2),("E4",23,1),("E5",24,1),("D#5",25,1)]
LH = [("A2",8,1),("E3",9,1),("A3",10,1),("E2",14,1),("E3",15,1),("G#3",16,1),("A2",20,1),("E3",21,1),("A3",22,1)]
ROUNDS = [("L", 0.180, "easy"), ("R", 0.070, "hard"), ("L", 0.025, "impossible")]
PLAY = 26 * S16 + 0.25; THINK = 1.5; SHOW = 0.85; RL = PLAY + THINK + SHOW; PEEK = 1.0; T0 = PEEK + 0.1
mix = np.zeros(int(30 * SR), np.float32); notes = []; st = []
def play(t0, late, dl, sec, cut=None, off=0):
    for hand, seq, v in (("R", RH, 0.8), ("L", LH, 0.62)):
        for n, s, l in seq:
            t = t0 + (s - off) * S16 + (dl if hand == late else 0)
            if s < off or (cut is not None and t >= t0 + cut - 0.01): continue
            piano(mix, n, t, l * S16 * 1.15, v); notes.append(dict(m=P(n), t=round(t, 3), d=round(l * S16, 3), s=sec, h=hand, x=s - off))
# sneak peek: round 3 from bar 2 (the first left-hand entry), cut at 1.0 s
play(0.0, "L", 0.025, -1, cut=PEEK, off=8); add(mix, whoosh(0.45), PEEK - 0.2, 0.008)
for r, (late, dl, lab) in enumerate(ROUNDS):
    t0 = T0 + r * RL; st.append(round(t0, 3)); play(t0, late, dl, r)
    for j in range(6): add(mix, tap(), t0 + PLAY + j * 0.25, 0.012)
    add(mix, sparkle(), t0 + PLAY + THINK, 0.004 * (1 + r))
end = T0 + len(ROUNDS) * RL - 0.1
for j, n in enumerate(["A2", "E3", "A3", "C4", "E4", "A4"]): piano(mix, n, end + j * 0.015, 1.4, 0.72); notes.append(dict(m=P(n), t=round(end, 3), d=1.2, s=3, h="L" if j < 3 else "R", x=-1))
add(mix, boom(1.2), end, 0.02)
DUR = round(end + 1.4, 3)
mix = reverb(mix, wet=0.18, dec=0.4)
finish(mix, DUR, HERE, dict(st=st, rl=RL, play=PLAY, think=THINK, peek=PEEK, t0=T0, end=round(end, 3), s16=S16, notes=notes,
       rounds=[dict(h=h, ms=int(round(d * 1000)), lab=l) for h, d, l in ROUNDS]))
print("ok", DUR, "rounds", [round(PLAY,2), THINK, SHOW])
