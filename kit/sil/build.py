# PRACTICE (30 Dec): "Canon in D: can you keep the beat when the music STOPS?" Tap the beat on a table; the music drops out
# for 2 -> 4 -> 8 beats, then comes back exactly on the beat: were you still on it? Pachelbel, Canon in D (c. 1680, public domain).
# Problem shown: losing / rushing the pulse with no click. Pitch: tempo target + built-in metronome every session.
# Sneak peek: 0.6 s of music then the level-3 silence (no answer). Ends on D major (loops to the first D).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
BPM = 120; B = 60 / BPM
BASS = ["D3", "A2", "B2", "F#2", "G2", "D2", "G2", "A2"]
TOP = ["F#5", "E5", "D5", "C#5", "B4", "A4", "B4", "C#5"]
MID = [["A3", "D4"], ["A3", "C#4"], ["B3", "D4"], ["A3", "C#4"], ["B3", "D4"], ["A3", "D4"], ["B3", "D4"], ["A3", "C#4"]]
mix = np.zeros(int(32 * SR), np.float32)
def beat(t0, k, v=1.0):
    i = k % 8; ns = []
    for n, g in [(BASS[i], .7), (TOP[i], .62)] + [(m, .32) for m in MID[i]]:
        piano(mix, n, t0, B * .95, g * v); ns.append([round(t0, 3), P(n), round(B * .9, 3)])
    add(mix, click(i % 4 == 0), t0, .05); return ns
# levels: play beats, silent beats, return beats
LV = [dict(lab="2 beats of silence", play=4, sil=2, back=2), dict(lab="4 beats of silence", play=2, sil=4, back=2), dict(lab="8 beats of silence", play=2, sil=8, back=2)]
PEEK = 1.05
pk = []
for k in range(2): pk += beat(k * B, k + 6)
mix[int(2 * B * SR * .98):] = 0
t = PEEK + .1; add(mix, whoosh(.35), PEEK - .3, .03); S = []
k = 0
for i, L in enumerate(LV):
    st = t; ns = []; beats = []
    for j in range(L["play"] + L["sil"] + L["back"]):
        bt = st + j * B; beats.append(round(bt, 3)); on = j < L["play"] or j >= L["play"] + L["sil"]
        if on: ns += beat(bt, k, .9 + .05 * i)
        k += 1
    t = st + len(beats) * B
    S.append(dict(lab=L["lab"], st=round(st, 3), end=round(t, 3), beat=B, play=L["play"], sil=L["sil"], back=L["back"], beats=beats, notes=ns,
                  silst=round(st + L["play"] * B, 3), ret=round(st + (L["play"] + L["sil"]) * B, 3)))
    if i < 2: t += .15; k = 0
END = t
fin = []
for j, n in enumerate(["D2", "D3", "A3", "D4", "F#4", "A4", "D5"]): piano(mix, n, END + j * .02, 1.6, .8); fin.append([round(END + j * .02, 3), P(n), 1.2])
add(mix, boom(1.0), END, .015)
mix = reverb(mix, wet=.2, dec=.45)
sys.path.insert(0, os.path.join(HERE, "..", "pitch")); from pitch import pitch
main = mix; mix = np.zeros(int(16 * SR), np.float32)
for j in range(24): beat(j * B, j, .8)
bed = mix; mix = main
mix, PI, DUR = pitch(HERE, mix, round(END + .5, 3), [
    ("Rushing when the click stops?", "Rushing when|the click stops?", "plan"),
    ("Between Lessons sets a tempo target, with a metronome, every session.", "A tempo target|every session", "tempo"),
    ("Day one is free. Just tap our name.", "Day 1 is free", "cta")], bed,
    today="Canon in D · Week 1 · Day 1", rows=[["Warm-up", "tap the beat with the metronome"], ["Main work", "bars 1–4 · tempo target"], ["Run-through", "play it once, no stopping"]], tempo="40%", speed=1.12)
mix[: int((PI['lines'][0]['st'] - .25) * SR)] *= 0.7
_a = int((PI['lines'][0]['st'] - .25) * SR); _pk = float(np.max(np.abs(mix[_a:]))); mix[_a:] = np.tanh(mix[_a:] / _pk * 2.5) / np.tanh(2.5) * _pk  # voice compression
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, peeknotes=pk, end=round(END, 3), fin=fin, pitch=PI))
print("ok", DUR, [x["st"] for x in S], END)
