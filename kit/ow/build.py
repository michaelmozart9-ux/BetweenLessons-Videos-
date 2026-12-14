# "Spot the wrong note: Ode to Joy" 4 rounds, each wrong note subtler
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
MEL = [64, 64, 65, 67, 67, 65, 64, 62]
ROUNDS = [(3, 72, "easy"), (5, 69, "medium"), (1, 65, "hard"), (6, 63, "impossible")]  # (index, wrong midi, label)
NOTE, PLAY = 0.27, 8 * 0.27; GUESS, SHOW = 0.9, 0.75; RL = PLAY + GUESS + SHOW
DUR = len(ROUNDS) * RL + 1.3
mix = np.zeros(int((DUR + 1) * SR), np.float32); st = []
for r, (wi, wm, lab) in enumerate(ROUNDS):
    t0 = r * RL; st.append(round(t0, 3))
    for j, m in enumerate(MEL): piano(mix, wm if j == wi else m, t0 + j * NOTE, NOTE * 1.15, 0.8)
    for j in range(3): add(mix, tap(), t0 + PLAY + j * 0.3, 0.35)
    piano(mix, MEL[wi], t0 + PLAY + GUESS, SHOW, 0.8)
for m in [48, 55, 64]: piano(mix, m, len(ROUNDS) * RL, 1.3, 0.55)
mix = reverb(mix, wet=0.15, dec=0.3)
finish(mix, DUR, HERE, dict(st=st, rl=RL, note=NOTE, play=PLAY, guess=GUESS, rounds=[dict(i=i, w=w, lab=l) for i, w, l in ROUNDS]))
print("ok", round(DUR, 2))
