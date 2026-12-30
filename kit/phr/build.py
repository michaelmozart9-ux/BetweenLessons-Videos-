# PRACTICE (31 Dec, New Year's Eve): "Pat your head, rub your tummy... to Auld Lang Syne. Can you make it to midnight?"
# Auld Lang Syne (traditional Scottish tune, words Burns 1788; public domain), F major, 138 bpm, 8 bars + pickup, 2 bars per level:
# 1 pat your head on the beat (left hand) -> 2 + rub your tummy in circles (right hand, 1 circle / 2 beats)
# -> 3 SWITCH hands every bar -> 4 switch every 2 beats while the countdown runs 8 -> 1 -> "HAPPY 2027" on F (loops).
# Problem shown: two hands doing two different jobs (= piano). Pitch: starts slow + too hard = next session 5% slower.
# Sneak peek: ~1 s of level 4 (no answer).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
BPM = 138; B = 60 / BPM
MEL = [("C4", -1, 1), ("F4", 0, 1.5), ("F4", 1.5, .5), ("F4", 2, 1), ("A4", 3, 1), ("G4", 4, 1.5), ("F4", 5.5, .5), ("G4", 6, 1), ("A4", 7, 1),
       ("F4", 8, 1.5), ("F4", 9.5, .5), ("A4", 10, 1), ("C5", 11, 1), ("D5", 12, 3), ("D5", 15, 1),
       ("C5", 16, 1.5), ("A4", 17.5, .5), ("A4", 18, 1), ("F4", 19, 1), ("G4", 20, 1.5), ("F4", 21.5, .5), ("G4", 22, 1), ("A4", 23, .5), ("G4", 23.5, .5),
       ("F4", 24, 1.5), ("D4", 25.5, .5), ("D4", 26, 1), ("C4", 27, 1), ("F4", 28, 4)]
BASS = {0: ("F2", "C3", "A3"), 1: ("C2", "G2", "E3"), 2: ("F2", "C3", "A3"), 3: ("A#1", "F2", "D3"), 4: ("F2", "C3", "A3"), 5: ("C2", "G2", "E3"), 6: ("A#1", "F2", "D3"), 7: ("F2", "C3", "A3")}
# who pats in each beat of a level: "L" = left hand pats (right rubs), "R" = right pats (left rubs); rub=False in level 1
LV = [dict(lab="pat your head ✋", rub=False, sw=None), dict(lab="+ rub your tummy 🔄", rub=True, sw=None),
      dict(lab="SWITCH hands every bar 🔁", rub=True, sw=4), dict(lab="switch every 2 beats · countdown!", rub=True, sw=2)]
mix = np.zeros(int(34 * SR), np.float32)
def play(t0, i, nb=8, g=1.0, pick=False):
    """level i covers bars 2i, 2i+1 (beats 8i .. 8i+8). t0 = time of the level's first downbeat."""
    L = LV[i]; ev = []; mel = []; b0 = 8 * i
    for nm, b, d in MEL:
        if (b0 <= b < b0 + nb) or (pick and b == b0 - 1):
            tt = t0 + (b - b0) * B; piano(mix, nm, tt, d * B * 1.05, .85 * g); mel.append(dict(t=round(tt, 3), m=P(nm), d=round(d * B, 3)))
    for bar in range(2):
        if bar * 4 >= nb: break
        for k, nm in enumerate(BASS[2 * i + bar]): piano(mix, nm, t0 + bar * 4 * B + k * .01, 4 * B, .42 * g)
    for k in range(nb):
        tt = t0 + k * B; who = "L" if L["sw"] is None or (k // L["sw"]) % 2 == 0 else "R"
        sw = L["sw"] is not None and k > 0 and k % L["sw"] == 0
        add(mix, tap(), tt, .045 * g); add(mix, kick(140, 60, .12), tt, .05 * g)
        if sw: add(mix, pop(1300), tt, .05)
        ev.append(dict(t=round(tt, 3), who=who, sw=sw, cd=(8 - k) if i == 3 else 0))
    return ev, mel
PEEK = 1.0
pk, pkm = play(0, 3, nb=2)
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .03)
t = PEEK + .1 + B; S = []   # leave room for the pickup note
for i, L in enumerate(LV):
    st = t; ev, mel = play(st, i, pick=(i == 0)); t = st + 8 * B
    S.append(dict(lab=L["lab"], st=round(st - (B if i == 0 else 0), 3), b0=round(st, 3), rub=L["rub"], sw=L["sw"], ev=ev, mel=mel))
END = t
fin = []
for j, n in enumerate(["F2", "C3", "F3", "A3", "C4", "F4", "A4", "C5", "F5"]): piano(mix, n, END + j * .02, 1.8, .75); fin.append(dict(t=round(END + j * .02, 3), m=P(n), d=1.8))
add(mix, boom(1.2), END, .02); add(mix, sparkle(5, 9, 1.4), END + .05, .03)
mix = reverb(mix, wet=.2, dec=.45)
sys.path.insert(0, os.path.join(HERE, "..", "pitch")); from pitch import pitch
main = mix; mix = np.zeros(int(16 * SR), np.float32); play(0, 0, g=.6); play(8 * B, 1, g=.6); play(16 * B, 0, g=.6); bed = mix; mix = main
mix, PI, DUR = pitch(HERE, mix, round(END + .5, 3), [
    ("Two jobs at once? That's piano.", "Two hands,|two jobs = piano", "plan"),
    ("Between Lessons starts you slow. Too hard? The next session goes five percent slower.", "Too hard?|next session −5%", "tempo"),
    ("Day one is free. Just tap our name.", "Day 1 is free", "cta")], bed,
    today="Hands together · Week 1 · Day 1", rows=[["Warm-up", "each hand alone"], ["Main work", "hands together · slow"], ["Run-through", "play it once, no stopping"]], tempo="40%", speed=1.15)
PI["tap"] = "hard"
mix[: int((PI['lines'][0]['st'] - .25) * SR)] *= 0.5
_a = int((PI['lines'][0]['st'] - .25) * SR); _pk = float(np.max(np.abs(mix[_a:]))); mix[_a:] = np.tanh(mix[_a:] / _pk * 2.5) / np.tanh(2.5) * _pk  # voice compression
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, peekev=pk, peekmel=pkm, beat=round(B, 4), end=round(END, 3), fin=fin, pitch=PI))
print("ok", DUR, [x["st"] for x in S], END)
