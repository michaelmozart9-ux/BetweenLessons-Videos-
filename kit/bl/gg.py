# Festive guess-the-grade builder (bl style, keyboard + escalating effects). 4 random grades from 1-8, random order (CLAUDE.md).
import os, re, json, random
from aud import *
from arr import arrange, BPM, end_chord, pick_grades
def history_orders(path):
    out = []
    for line in open(path, encoding="utf-8").read().splitlines():
        m = re.search(r"order A=(\d),B=(\d),C=(\d),D=(\d)", line)
        if m: out.append([int(x) for x in m.groups()])
    return out[-3:]
def build(HERE, piece, mel, chords, length, tonic, seed=None, grades=None, slug="", extra_ui=None, labels=None, mels=None):
    hist = history_orders(os.path.join(HERE, "..", "..", "history.md"))
    gs = grades or pick_grades(hist, seed)
    print("ORDER", " ".join(f"{l}=Grade {g}" for l, g in zip("ABCD", gs)))
    mels = mels or [mel] * 4
    mix = np.zeros(int(30 * SR), np.float32); notes = []; secs = []; accents = []; downs = []
    def put(ev, t0, bpm, cut=None, sec=-1):
        b = 60 / bpm
        for m, beat, d, v, h in ev:
            t = t0 + beat * b
            if cut is not None and t >= t0 + cut: continue
            dd = d * b if cut is None else min(d * b, t0 + cut - t + 0.05)
            piano(mix, m, t, dd, min(1, v)); notes.append(dict(m=int(m), t=round(t, 3), d=round(dd, 3), s=sec))
    # sneak peek: 1.0 s of the hardest version (no letter, no grade)
    hard = max(gs); ev = arrange(hard, mels[gs.index(hard)], chords, length); put(ev, 0.0, BPM[hard], cut=1.0, sec=-1)
    add(mix, whoosh(0.45), 0.85, 0.008)
    t = 1.15
    for i, g in enumerate(gs):
        bpm = BPM[g]; b = 60 / bpm; ev = arrange(g, mels[i], chords, length)
        put(ev, t, bpm, sec=i)
        accents += [round(t + beat * b, 3) for m, beat, d, v, h in ev if h == "R" and beat % 1 < 1e-6]
        downs += [round(t + k * b, 3) for k in range(0, int(length), 2)]
        en = t + length * b; secs.append(dict(letter="ABCD"[i], grade=g, label=(labels[i] if labels else ""), st=round(t, 3), en=round(en, 3)))
        t = en + (0.22 if i < 3 else 0)
    # even out the versions (phones + no 'quiet = low grade' giveaway): pull each section 70% of the way to the loudest one
    rms = [float(np.sqrt(np.mean(mix[int(s["st"] * SR): int(s["en"] * SR)] ** 2))) for s in secs]; ref = max(rms); gain = np.ones(len(mix), np.float32)
    for s, r in zip(secs, rms): gain[int((s["st"] - 0.1) * SR): int((s["en"] + 0.12) * SR)] = (ref / r) ** 0.7
    k = int(0.05 * SR); gain = np.convolve(gain, np.ones(k) / k, "same").astype(np.float32); mix = mix * gain
    end = t
    for j, m in enumerate(end_chord(tonic, 31)): piano(mix, m, end + j * 0.012, 1.6, 0.8); notes.append(dict(m=int(m), t=round(end, 3), d=1.4, s=3))
    add(mix, boom(1.3), end, 0.02); add(mix, sparkle(), end, 0.005)
    downs.append(round(end, 3)); accents.append(round(end, 3))
    DUR = round(end + 1.5, 3)
    mix = reverb(mix, wet=0.18, dec=0.4)
    ui = dict(piece=piece, mode="gtg"); ui.update(extra_ui or {})
    finish(mix, DUR, HERE, dict(notes=notes, secs=secs, accents=accents, downs=downs, end=round(end, 3), ui=ui, order=gs))
    print("ok", DUR, gs)
    return gs, DUR
