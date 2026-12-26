"""Free voiceover with Kokoro-82M (Apache 2.0, runs offline on CPU, no account, no credits). Michael's pick: voice am_puck (26 Dec 2026).
Setup is automatic: pip install --break-system-packages kokoro-onnx soundfile ; the model files (~350 MB) download from GitHub on first use.
  python3 say.py OUTDIR "First line." "Second line."            -> OUTDIR/l0.wav, l1.wav ... and prints each length
  env: VOICE=am_puck  SPEED=1.08  FIT="3.1,2.3" (max seconds per line: speeds a line up only if it is too long)"""
import os, sys, urllib.request, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
D = os.path.expanduser("~/.cache/kokoro"); os.makedirs(D, exist_ok=True)
for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
    if not os.path.exists(f"{D}/{f}"):
        urllib.request.urlretrieve(f"https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{f}", f"{D}/{f}.part"); os.rename(f"{D}/{f}.part", f"{D}/{f}")
def say(lines, out, voice="am_puck", speed=1.08, fit=None):
    k = Kokoro(f"{D}/kokoro-v1.0.onnx", f"{D}/voices-v1.0.bin"); os.makedirs(out, exist_ok=True); r = []
    for i, x in enumerate(lines):
        s = speed
        while True:
            y, sr = k.create(x, voice=voice, speed=s, lang="en-gb" if voice[0] == "b" else "en-us"); z = np.where(abs(y) > .012)[0]; y = y[max(0, z[0] - 240): z[-1] + 1400]; d = len(y) / sr
            if not fit or d <= fit[i] or s > 1.55: break
            s = min(1.56, s * max(1.03, d / fit[i] * .99))
        sf.write(f"{out}/l{i}.wav", y, sr); r.append(d); print(i, round(d, 2), "s, speed", round(s, 2), x)
    return r
if __name__ == "__main__":
    e = os.environ; say(sys.argv[2:], sys.argv[1], e.get("VOICE", "am_puck"), float(e.get("SPEED", 1.08)), [float(v) for v in e["FIT"].split(",")] if e.get("FIT") else None)
