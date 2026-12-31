# PRACTICE NEW concept (hands-on): "Oom-pah-pah: can your LEFT hand play a waltz?" tap on a table: FIST = bass (beat 1), 2 FINGERS = chord (beats 2 + 3).
# The Blue Danube (Johann Strauss II, 1866, public domain; played every 1 January at the Vienna New Year's Concert). D major, 3/4.
# 1 oom only (beat 1) -> 2 oom-pah-pah -> 3 Vienna tempo -> 4 the bass JUMPS (root / fifth). Sneak peek 1 s of level 4. Ends on D chord (loops to the first D).
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
mix = np.zeros(int(32 * SR), np.float32)
def unit(x, p1, p2, pick):  # 12 beats: X1 X2 X3 (X3 held) | . P1 P1 | . P2 P2+pickup
    return [(x[0], 0, 1), (x[1], 1, 1), (x[2], 2, 3), (p1, 7, 1), (p1, 8, 1), (p2, 10, 1), (p2, 11, 1), (pick, 11, 1)]
U = [unit(["D4", "F#4", "A4"], "A5", "F#5", "D4"), unit(["D4", "F#4", "A4"], "A5", "G5", "C#4"),
     unit(["C#4", "E4", "B4"], "B5", "G5", "C#4"), unit(["C#4", "E4", "B4"], "B5", "F#5", "D4")]
HAR = [["D", "D", "D", "D"], ["D", "D", "D", "A7"], ["A7", "A7", "A7", "A7"], ["A7", "A7", "A7", "A7"]]
CH = {"D": ("D3", "A2", ["F#3", "A3", "D4"]), "A7": ("A2", "E2", ["G3", "C#4", "E4"])}
TAP = None
def thud(heavy):
    t = T(.12); return (np.sin(2 * np.pi * (90 if heavy else 180) * t) * np.exp(-t * (40 if heavy else 70))).astype(np.float32)
def level(t0, B, i, mode):
    ns = []; mel = []
    for n, b, d in U[i]: st = t0 + b * B; piano(mix, n, st, d * B * .92, .74); ns.append([round(st, 3), P(n), round(d * B * .92, 3)])
    for bar in range(4):
        root, fifth, ch = CH[HAR[i][bar]]; bt = t0 + bar * 3 * B
        bass = fifth if (mode == 4 and bar % 2 == 1) else root
        piano(mix, bass, bt, B * .9, .58); ns.append([round(bt, 3), P(bass), round(B * .9, 3)]); add(mix, thud(True), bt, .05)
        if mode >= 2:
            for j in (1, 2):
                for n in ch: piano(mix, n, bt + j * B, B * .45, .34); ns.append([round(bt + j * B, 3), P(n), round(B * .45, 3)])
                add(mix, thud(False), bt + j * B, .03)
    return ns
LV = [dict(lab="oom", bpm=170, mode=1), dict(lab="oom-pah-pah", bpm=180, mode=2), dict(lab="Vienna speed", bpm=210, mode=3), dict(lab="bass JUMPS 😵", bpm=240, mode=4)]
B4 = 60 / LV[3]["bpm"]; level(0, B4, 3, 4); PEEK = 1.0
mix[int(PEEK * SR):] = 0; add(mix, whoosh(.35), PEEK - .3, .04)
t = PEEK + .08; S = []
for i, L in enumerate(LV):
    B = 60 / L["bpm"]; st = t; ns = level(st, B, i, L["mode"]); t = st + 12 * B
    S.append(dict(lab=L["lab"], bpm=L["bpm"], mode=L["mode"], st=round(st, 3), end=round(t, 3), beat=round(B, 4), notes=ns))
    if i < 3: t += .1
END = t; fin = []
for k, n in enumerate(["D2", "D3", "A3", "D4", "F#4", "A4", "D5"]): piano(mix, n, END + k * .02, 1.8, .82); fin.append([round(END + k * .02, 3), P(n), 1.4])
add(mix, boom(1.0), END, .015)
mix = reverb(mix, wet=.2, dec=.45)
sys.path.insert(0, os.path.join(HERE, "..", "pitch")); from pitch import pitch
main = mix; mix = np.zeros(int(16 * SR), np.float32); level(0, .45, 0, 2); level(5.4, .45, 1, 2); level(10.8, .45, 0, 2); bed = mix; mix = main
mix, PI, DUR = pitch(HERE, mix, round(END + .5, 3), [
    ("Left hand lost the waltz?", "Left hand|lost the waltz?", "plan"),
    ("Between Lessons makes it the main work: left hand alone, then one run-through.", "Left hand alone,|then together", "tempo"),
    ("Day one is free. Just tap our name.", "Day 1 is free", "cta")], bed,
    today="Blue Danube · Week 1 · Day 1", rows=[["Warm-up", "oom-pah-pah on D and A"], ["Main work", "left hand alone · bars 1–8"], ["Run-through", "both hands, once"]], tempo="40%")
a = int(PI['at'] * SR); g = np.ones(len(mix), np.float32); g[:a] = .6; g[a:a + 2400] = np.linspace(.6, 1, 2400); mix = mix * g  # voice clearly over the music
_a = int((PI['lines'][0]['st'] - .25) * SR); _pk = float(np.max(np.abs(mix[_a:]))); mix[_a:] = np.tanh(mix[_a:] / _pk * 2.5) / np.tanh(2.5) * _pk  # voice compression
finish(mix, DUR, HERE, dict(levels=S, peek=PEEK, end=round(END, 3), fin=fin, pitch=PI))
print("ok", DUR, [(x["st"], x["end"]) for x in S], END)
