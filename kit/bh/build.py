# "What did Beethoven hear as he went deaf?" Ode to Joy (1824, public domain) through a low-pass that closes with the years, then what the audience heard. D major.
# Dated facts: berliner-philharmoniker.de/en/stories/beethoven-and-hearing-loss (1801 buzzing + lost frequencies, 1813 hearing trumpet, 1824 Ninth, turned round to see applause). Filter = illustration.
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bl"))
from aud import *
from scipy.signal import butter, sosfilt
U = .335; UF = .27
P1 = [("F#4",1),("F#4",1),("G4",1),("A4",1),("A4",1),("G4",1),("F#4",1),("E4",1)]
P2 = [("D4",1),("D4",1),("E4",1),("F#4",1),("F#4",1.5),("E4",.5),("E4",2)]
P4 = [("D4",1),("D4",1),("E4",1),("F#4",1),("E4",1.5),("D4",.5),("D4",2)]
BASS = [["D3","A2"],["D3","A2"],["D3","A2"],["A2","D3"]]
SEG = [P1, P2, P1, P4]; CUT = [None, 900, 330, 150]; GAIN = [1, 1.15, 1.0, .34]
st = []; on = []; t = 0.0; DL = 8 * U
END = 4 * DL + 16 * UF; DUR = round(END + 1.45, 2); mix = np.zeros(int((DUR + 2) * SR), np.float32)
for i, seg in enumerate(SEG):
    st.append(round(t, 3)); bus = np.zeros_like(mix); b = 0; o = []
    for n, d in seg:
        piano(bus, P(n), t + b * U, d * U * 1.1, .85); piano(bus, P(n) + 12, t + b * U, d * U * 1.1, .5); o.append(round(b * U, 3)); b += d
    for k, bn in enumerate(BASS[i]): piano(bus, P(bn), t + k * 4 * U, 4 * U, .6); piano(bus, P(bn) + 12, t + (k * 4 + 2) * U, 2 * U, .42); piano(bus, P(bn) + 16 if bn == "D3" else P(bn) + 19, t + (k * 4 + 2) * U, 2 * U, .36)
    if CUT[i]: bus = sosfilt(butter(4, CUT[i] / (SR / 2), output="sos"), bus).astype(np.float32)
    i0 = int(t * SR); i1 = int((t + DL) * SR); f = int(.05 * SR); env = np.zeros(len(mix)); env[i0:i1 + f] = 1; env[i1:i1 + f] = np.linspace(1, 0, f)
    mix += (bus * env * GAIN[i]).astype(np.float32); on.append(o); t += DL
# faint ringing from 1801 on (he described buzzing and ringing), gone when we cut to the audience
n0, n1 = int(st[1] * SR), int(4 * DL * SR); tt = np.arange(n1 - n0) / SR
ring = np.sin(2 * np.pi * 5200 * tt) * (1 + .3 * np.sin(2 * np.pi * 5 * tt)) * np.clip(tt / 1.0, 0, 1) * np.clip((tt[-1] - tt) / .03, 0, 1); mix[n0:n1] += (ring * .0022).astype(np.float32)
# the hall: full, loud
F0 = 4 * DL; b = 0; o = []
CH = [["D2","D3","A3","D4"], ["A2","A3","C#4","E4"], ["D2","D3","A3","D4"], ["A2","A3","C#4","E4"]]
for n, d in P1 + P4:
    for s, v in ((0, .9), (12, .95), (-12, .6)): piano(mix, P(n) + s, F0 + b * UF, d * UF * 1.15, v)
    o.append(round(b * UF, 3)); b += d
HB = ["D","D","D","A","D","D","A","D"]
for k, h in enumerate(HB):
    r = P("D2") if h == "D" else P("A2") - 0; ch = [r, r + 12] ; arp = [r + 12, r + 19, r + 24, r + 28 if h == "D" else r + 28]
    for x in ch: piano(mix, x, F0 + k * 2 * UF, 2 * UF, .8)
    for j, x in enumerate(arp): piano(mix, x, F0 + (k * 2 + j * .5) * UF, .5 * UF, .55)
    add(mix, kick(), F0 + k * 2 * UF, .10)
for j, n in enumerate(["D2","A2","D3","F#3","A3","D4","F#4","A4","D5","F#5"]): piano(mix, P(n), END + j * .012, 1.4, .85)
add(mix, boom(1.4), F0, .12); add(mix, boom(1.4), END, .12); add(mix, riser(.5), F0 - .5, .012)
add(mix, applause(END + 1.45 - F0 - 1.6, dens=420), F0 + 1.6, .018)
mix = reverb(mix, wet=.17, dec=.4)
k = int(F0 * SR); mix[k:] *= .62; mix = np.tanh(mix / (5 * np.sqrt(np.mean(mix[:int(DL * SR)] ** 2)))); finish(mix, DUR, HERE, dict(st=st + [round(F0, 3)], on=on + [o], end=round(END, 3)), peak=.93)
print("ok", DUR, st, F0, END)
