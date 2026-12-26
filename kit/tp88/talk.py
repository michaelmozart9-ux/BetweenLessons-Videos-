# voice -> piano key presses -> piano samples. No voice audio is ever mixed in.
import sys, numpy as np, soundfile as sf
from scipy.optimize import nnls
from scipy.signal import resample_poly
sys.path.insert(0,'/home/claude/betweenlessons-videos-/kit')
SR=48000; W='/home/claude/betweenlessons-videos-/kit/wav/'
_s={}
def key(m):
    if m in _s: return _s[m]
    b=min(89,max(33,m)); y=sf.read(f'{W}{b}.wav')[0].astype(np.float64)
    if b!=m:
        r=2**((m-b)/12); n=int(len(y)/r); y=np.interp(np.arange(n)*r,np.arange(len(y)),y)
    on=np.argmax(np.abs(y)>0.05*np.abs(y).max()); y=y[max(0,on-48):]
    rms=np.sqrt(np.mean(y[:4800]**2)); _s[m]=y/rms*0.1; return _s[m]
def erb(f): return 21.4*np.log10(1+0.00437*f)
def bank(nfft,nb=70,lo=80,hi=4600):
    f=np.fft.rfftfreq(nfft,1/SR); c=np.linspace(erb(lo),erb(hi),nb); e=erb(f); w=(c[1]-c[0])*1.0
    return np.maximum(0,1-np.abs(e[None]-c[:,None])/w)
def note(m,dur,rel=.03):
    y=key(m); L=int((dur+rel*3)*SR); y=y[:L].copy(); r0=int(dur*SR)
    if len(y)>r0: y[r0:]*=np.exp(-np.arange(len(y)-r0)/SR/rel)
    return y
def talk(x,sr,keys=range(21,109),hop=.03,hold=1.0,win=.045,tilt=.0,p=1.0,thr=.02,rel=.02,top=None,flat=0):
    x=resample_poly(x,SR,sr) if sr!=SR else x
    if tilt: # lift consonant / formant region
        X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*= (np.maximum(f,150)/500)**tilt; x=np.fft.irfft(X,len(x))
    x=x/np.abs(x).max(); n=8192; B=bank(n); w=int(win*SR); han=np.hanning(w); keys=list(keys)
    A=[]
    for m in keys:
        y=note(m,hop*hold,rel)[:w]; y=np.pad(y,(0,max(0,w-len(y)))); A.append(B@np.abs(np.fft.rfft(y*han,n))**2)
    A=np.array(A).T; A=A**.5 if p==1 else A
    H=int(hop*SR); T=len(x)//H+1; xp=np.pad(x,(w,w)); G=[]
    for i in range(T):
        c=i*H+w; s=xp[c:c+w]; s=np.pad(s,(0,w-len(s))); b=B@np.abs(np.fft.rfft(s*han,n))**2
        b=b**.5 if p==1 else b
        g,_=nnls(A,b); 
        if p!=1: g=np.sqrt(g)
        G.append(g)
    G=np.array(G); mx=G.max(); G[G<thr*mx]=0
    if top:
        for r in G:
            k=np.argsort(r)[:-top]; r[k]=0
    out=np.zeros(len(x)+SR); ev=[]
    # hold a key through equal slices, strike again only when it gets louder: fewer clicks
    for j,m in enumerate(keys):
        for i in range(T):
            g=G[i,j]
            if g<=0: continue
            y=note(m,hop*hold,rel)*g; a=i*H; e=min(len(out),a+len(y)); out[a:e]+=y[:e-a]; ev.append((i*hop,m,g/mx))
    return out/np.abs(out).max()*.9,ev
def one(x,sr,m=48,hop=.03):
    x=resample_poly(x,SR,sr); H=int(hop*SR); out=np.zeros(len(x)+SR); ev=[]
    E=np.array([np.sqrt(np.mean(x[i:i+H]**2)) for i in range(0,len(x),H)]); E/=E.max()
    for i,g in enumerate(E):
        if g>.06: y=note(m,hop,.02)*g; a=i*H; out[a:a+len(y)]+=y; ev.append((i*hop,m,g))
    return out/np.abs(out).max()*.9,ev
_r=None
def asr(y,sr=SR):
    global _r
    if _r is None:
        import sherpa_onnx,glob; d=glob.glob('/tmp/asr/sherpa*/')[0]
        _r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'small.en-encoder.int8.onnx',decoder=d+'small.en-decoder.int8.onnx',tokens=d+'small.en-tokens.txt',num_threads=2)
    s=_r.create_stream(); y=resample_poly(np.concatenate([np.zeros(sr//2),y,np.zeros(sr//2)]),16000,sr); s.accept_waveform(16000,(y/np.abs(y).max()*.6).astype(np.float32)); _r.decode_stream(s); return s.result.text.strip()
