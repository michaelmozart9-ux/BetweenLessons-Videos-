# 3D falling notes (f3/): "This note goes UP forever. Does it?" (idea bank #11). Shepard scale on real piano samples.
# Fact: Roger N. Shepard, "Circularity in judgments of relative pitch", J. Acoust. Soc. Am. 36 (1964) 2346-2353 (Wikipedia "Pitch circularity").
# How: every step plays the same pitch class in 5 octaves (C2..C6); loud in the middle, quiet at the edges (bell curve), so 12 semitone steps up
# land exactly on the notes you started with. Step 25 = step 1. Ends on the C step = the first note of the glimpse (loops).
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
notes = []
def nt(m, t, d, h, sec, v=.7): notes.append(dict(m=int(m), t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=round(v, 3), sec=sec))
OCT = "abcde"
def shep(s, t, d, sec, gain=1.0):
    p = s % 12
    for k in range(5):
        m = 36 + p + 12 * k
        if m > 84: continue
        w = np.exp(-0.5 * ((m - 60) / 9.0) ** 2)
        nt(m, t, d, OCT[k], sec, max(.05, .9 * gain * w ** .67))
PK = 1.1
for s in range(12): shep(s, s * .09, .12, "pk", .9)
shep(0, 12 * .09, PK - 12 * .09 - .03, "pk", .9)
st = [PK]; t = PK
# s1: a normal scale C4 -> C5: it ends HIGHER
for i, m in enumerate([60, 62, 64, 65, 67, 69, 71, 72]): nt(m, t + i * .4, .42 if i < 7 else .8, "c", "s1", .72)
t += 3.6; st.append(t)
# s2: Shepard steps 1-12 (0.4 s)
S2 = t
for s in range(12): shep(s, t + s * .4, .46, "s2")
t += 12 * .4 + .05; st.append(t)
# s3: steps 13-24, a bit faster (0.34 s)
S3 = t
for s in range(12, 24): shep(s, t + (s - 12) * .34, .4, "s3")
t += 12 * .34 + .05; st.append(t)
# s4: think beat (step 25 vs step 1)
THINK = 1.8; t += THINK; REV = t; st.append(t)
# s5: reveal: step 1 and step 25 back to back = the same 5 keys
shep(0, REV, .9, "s5"); shep(24, REV + 1.0, 1.6, "s5", 1.05)
DUR = round(REV + 2.9, 3)
ids = ["pk", "s1", "s2", "s3", "s4", "s5"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 5 else DUR, 4)) for i, k in enumerate(ids)]
mix = render([dict(n) for n in notes], DUR, {s["id"]: (DUR if s["id"] == "s5" else s["end"] + .06) for s in secs})
add(mix, whoosh(.4), PK - .3, .05)
for x in st[:2]: add(mix, kick(), x, .006)
for k in range(3): add(mix, click(True), st[3] + .15 + k * .55, .07)
add(mix, riser(.9), REV - .9, .025); add(mix, boom(1.4), REV + 1.0, .035); add(mix, ding(), REV + 1.02, .02)
master(reverb(mix, wet=.26, dec=.6), DUR, f"{HERE}/audio.wav", fade=.4)
sky = dict(pk=("#3A0640", "#E8264E"), s1=("#123A1A", "#3FBF5A"), s2=("#0B1A4A", "#3FA9FF"), s3=("#3A0640", "#E8264E"), s4=("#160A3A", "#8A4BE0"), s5=("#3A2A06", "#E8A20E"))
cams = dict(pk=[[0, 4.0, 10.0, 2.3], [0, 4.3, 10.8, 2.5]], s1=[[.4, 2.8, 6.2, 1.4], [.8, 3.0, 6.8, 1.6]], s2=[[0, 4.0, 10.0, 2.3], [0, 3.6, 9.0, 2.1]],
            s3=[[0, 3.6, 9.0, 2.1], [0, 3.2, 8.0, 1.9]], s4=[[0, 4.4, 11.0, 2.5], [0, 4.6, 11.6, 2.6]], s5=[[0, 4.0, 10.2, 2.3], [0, 4.4, 11.0, 2.5]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
steps = [dict(t=r(S2 + s * .4), html=f"step {s + 1}", color="#7DD8FF") for s in range(12)] + [dict(t=r(S3 + (s - 12) * .34), html=f"step {s + 1}", color="#FF8AD8") for s in range(12, 24)]
ui = dict(chord=r(REV + 1.25), hands=False, colors={"a": "#7DFF9B", "b": "#7DD8FF", "c": "#FFD23F", "d": "#FF8AD8", "e": "#FF9A3F"},
  head=[dict(t=0, html="This note goes<br><b>UP forever</b>"), dict(t=r(st[0]), html="a normal scale:<br>ends <b>higher</b>"), dict(t=r(S2), html="now this one.<br>going <b>up</b>? ⬆️"),
        dict(t=r(S3), html="still going <b>up</b>…"), dict(t=r(st[3]), html="step 25 vs step 1:<br>which is <b>higher</b>?"), dict(t=r(REV), html="step 1…"), dict(t=r(REV + 1.0), html="…= step 25 🤯<br><b>THE SAME KEYS</b>")],
  num=[dict(t=0, html="♾️", color="#FFFFFF"), dict(t=r(st[0]), html="")] + steps + [dict(t=r(st[3] + .15 + k * .55), html=str(3 - k), color="#FFFFFF") for k in range(3)] + [dict(t=r(REV), html="")],
  line=[dict(t=0, html="does it ever stop? 👀"), dict(t=r(st[0] + .2), html="C to C: 8 keys up"), dict(t=r(S2 + .3), html="every step goes up 1 key"), dict(t=r(S3 + .3), html="12 steps up… and counting"),
        dict(t=r(st[3]), html="A step 25 · B step 1 · C same?<br>comment 👇"), dict(t=r(REV + 1.1), html="C ✅ the Shepard tone (1964)")],
  flash=[[r(PK), .1], [r(S2), .08], [r(S3), .1], [r(REV + 1.0), .15]],
  punch=[[0, .05], [r(PK), .05], [r(S2), .06], [r(S3), .08], [r(st[3]), .06], [r(REV + 1.0), .2]])
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "REV", r(REV), len(notes))
