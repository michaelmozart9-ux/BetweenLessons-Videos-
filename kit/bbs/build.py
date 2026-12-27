# 3D falling notes (f3/): Flight of the Bumblebee (Rimsky-Korsakov, The Tale of Tsar Saltan, 1900, public domain) at 4 speeds.
# Speeds format (Mountain King speeds 1.8k, 19 Dec). 1.0 s glimpse of 200% -> 50% -> 100% (real speed) -> 150% -> 200% -> A minor chord (loops to the glimpse).
# PACING: 4 levels x 4.0 s, no quiz (self-assessment "where do you drop out?") so no think beat.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
# main theme, 16ths: E D# D C# D C# C B | C C# D D# E F E D# | E D# D C# C F E D# | E D# D C# C C# D D#
TH = ("E5 D#5 D5 C#5 D5 C#5 C5 B4 C5 C#5 D5 D#5 E5 F5 E5 D#5 "
      "E5 D#5 D5 C#5 C5 F5 E5 D#5 E5 D#5 D5 C#5 C5 C#5 D5 D#5").split()
BASE = 0.1                      # 100% = one 16th every 0.1 s (quarter = 150)
SP = [(50, "50%", "easy 😌"), (100, "100%", "real speed 🐝"), (150, "150%", "still with it?"), (200, "200%", "😵‍💫")]
PK = 1.0; LV = 4.0; notes = []
def play(t0, d, pct, sec, v=.75):
    q = BASE * 100 / pct; k = 0
    while k * q < d - .02:
        t = t0 + k * q; m = P(TH[k % 32])
        notes.append(dict(m=m, t=round(t, 4), d=round(q * .8, 4), rel=round(t + q * .95, 4), h="1", v=v, sec=sec))
        if k % 4 == 0:          # left hand: A2 on the beat, A minor chord on the off-beat 8th
            notes.append(dict(m=P("A2"), t=round(t, 4), d=round(q * 1.6, 4), rel=round(t + q * 1.8, 4), h="L", v=v * .8, sec=sec))
            if t + 2 * q < t0 + d - .02:
                for n in ("E3", "A3", "C4"): notes.append(dict(m=P(n), t=round(t + 2 * q, 4), d=round(q * 1.4, 4), rel=round(t + 3.6 * q, 4), h="L", v=v * .55, sec=sec))
        k += 1
    return k
play(0, PK, 200, "pk", .85)
st = []; t = PK
for i, (pct, _, _) in enumerate(SP):
    st.append(t); d = LV + (.4 if i == 3 else 0); n = play(t, d, pct, f"s{i + 1}", .66 + .06 * i); t += d
    print(SP[i][1], "notes/s", round(10 * pct / 100, 1), "notes", n)
E = t; DUR = round(E + 1.7, 3)
for j, n in enumerate(["A2", "E3", "A3", "C4", "E4", "A4", "C5", "E5"]):
    notes.append(dict(m=P(n), t=round(E + j * .025, 4), d=1.6, rel=DUR, h="L" if j < 3 else "1", v=.85, sec="s4"))
ids = ["pk", "s1", "s2", "s3", "s4"]; sts = [0] + st
sky = dict(pk=("#3A0640", "#E8A20E"), s1=("#0B3A5A", "#1FA3C8"), s2=("#123A1A", "#3FBF5A"), s3=("#3A2A06", "#E8A20E"), s4=("#3A0640", "#E8264E"))
cams = dict(pk=[[.9, 3.0, 7.0, 1.6], [.8, 3.2, 7.6, 1.7]], s1=[[.6, 3.6, 8.8, 2.0], [.7, 3.8, 9.2, 2.1]], s2=[[.7, 3.5, 8.4, 1.9], [.8, 3.4, 8.0, 1.8]],
            s3=[[.8, 3.2, 7.6, 1.7], [.9, 3.0, 7.0, 1.6]], s4=[[.9, 2.9, 6.6, 1.5], [.2, 4.4, 11.0, 2.5]])
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 4 else DUR, 4), sky=sky[k], cam=cams[k]) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s4" else s["end"] + .06) for s in secs})
add(mix, whoosh(.4), PK - .3, .05); add(mix, boom(.8), PK, .02)
for x in st[1:3]: add(mix, whoosh(.35), x - .25, .02)
add(mix, riser(.9), st[3] - .9, .03); add(mix, boom(), st[3], .07); add(mix, boom(), E, .11)
master(reverb(mix, wet=.18, dec=.32), DUR, f"{HERE}/audio.wav", fade=.5)
r = lambda x: round(x, 3)
ui = dict(plan=dict(at=r(st[3] + 1.6), top=720, scale=.6, day='Week 1 · Day 1 · 30 min', piece='Flight of the Bumblebee', sub='Rimsky-Korsakov', chips=['Bars 1–4', 'Right hand'], mins=[5, 20, 5], tempo=40, bpm=60, milestone='One milestone a week'),
  chord=r(E), colors={"1": "#FFD23F", "L": "#4CC3FF"},
  head=[dict(t=0, html="Flight of the<br><b>Bumblebee</b> 🐝"), dict(t=r(st[0]), html="Where do <b>you</b><br>drop out?")] + [dict(t=r(st[i]), html=f"Speed {i + 1} of 4") for i in range(1, 4)] + [dict(t=r(E), html="")],
  num=[dict(t=0, html="200% 👀", color="#FF5A5A")] + [dict(t=r(st[i]), html=SP[i][1], color=["#7DD8FF", "#7DFF9B", "#FFD23F", "#FF5A5A"][i]) for i in range(4)] + [dict(t=r(E), html="")],
  line=[dict(t=0, html="")] + [dict(t=r(st[i] + .4), html=SP[i][2] + f" · {int(10 * SP[i][0] / 100)} notes a second") for i in range(4)] + [dict(t=r(st[3] + 1.5), html="")],
  flash=[[r(PK), .12], [r(st[3]), .15], [r(E), .15]],
  punch=[[0, .06], [r(PK), .06]] + [[r(x), .05 + .03 * i] for i, x in enumerate(st[1:])] + [[r(st[3] + b * .4), .04] for b in range(1, 11)] + [[r(E), .2]])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "E", r(E), len(notes), min(n["m"] for n in notes), max(n["m"] for n in notes))
