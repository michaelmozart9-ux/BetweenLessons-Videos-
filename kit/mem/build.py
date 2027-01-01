# PRACTICE NEW concept (hands-on memory test): "Can you remember this? Tap it back from memory."
# Right hand in C position on a table (thumb = 1 ... pinky = 5). Ode to Joy (Beethoven, Symphony 9, 1824, public domain), first line.
# Each level: WATCH (notes + finger numbers) -> YOUR TURN (same length, clicks + ? dots, numbers hidden) -> REVEAL (numbers flip).
# 4 notes -> 8 notes -> 12 notes (faster). Sneak peek 0.9 s of level 3 WATCH (question only, no reveal). Ends on C (loops to the peek's C position).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
mix = np.zeros(int(34 * SR), np.float32)
MEL = ["E4", "E4", "F4", "G4", "G4", "F4", "E4", "D4", "C4", "C4", "D4", "E4"]
FIN = {"C4": 1, "D4": 2, "E4": 3, "F4": 4, "G4": 5}
BASS = ["C3", "G2", "C3"]
def watch(t0, n, u):
    ns = []
    for i in range(n):
        st = t0 + i * u; piano(mix, MEL[i], st, u * .95, .85); ns.append([round(st, 3), P(MEL[i]), round(u * .9, 3)])
        if i % 4 == 0: b = BASS[(i // 4) % 3]; piano(mix, b, st, u * 3.6, .4); ns.append([round(st, 3), P(b), round(u * 3.6, 3)])
    return ns
def turn(t0, n, u):
    for i in range(n): add(mix, click(i % 4 == 0), t0 + i * u, .04)
LV = [dict(n=4, u=.34, lab="4 notes"), dict(n=8, u=.30, lab="8 notes"), dict(n=12, u=.27, lab="12 notes · faster")]
watch(0, 12, .27); PEEK = .9
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .04)
t = PEEK + .08; S = []
for i, L in enumerate(LV):
    n, u = L["n"], L["u"]; w0 = t; ns = watch(w0, n, u); y0 = w0 + n * u + .05; turn(y0, n, u); r0 = y0 + n * u
    add(mix, ding(), r0, .03)
    rl = .8 if i == 2 else .45; S.append(dict(lab=L["lab"], n=n, u=u, w0=round(w0, 3), y0=round(y0, 3), r0=round(r0, 3), end=round(r0 + rl, 3), notes=ns)); t = r0 + rl
END = S[-1]["r0"]; fin = []
for k, nn in enumerate(["C2", "C3", "G3", "C4", "E4", "G4", "C5"]): piano(mix, nn, END + k * .02, 1.6, .8); fin.append([round(END + k * .02, 3), P(nn), 1.3])
add(mix, boom(1.0), END, .015)
mix = reverb(mix, wet=.2, dec=.45)
sys.path.insert(0, os.path.join(HERE, "..", "pitch")); from pitch import pitch
main = mix; mix = np.zeros(int(16 * SR), np.float32); watch(0, 12, .45); watch(5.4, 12, .45); bed = mix; mix = main
mix, PI, DUR = pitch(HERE, mix, round(t, 3), [
    ("Lost it after eight notes?", "Lost it after|8 notes?", "plan"),
    ("Between Lessons gives you one small chunk as the main work, every session.", "One small chunk|every session", "tempo"),
    ("Day one is free. Just tap our name.", "Day 1 is free", "cta")], bed,
    today="Ode to Joy · Week 1 · Day 1", rows=[["Warm-up", "C position, fingers 1–5"], ["Main work", "bars 1–2 · right hand"], ["Run-through", "bars 1–4, once"]], tempo="40%")
a = int(PI['at'] * SR); g = np.ones(len(mix), np.float32); g[:a] = .48; g[a:a + 2400] = np.linspace(.48, 1, 2400); mix = mix * g
_a = int((PI['lines'][0]['st'] - .25) * SR); _pk = float(np.max(np.abs(mix[_a:]))); mix[_a:] = np.tanh(mix[_a:] / _pk * 2.5) / np.tanh(2.5) * _pk
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, end=round(END, 3), fin=fin, mel=[FIN[m] for m in MEL], pitch=PI))
print("ok", DUR, "part1", round(t, 2), [(x["w0"], x["y0"], x["r0"]) for x in S])
