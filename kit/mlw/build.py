# LONG landscape (1920x1080) "How to learn Moonlight Sonata in 6 weeks" - bl notation style, no voiceover.
# Beethoven Op.27 No.2, mvt 1 (public domain). Only bars 1-4 are played note-exact (+ the bar-5 melody rhythm in week 5).
# Tempos: 100% = quarter 52 BPM (Adagio sostenuto; ~4.6 s a bar). Plan contents are an EXAMPLE (labelled on screen).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(HERE); sys.path.insert(0, K)
from plib import *
FULL = 52
TRIP = {1: [["G#3","C#4","E4"]]*4, 2: [["G#3","C#4","E4"]]*4, 3: [["A3","C#4","E4"]]*2 + [["A3","D4","F#4"]]*2,
        4: [["G#3","B#3","F#4"], ["G#3","C#4","E4"], ["G#3","C#4","D#4"], ["F#3","B#3","D#4"]]}
LHB = {1: [(0, 4, ["C#2","C#3"])], 2: [(0, 4, ["B1","B2"])], 3: [(0, 2, ["A1","A2"]), (2, 2, ["F#1","F#2"])], 4: [(0, 2, ["G#1","G#2"]), (2, 2, ["G#1","G#2"])]}
notes, marks, segs = [], [], []
T = 0.0
def bars(t0, pct, b0, b1, rh=True, lh=True, pedal=False, vr=0.5, vl=0.55, tag=""):
    q = 60 / (FULL * pct / 100); t = t0
    for b in range(b0, b1 + 1):
        for (beat, dur, ns) in LHB[b]:
            if lh:
                for n in ns:
                    if P(n) >= 33: notes.append({"m": P(n), "t": t + beat * q, "rel": t + (beat + dur) * q * 0.98, "v": vl, "sec": "s"})
            marks.append({"tag": tag, "h": "L", "bar": b, "beat": beat, "t": round(t + beat * q, 3), "d": round(dur * q, 3), "on": lh})
        for i, tri in enumerate(TRIP[b]):
            for j, n in enumerate(tri):
                k = i * 3 + j; tt = t + (i + j / 3) * q
                seg_end = next(t + (bb + dd) * q for bb, dd, _ in LHB[b] if bb <= i < bb + dd)
                rel = seg_end if pedal else tt + q / 3 * 0.92
                if rh: notes.append({"m": P(n), "t": tt, "rel": rel, "v": vr + (0.04 if j == 0 else 0), "sec": "s"})
                marks.append({"tag": tag, "h": "R", "bar": b, "k": k, "n": n, "t": round(tt, 3), "d": round(q / 3, 3), "on": rh})
        t += 4 * q
    return t
