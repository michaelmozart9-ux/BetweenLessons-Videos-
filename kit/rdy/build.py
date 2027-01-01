# PROMO 3D falling notes (f3/): "Played it 41 times. Is it good enough yet?" Problem: you never know when to move on, so you loop the same bars forever.
# Fix with REAL features: every session has a tempo target (% + BPM); one milestone per week; "too easy" = next session 5% faster.
# The numbers (60% = 54 BPM of 90, the milestone text) are an EXAMPLE plan (card says "Example plan"); "attempt 41" is labelled Illustration.
# Pachelbel, Canon in D (c. 1680, public domain): upper line D C# B A G F# G E (quarters) over the ground bass D A B F# G D G A.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
def nt(m, t, d, h, sec, v=.7): notes.append(dict(m=int(P(m) if isinstance(m, str) else m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=v, sec=sec))
TOP = ["D5", "C#5", "B4", "A4", "G4", "F#4", "G4", "E4"]
BASS = ["D3", "A2", "B2", "F#2", "G2", "D2", "G2", "A2"]
MID = [["F#3", "A3"], ["E3", "A3"], ["F#3", "B3"], ["C#3", "F#3"], ["D3", "G3"], ["F#3", "A3"], ["D3", "G3"], ["E3", "A3"]]
def canon(t0, q, idx, sec, v=.76, wrong=None, lh=True, h="1"):
    t = t0
    for k, i in enumerate(idx):
        m = P(TOP[i]) + (1 if wrong == k else 0); nt(m, t, q * .92, "X" if wrong == k else h, sec, v)
        if lh: nt(BASS[i], t, q * .95, "L", sec, .56); [nt(x, t, q * .9, "L", sec, .36) for x in MID[i]]
        t += q
    return t
PK = 1.1
# glimpse: milestone moment, full line at speed (no quiz)
canon(0, .16, range(7), "pk", .8)
st = []; t = PK
st.append(t); canon(t, .5, range(6), "s1", .74, wrong=5); t += 6 * .5 + .25            # attempt 41: stops at the wrong F# -> G
st.append(t); THINK = 1.6; t += THINK
st.append(t); t = canon(t + .1, 60 / 54, range(4), "s2", .72) + .05                          # 60% = 54 BPM: D C# B A
st.append(t); t = canon(t + .05, 60 / 58.5, range(4, 8), "s3", .74) + .05                      # too easy -> next session +5%: 65% = 58.5 BPM
st.append(t); T4 = t; t = canon(t + .05, 60 / 90, range(6), "s4", .8)                  # milestone at 100% (90 BPM), quarters
END = t
for n in ("D3", "A3", "D4", "F#4", "A4", "D5"): nt(n, END, 1.5, "L" if P(n) < 60 else "1", "s4", .76)
DUR = round(END + 1.6, 3)
ids = ["pk", "s1", "th", "s2", "s3", "s4"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(sts[i + 1] if i + 1 < len(sts) else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s4" else s["end"] + .05) for s in secs})
add(mix, whoosh(.4), PK - .3, .05); add(mix, scratch(.35), st[1] - .25, .04)
for k in range(3): add(mix, click(True), st[1] + .1 + k * .5, .07)
for a in st[2:]: add(mix, ding(f=1318.5, d=.8), a, .015)
add(mix, sparkle(), T4, .02); add(mix, sparkle(), END, .03); add(mix, boom(1.2), END, .02)
master(reverb(mix, wet=.26, dec=.6), DUR, f"{HERE}/audio.wav", fade=.4)
sky = dict(pk=("#3A2A06", "#E8A20E"), s1=("#3A0612", "#E8264E"), th=("#160A3A", "#4A2AA8"), s2=("#0B2A5A", "#3FA9FF"), s3=("#123A1A", "#3FBF5A"), s4=("#3A2A06", "#E8A20E"))
cams = dict(pk=[[.2, 3.2, 7.2, 1.6], [.1, 3.4, 7.6, 1.7]], s1=[[.4, 3.0, 6.8, 1.5], [.2, 3.2, 7.2, 1.6]], th=[[0, 4.0, 9.8, 2.2], [0, 4.2, 10.2, 2.3]],
            s2=[[.6, 3.2, 7.0, 1.6], [.4, 3.0, 6.6, 1.5]], s3=[[.0, 3.2, 7.2, 1.6], [.2, 3.0, 6.8, 1.5]], s4=[[.2, 3.2, 7.4, 1.6], [.1, 4.0, 9.4, 2.2]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
ui = dict(chord=r(END + .15), colors={"1": "#FFD23F", "L": "#B48CFF", "X": "#FF3B4E"}, noglove=["X"],
  head=[dict(t=0, html="Is it <b>good enough</b><br>yet? 🤔"), dict(t=r(st[0]), html="Canon in D,<br>attempt <b>41</b>…"), dict(t=r(st[1]), html="when do you<br><b>move on</b>?"),
        dict(t=r(st[2]), html="B · when you hit<br>today's <b>tempo target</b>"), dict(t=r(st[3]), html="too easy? next<br>session <b>+5%</b>"), dict(t=r(T4), html="week 1 <b>milestone</b> ✅<br>move on!"), dict(t=r(END), html="")],
  num=[dict(t=0, html="")] + [dict(t=r(st[1] + .1 + k * .5), html=str(3 - k), color="#FFFFFF") for k in range(3)] + [dict(t=r(st[2]), html="")],
  line=[dict(t=0, html="Canon in D (Pachelbel) 🎻"), dict(t=r(st[0] + .02), html="again… and again (Illustration)"),
        dict(t=r(st[1] + .02), html="A: when it feels right · B: a target 👇"), dict(t=r(st[2] + .02), html="60% · 54 BPM, clean = done for today"),
        dict(t=r(st[3] + .02), html="60% → 65% · 59 BPM"), dict(t=r(T4 + .02), html="one milestone a week, then the next part"), dict(t=r(END), html="")],
  flash=[[r(a), .08] for a in st[2:]] + [[r(END), .12]], punch=[[0, .04], [r(st[0] + 5 * .5), .1]] + [[r(a), .06] for a in st[2:]] + [[r(END), .14]],
  plan=dict(at=r(st[2] + .3), out=r(END), top=330, scale=.62, dx=240, day='Week 1 · Day 3 · 30 min', piece='Canon in D', sub='Johann Pachelbel', chips=['Right hand', 'Upper line'], mins=[5, 15, 10], tempo=60, bpm=54, milestone='Upper line at 100% · 90 BPM'))
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "END", r(END), len(notes), min(n["m"] for n in notes))
