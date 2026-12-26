# 3D falling notes (f3/): "How LOW can you sing?" physical self-test (sing format: Queen of the Night 1.8k, 22 Dec; this is the low mirror).
# Levels: C4 -> G3 -> C3 -> G2 -> D2 (Osmin's famous low D, Mozart, Die Entfuehrung aus dem Serail, 1782, aria "O, wie will ich triumphieren").
# Each level: a held synth "ooh" (pink bar, not a real singer) + piano pulses (gold glove). Sneak peek of D2 first. Ends on D (loops to the D2 glimpse).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
def ooh(m, d):                                  # synth "ooh": harmonics shaped by dark vowel formants + gentle vibrato
    f0 = 440 * 2 ** ((m - 69) / 12); t = T(d); vib = 1 + .006 * np.sin(2 * np.pi * 5.2 * t) * np.clip(t / .4, 0, 1)
    ph = 2 * np.pi * np.cumsum(f0 * vib) / SR; y = np.zeros(len(t))
    for h in range(1, 40):
        f = f0 * h
        if f > 6000: break
        a = sum(g / (1 + ((f - c) / b) ** 2) for c, b, g in [(380, 120, 1), (800, 160, .45), (2600, 300, .12)]) + (.6 if h == 1 else .02 / h)
        y += a * np.sin(h * ph)
    y /= np.sqrt(np.mean(y ** 2)); env = np.clip(t / .08, 0, 1) * np.clip((d - t) / .15, 0, 1)
    return (y * env).astype(np.float32)
LV = [("C4", "middle C", "easy 😌"), ("G3", "still easy?", "going down…"), ("C3", "getting deep", "chest voice 💪"), ("G2", "bass singers only", "can you still hear yourself?"), ("D2", "Osmin's low D 🎭", "Mozart wrote this for a bass, 1782")]
PK = 1.1; HOLD = 3.3; notes = []; mix = np.zeros(int(30 * SR), np.float32)
def level(i, t0, d, sec, glimpse=False):
    n, _, _ = LV[i]; m = P(n)
    notes.append(dict(m=m, t=round(t0, 4), d=round(d - .25, 4), rel=round(t0 + d - .2, 4), h="V", v=.8, sec=sec))
    add(mix, ooh(m, d - .15), t0 + .02, .05 * (1.15 if m < 45 else 1))
    q = .42 if not glimpse else .275                       # piano pulses: root + fifth an octave up
    k = 0; tt = t0
    while tt < t0 + d - .3:
        x = m + (12 if k % 2 else 7 + 12) if m < 50 else m + (12 if k % 2 else 7)
        for mm in ([m, x] if k % 2 == 0 else [x]):
            if 36 <= mm <= 84: notes.append(dict(m=mm, t=round(tt, 4), d=round(q * .7, 4), rel=round(tt + q * .8, 4), h="1", v=.6 if mm == m else .45, sec=sec))
        k += 1; tt += q
level(4, 0, PK, "pk", True)
st = []; t = PK
for i in range(5): st.append(t); level(i, t, HOLD + (.4 if i == 4 else 0), f"s{i + 1}"); t += HOLD + (.4 if i == 4 else 0)
E = t; DUR = round(E + 1.8, 3)
for j, n in enumerate(["D2", "A2", "D3", "F#3", "A3", "D4", "F#4", "A4"]):
    notes.append(dict(m=P(n), t=round(E + j * .03, 4), d=1.6, rel=DUR, h="1" if j > 2 else "V", v=.8, sec="s5"))
add(mix, ooh(P("D3"), 1.5), E + .02, .03)
ids = ["pk", "s1", "s2", "s3", "s4", "s5"]; sts = [0] + st
sky = dict(pk=("#3A0640", "#D8264E"), s1=("#0B3A5A", "#1FA3C8"), s2=("#123A5A", "#1F8FA8"), s3=("#2E1470", "#8A4BE0"), s4=("#4A1060", "#D0408C"), s5=("#3A0640", "#E8264E"))
cx = lambda n: -3.29 + (((P(n) - 36) // 12) * 7 + {0: 0, 2: 1, 4: 2, 5: 3, 7: 4, 9: 5, 11: 6}[(P(n) - 36) % 12]) * .235
cams = {k: [[cx(LV[i][0]) + 1.0, 3.4, 8.0, 1.8], [cx(LV[i][0]) + .85, 3.6, 8.6, 1.9]] for i, k in [(4, "pk"), (0, "s1"), (1, "s2"), (2, "s3"), (3, "s4")]}
cams["s5"] = [[cx("D2") + 1.0, 3.3, 7.6, 1.7], [cx("D2") * .5 + .6, 4.4, 10.8, 2.4]]
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 5 else DUR, 4), sky=sky[k], cam=cams[k]) for i, k in enumerate(ids)]
pn = render([dict(n) for n in notes if n["h"] == "1"], DUR, {s["id"]: (DUR if s["id"] == "s5" else s["end"] + .08) for s in secs}); L = min(len(mix), len(pn)); mix[:L] += pn[:L] * .8
add(mix, whoosh(.4), PK - .3, .05); add(mix, boom(.8), PK, .02)
for x in st[1:4]: add(mix, whoosh(.35), x - .25, .02)
add(mix, riser(.9), st[4] - .9, .03); add(mix, boom(), st[4], .07); add(mix, boom(), E, .1)
master(reverb(mix, wet=.22, dec=.4), DUR, f"{HERE}/audio.wav", fade=.5)
r = lambda x: round(x, 3)
ui = dict(plan=dict(at=r(E + .15), top=720, scale=.62, day='Week 1 · Day 1 · 20 min', piece='Your piece', sub='any grade', chips=['Warm-up first', 'Hands separate'], mins=[5, 10, 5], tempo=40, bpm=48, milestone='One milestone a week'),
  chord=r(E), colors={"V": "#FF5FA2", "1": "#FFD23F"}, noglove=["V"],
  head=[dict(t=0, html="How <b>LOW</b> can<br>you sing? 🎤"), dict(t=r(st[0]), html="Sing along 🎤<br><b>hold it</b>")] + [dict(t=r(st[i]), html=f"Level {i + 1}:<br><b>{LV[i][1]}</b>") for i in range(1, 5)] + [dict(t=r(E), html="")],
  num=[dict(t=0, html="D2 👀", color="#FF5FA2")] + [dict(t=r(st[i]), html=LV[i][0], color="#FF8FC0") for i in range(5)] + [dict(t=r(E), html="")],
  line=[dict(t=0, html="")] + [dict(t=r(st[i] + .5), html=LV[i][2]) for i in range(5)] + [dict(t=r(E), html="")],
  flash=[[r(PK), .15], [r(st[4]), .15], [r(E), .15]],
  punch=[[0, .06], [r(PK), .06]] + [[r(x), .05 + .02 * i] for i, x in enumerate(st[1:])] + [[r(E), .2]])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "E", r(E), len(notes), min(n["m"] for n in notes), max(n["m"] for n in notes))
