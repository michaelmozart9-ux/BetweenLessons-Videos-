# 3D falling notes (f3/): Moonlight Sonata (Beethoven Op. 27 No. 2, 1801, public domain) on Earth -> Everest summit -> Mars -> the Moon (idea bank #5, review R4 8.5).
# SIMULATION, labelled. Facts: Everest summit air pressure ~1/3 of sea level; Mars surface ~0.6% of Earth's (NASA); JPL (Perseverance mics):
# "Mars is very quiet because of low atmospheric pressure", "higher-pitched tones carry hardly at all"; the Moon has no air, so no sound reaches you.
# 1st movement bars 1-4 (triplets over bass octaves; bass an octave up to fit C2..C6). Glimpse = Mars (no answer given). Think beat before the Moon.
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from plib import *
from scipy.signal import butter, sosfilt
notes = []
def nt(n, t, d, h, sec, v=.7): m = P(n) if isinstance(n, str) else n; notes.append(dict(m=m, t=round(t, 4), d=round(d, 4), rel=round(t + d + .04, 4), h=h, v=v, sec=sec))
BARS = [  # (bass octave, [4 triplet groups])
    (("C#2", "C#3"), [["G#3", "C#4", "E4"]] * 4),
    (("B1", "B2"), [["G#3", "C#4", "E4"]] * 4),
    (("A1", "A2"), [["A3", "C#4", "E4"]] * 2 + [["A3", "D4", "F#4"]] * 2),
    (("G#1", "G#2"), [["G#3", "C4", "F#4"], ["G#3", "C#4", "E4"], ["G#3", "C#4", "D#4"], ["F#3", "C4", "D#4"]])]
BASS3 = {"A1": ("A2", "F#2")}
Q = .2
def bars(t0, sec, b0, b1, maxlen=99):
    t = t0
    for b in range(b0, b1):
        (lo, hi), gr = BARS[b]
        lo2 = lo.replace("1", "2") if lo.endswith("1") else lo; hi2 = hi.replace("2", "3") if hi.endswith("2") else hi
        if b == 2:
            for k, bn in enumerate(("A", "F#")):
                if 6 * k * Q < maxlen: nt(bn + "2", t + 6 * k * Q, 6 * Q - .03, "L", sec, .6); nt(bn + "3", t + 6 * k * Q, 6 * Q - .03, "L", sec, .55)
        elif t - t0 < maxlen: nt(lo2, t, 12 * Q - .03, "L", sec, .62); nt(hi2, t, 12 * Q - .03, "L", sec, .55)
        for g, tri in enumerate(gr):
            for j, n in enumerate(tri):
                a = t + (3 * g + j) * Q
                if a - t0 < maxlen: nt(n, a, Q * 1.6, "1", sec, .5 + .06 * (j == 0))
        t += 12 * Q
    return t
PK = 1.0
bars(0, "pk", 2, 3, maxlen=PK - .05)
st = [PK]; t = bars(PK, "s1", 0, 2) + .15; st.append(t)
t = bars(t, "s2", 2, 4) + .15; st.append(t)
t = bars(t, "s3", 0, 2, maxlen=3.6); t = st[2] + 3.75; st.append(t)
THINK = 1.8; t += THINK; MOON = t; st.append(t)
bars(MOON, "s5", 0, 2, maxlen=3.4)
DUR = round(MOON + 3.4, 3)
ids = ["pk", "s1", "s2", "s3", "s4", "s5"]; sts = [0] + st
secs = [dict(id=k, start=round(sts[i], 4), end=round(st[i] if i < 5 else DUR, 4)) for i, k in enumerate(ids)]
def sec_audio(sid, end):
    sub = [dict(n) for n in notes if n["sec"] == sid]
    return render(sub, DUR, {sid: end + .06})