def melody(t0, pct, trip=True, tag=""):
    # bar-5 melody rhythm (dotted 8th + 16th, then long) on G#4, over the opening C# minor triplets (bars 1-2 shape)
    q = 60 / (FULL * pct / 100)
    end = bars(t0, pct, 1, 2, rh=trip, lh=trip, pedal=True, vr=0.4, vl=0.46, tag=tag)
    for beat, dur in ((3, 0.75), (3.75, 0.25), (4, 3), (7, 0.75), (7.75, 0.25)):
        notes.append({"m": P("G#4"), "t": t0 + beat * q, "rel": t0 + (beat + dur) * q * 0.97, "v": 0.66, "sec": "s"})
        marks.append({"tag": tag, "h": "M", "bar": 1 + int(beat // 4), "beat": beat % 4, "t": round(t0 + beat * q, 3), "d": round(dur * q, 3), "on": True})
    return end
def seg(kind, d, **kw):
    global T; segs.append(dict(k=kind, t=round(T, 3), d=round(d, 3), **kw)); T += d
def demo(name, f, pre=0.4, post=0.8, **kw):
    global T; a = T; T += pre; T = f(T); T += post; segs.append(dict(k="demo", name=name, t=round(a, 3), d=round(T - a, 3), **kw))
WEEKS = [
 dict(n=1, pct=40, title="Right hand only", sub="bars 1–4 · the triplets", warm="C♯ minor broken chord, RH", main="Bars 1–4 RH triplets, even", run="Bars 1–2 RH", ms="RH bars 1–4 even at 50%"),
 dict(n=2, pct=50, title="LH octaves → together", sub="bars 1–4 · count 4 beats each", warm="LH octaves, slow", main="Bars 1–4 LH, then hands together", run="Bars 1–2 hands together", ms="Bars 1–4 hands together at 50%"),
 dict(n=3, pct=60, title="Hands together + pedal", sub="change pedal on each new bass note", warm="Pedal up / down drill", main="Bars 1–4 + pedal", run="Bars 1–4", ms="Clean pedal changes at 60%"),
 dict(n=4, pct=70, title="Soft and even (pp)", sub="no bumps in the triplets", warm="pp triplets on one chord", main="Bars 1–4 soft and even", run="Bars 1–4", ms="pp and steady at 70%"),
 dict(n=5, pct=80, title="The melody enters (bar 5)", sub="long · short · LONG, sing it over the triplets", warm="RH top note louder", main="Melody rhythm over the triplets", run="Bars 1–5", ms="Melody sings over soft triplets"),
 dict(n=6, pct=90, title="Join it up → full speed", sub="+5% each time it feels too easy", warm="Bars 1–4 at 80%", main="90% → 100%", run="The opening at 100%", ms="The opening at full speed"),
]
# cold open: bar 1 at full speed under the title
demo("open", lambda t: bars(t, 100, 1, 1, pedal=True, vr=0.42, vl=0.5, tag="open"), pre=0.0, post=0.3)
# overview with a soft held chord
o0 = T; seg("overview", 13.0)
for j, n in enumerate(["C#2", "C#3", "G#3", "C#4", "E4"]): notes.append({"m": P(n), "t": o0 + 0.2 + j * 0.15, "rel": o0 + 12.0, "v": 0.3, "sec": "s"})
for w in WEEKS:
    seg("week", 5.5, w=w["n"])
    if w["n"] == 1: demo("w1", lambda t: bars(t, 40, 1, 2, lh=False, tag="w1"), w=1)
    if w["n"] == 2: demo("w2", lambda t: bars(bars(t, 50, 1, 2, rh=False, tag="w2l") + 0.8, 50, 1, 2, tag="w2"), w=2)
    if w["n"] == 3: demo("w3", lambda t: bars(t, 60, 1, 4, pedal=True, tag="w3"), w=3)
    if w["n"] == 4: demo("w4", lambda t: bars(t, 70, 1, 4, pedal=True, vr=0.36, vl=0.42, tag="w4"), w=4)
    if w["n"] == 5: demo("w5", lambda t: melody(melody(t, 80, trip=False, tag="w5m") + 0.8, 80, tag="w5"), w=5)
    if w["n"] == 6: demo("w6", lambda t: bars(t, 90, 1, 4, pedal=True, vr=0.44, vl=0.5, tag="w6"), w=6)
    seg("plan", 9.0, w=w["n"])
    if w["n"] == 3: seg("rule", 11.0)
seg("full", 0.6)
demo("full", lambda t: bars(t, 100, 1, 4, pedal=True, vr=0.45, vl=0.52, tag="full"), pre=0.0, post=0.4)
# loop back to the opening chord under the end card
e0 = T
for j, n in enumerate(["C#2", "C#3", "G#3", "C#4", "E4"]): notes.append({"m": P(n), "t": e0 + j * 0.12, "rel": e0 + 7.5, "v": 0.32, "sec": "s"})
seg("end", 9.0)
DUR = round(T, 2)
mix = reverb(render(notes, DUR, {"s": DUR}), wet=0.24)
master(mix, DUR, f"{HERE}/audio.wav", fade=0.8)
json.dump({"duration": DUR, "fps": 25, "full": FULL, "segs": segs, "marks": marks, "weeks": WEEKS}, open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [(s["k"], s.get("name", s.get("w", "")), s["t"]) for s in segs])