mix = np.zeros(int((DUR + 2) * SR), np.float32)
lp = lambda x, f: sosfilt(butter(4, f, "low", fs=SR, output="sos"), x).astype(np.float32)
end = {s["id"]: s["end"] for s in secs}
earth = sec_audio("s1", end["s1"]); mix += reverb(earth, wet=.25, dec=.6)
ev = sec_audio("s2", end["s2"]); mix += reverb(lp(ev, 7000), wet=.12, dec=.4) * 10 ** (-5 / 20)       # 1/3 air: a bit quieter, a bit drier
for sid in ("pk", "s3"):
    m = sec_audio(sid, end[sid]); mix += lp(lp(m, 700), 700) * 10 ** (-13 / 20)                     # Mars: much quieter, highs gone, no echo
# s5 Moon: nothing at all (no air). Think beat ticks before it.
for k in range(3): add(mix, click(True), st[3] + .2 + k * .55, .06)
add(mix, whoosh(.4), PK - .3, .03)
master(mix, DUR, f"{HERE}/audio.wav", fade=.2)
sky = dict(pk=("#3A0A06", "#E8642E"), s1=("#0B2A5A", "#3FA9FF"), s2=("#1A2A4A", "#BFD8FF"), s3=("#3A0A06", "#E8642E"), s4=("#05050C", "#3A3A55"), s5=("#05050C", "#9A9AA8"))
cams = dict(pk=[[.6, 3.0, 6.8, 1.5], [.5, 3.2, 7.4, 1.6]], s1=[[.4, 3.4, 8.0, 1.8], [.2, 3.2, 7.4, 1.7]], s2=[[-.6, 3.6, 8.4, 1.9], [-.3, 3.3, 7.6, 1.7]],
            s3=[[.8, 3.1, 7.0, 1.6], [.5, 3.4, 7.8, 1.7]], s4=[[0, 4.0, 9.8, 2.2], [0, 4.4, 10.8, 2.4]], s5=[[.2, 3.0, 7.0, 1.6], [.0, 3.6, 8.8, 2.0]])
for s in secs: s["sky"] = sky[s["id"]]; s["cam"] = cams[s["id"]]
r = lambda x: round(x, 3)
ui = dict(chord=r(MOON + 1.2), colors={"1": "#7DD8FF", "L": "#B48CFF"},
  head=[dict(t=0, html="Moonlight Sonata<br>on <b>MARS</b> 👀"), dict(t=r(st[0]), html="Moonlight Sonata<br>on <b>EARTH</b> 🌍"), dict(t=r(st[1]), html="on top of<br><b>EVEREST</b> 🏔️"),
        dict(t=r(st[2]), html="on <b>MARS</b> 🔴"), dict(t=r(st[3]), html="on the <b>MOON</b> 🌕<br>what will you hear?"), dict(t=r(MOON), html="<b>NOTHING.</b> 🤫")],
  num=[dict(t=0, html="")] + [dict(t=r(st[3] + .2 + k * .55), html=str(3 - k), color="#FFFFFF") for k in range(3)] + [dict(t=r(MOON), html="🔇", color="#FFFFFF")],
  line=[dict(t=0, html="simulation")] + [dict(t=r(st[0] + .2), html="normal air"), dict(t=r(st[1] + .2), html="1/3 of the air: a bit quieter<br>(simulation)"),
        dict(t=r(st[2] + .2), html="under 1% of Earth's air: high<br>notes die (NASA · simulation)"), dict(t=r(st[3]), html="comment your guess 👇"), dict(t=r(MOON + .2), html="no air = no sound.<br>the keys still move")],
  flash=[[r(PK), .08], [r(st[1]), .08], [r(MOON), .12]],
  punch=[[0, .04], [r(PK), .05], [r(st[1]), .05], [r(st[2]), .05], [r(MOON), .16]],
  plan=dict(at=r(st[2] + .5), out=r(st[3]), top=330, scale=.5, dx=240, day='Week 1 · Day 1 · 30 min', piece='Moonlight Sonata', sub='Beethoven · 1st mvt', chips=['Bars 1–4', 'Left hand'], mins=[5, 20, 5], tempo=40, bpm=22, milestone='Bars 1–8 hands together'))
json.dump(dict(duration=DUR, fps=30, secs=secs, notes=notes, ui=ui), open(f"{HERE}/timing.json", "w"), ensure_ascii=False)
print("DUR", DUR, [r(x) for x in st], "MOON", r(MOON), len(notes))
