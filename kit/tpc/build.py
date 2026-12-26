# "Can a piano talk?" long video, adult cinematic cut. Every piano word = key presses of the sampled grand (talk.py); the source voice is only analysed, never mixed in.
import os, sys, json, hashlib, subprocess, numpy as np, soundfile as sf
HERE=os.path.dirname(os.path.abspath(__file__)); KIT=os.path.dirname(HERE); sys.path[:0]=[HERE,KIT,KIT+'/tts']
from talk import talk, one, asr, SR; from plib import *; from say import say
from scipy.signal import resample_poly
CA='/tmp/tp/cache'; os.makedirs(CA,exist_ok=True)
def tts(txt,voice,speed):
    h=hashlib.md5(f'{txt}{voice}{speed}'.encode()).hexdigest()[:12]; f=f'{CA}/{h}'
    if not os.path.exists(f+'/l0.wav'): say([txt],f,voice,speed)
    return sf.read(f+'/l0.wav')
A=np.zeros(SR*400,np.float64); B=np.zeros(SR*400,np.float64)  # A = speech/piano, B = music + fx
cap=[]; pcap=[]; ev=[]; secs=[]; marks={}; t=0.0; plays=[]
def S(id,**k): secs.append(dict(id=id,start=round(t,3),**k))
def M(n): marks[n]=round(t,3)
def gap(d):
    global t; t+=d
def N(txt,after=.22,speed=1.0,show=None):
    global t; y,sr=tts(txt,'am_puck',speed); y=resample_poly(y,SR,sr); r=np.sqrt(np.mean(y[np.abs(y)>.02]**2)); y=y/r*.115
    i=int(t*SR); A[i:i+len(y)]+=y; d=len(y)/SR; W=(show or txt).split(); ch=[];cur=[]
    import math,re
    for sent in re.findall(r'[^.?!]+[.?!]+["”]?|[^.?!]+$',' '.join(W)):
        w=sent.split(); L=len(' '.join(w)); k=max(1,math.ceil(L/34)); c=''
        for q in w:
            if c and k>1 and len(c)+len(q)/2>L/k: ch.append(c); c=q
            else: c=(c+' '+q).strip()
        if c: ch.append(c)
    tot=sum(len(c)+3 for c in ch); a=t
    for c in ch: e=a+d*(len(c)+3)/tot; cap.append([round(a,3),round(e,3),c]); a=e
    cap[-1][1]=round(t+d+.12,3); t+=d+after
def ks(n,lo=50,hi=103): return sorted(set(int(round(v)) for v in np.linspace(lo,hi,n)))
_pc={}
def P(txt,n=88,show=False,after=.35,gain=1.0,tag=None):
    global t; x,sr=tts(txt,'bm_george',.78); k=(txt,n)
    if k not in _pc: _pc[k]=one(x,sr,m=60) if n==1 else talk(x,sr,keys=range(21,109) if n==88 else ks(n),hop=.03,tilt=.5,p=2)
    y,e=_pc[k]; d=len(x)/sr+.12; y=y[:int((d+.25)*SR)].copy(); y[-4800:]*=np.linspace(1,0,4800)
    y=y/np.sqrt(np.mean(y**2))*.12*gain; i=int(t*SR); A[i:i+len(y)]+=y
    for a,m,g in e:
        if g>.10: ev.append([round(t+a,3),m,round(float(g),2)])
    if show:
        W=txt.split(); tot=sum(len(w)+1 for w in W); a=t; ws=[]
        for w in W: ws.append([round(a,3),w]); a+=d*(len(w)+1)/tot
        pcap.append(dict(s=round(t,3),e=round(t+d+after+.1,3),w=ws))
    plays.append(dict(t=round(t,3),d=round(d,3),n=n,txt=txt,tag=tag)); t+=d+after
def fx(y,g,at=0): add(B,y,max(0,t+at),g)
SEC="Why did you stop playing?"; notes=[]
def hit(g=.07): fx(boom(1.8),g)
# 1 HOOK
S('hook'); P("Hello. Can you hear me?",show=True,after=.55)
N("That was a piano. No recording of a voice. Only piano notes, played very fast.",after=.6)
S('hook2'); P("I have been listening to you.",show=True,after=.7); N("Unsettling, isn't it?",after=.6)
S('game'); M('game'); hit(.05)
N("There's a sentence hidden in the next sound. You'll hear it on one key, then five, then more.",after=.3)
M('ai'); N("A speech recognition AI took the same test. See if you can understand it before it does.",after=.7)
# 2 ROUNDS
def level(n,say_,lines,ai=True):
    S(f'k{n}',n=n); hit(.045); N(say_,after=.45); P(SEC,n,after=.45)
    if ai: marks[f'ai{n}']=round(t,3)
    for l in lines: N(l,after=.3)
    gap(.4)
level(1,"One key.",["The AI's answer: bagpipes."])
level(5,"Five.",["It called that music. You can hear a rhythm, but no words."])
level(10,"Ten. One for every finger you have.",["Still music."])
level(18,"Eighteen.",["The AI still can't get it. If you caught the sentence there, you beat it. Leave an eighteen in the comments."])
# 3 HOW
S('how'); M('how'); N("So how does a piano say a word?",after=.35)
N("A voice isn't one note. It's dozens of notes at once, and the mix keeps changing.",after=.35)
N("This is ee.",after=.15,show="This is “ee”."); M('ee'); P("eee",88,after=.35); N("And this is oo.",after=.15,show="And this is “oo”."); M('oo'); P("ooo",88,after=.5)
S('slice'); M('slice'); N("A computer cuts the voice into slices, thirty-three every second.",after=.3)
M('ask'); N("For each slice, it finds the piano keys that sound closest, and strikes them.",after=.3); N("No pianist could play this.",after=.7)
# 4 LAST ROUNDS
S('k20',n=22); T88=round(t+8.27,3); hit(.05); M('back'); N("Back to your sentence. Four more keys. Twenty-two.",after=.45); P(SEC,22,after=.45); marks['ai22']=round(t,3)
N("That was enough. The AI got every word.",after=.1); print("slack",round(T88-t,3)); t=max(t,T88)
S('k88',n=88); hit(.08); N("Last chance. All eighty-eight.",after=.5); P(SEC,88,after=.35); M('think'); gap(2.9)
S('reveal'); M('reveal'); hit(.10); P(SEC,88,show=True,after=1.0); N("It's a fair question.",after=.9)
# 5 TWIST
S('twist',n=18); M('twist'); N("Now the strange part. Here are the eighteen keys again. Exactly the same sound you heard a minute ago.",after=.45)
P(SEC,18,after=.7); N("This time, you can probably hear it.",after=.6); S('brain'); M('brain')
N("Nothing changed in the piano. What changed is you.",after=.35); N("Once your brain knows the words, it fills in the gaps.",after=.3)
N("Researchers found the same thing with speech rebuilt from whistles. Once you hear the words, it's very hard to stop.",after=.7)
# 6 WHO
S('abl'); M('abl'); N("The idea belongs to a composer, Peter Ablinger.",after=.25)
N("In two thousand and nine, he made a real piano speak, with eighty-eight mechanical fingers.",after=.3,show="In 2009, he made a real piano speak, with 88 mechanical fingers.")
N("This version is a computer, playing recorded piano notes.",after=.8)
# 7 PITCH
S('pitch'); M('pitch'); N("But back to the question. Why did you stop playing?",after=.35)
N("If it's because you never knew what to practise next, that's the reason Between Lessons exists.",after=.3); M('phone')
N("You give it your piece and your grade. It gives you a six week plan.",after=.2); N("What to practise each day, which hand, and how fast.",after=.3)
M('free'); N("The first day is free, and you don't need a card. The link is in the description.",after=.9)
# 8 FINALE
S('auld'); M('auld'); N("One last sentence. You won't need captions for this one.",after=.6)
Q=.66; t0=t; mel=[("C4",1),("F4",1.5),("F4",.5),("F4",1),("A4",1),("G4",1.5),("F4",.5),("G4",1),("A4",1),("F4",1.5),("F4",.5),("A4",1),("C5",1),("D5",2.8)]
b=0; mb=[]
for n,l in mel: mb.append((n,b,l)); b+=l
def pn(m,tt,d,v,g=1): notes.append([round(tt,3),m,round(d,3),round(v,2)]); piano(B,m,tt,d,v*g)
from plib import P as PN
for n,bb,l in mb: pn(PN(n),t0+bb*Q,l*Q*1.02,.62,.85)
for bb,ch in [(1,"F2 C3 A3 C4"),(3,"F2 C3 A3 C4"),(5,"C3 G3 Bb3 E4"),(7,"C3 E3 Bb3 C4"),(9,"D2 A2 F3 A3"),(11,"A2 E3 A3 C4"),(13,"Bb2 F3 Bb3 D4")]:
    for j,c in enumerate(ch.split()): pn(PN(c),t0+(bb+j*.5)*Q,(2.3-j*.5)*Q,.36,.8)
t=t0+b*Q+.5; S('hny'); M('hny'); P("Happy New Year.",88,after=.8); M('chord')
for j,c in enumerate("F2 C3 F3 A3 C4 F4 A4 C5".split()): pn(PN(c),t+j*.09,3.6,.5,.85)
gap(4.6); DUR=round(t,3)
# slow, low piano chords far in the background, silent whenever the piano speaks
def near(x,d): return any(q['t']-d<x<q['t']+q['d']+.15 for q in plays)
def bed(a,b,g=.30):
    ch=["D2 A2 F3","Bb1 F2 D3","F2 C3 A3","C2 G2 E3"]; tt=a+.2; i=0
    while tt<b-1.2:
        c=[PN(x) for x in ch[i%4].split()]
        for j,m in enumerate(c):
            x=tt+j*.34
            if m>=33 and not near(x,1.5): piano(B,m,x,2.2,g)
        h=[PN(x) for x in ("A4","F4","C5","G4")][i%4]
        if not near(tt+1.5,1.6): piano(B,h,tt+1.5,1.4,g*.55)
        tt+=2.9; i+=1
bed(marks['game'],secs[[x['id'] for x in secs].index('k1')]['start']); bed(marks['how'],marks['back']); bed(marks['brain'],marks['pitch']); bed(marks['pitch'],marks['auld'],.33)
air=lp_noise(DUR,.004,.004,9)[:int(DUR*SR)]; air=air/np.abs(air).max(); add(B,air.astype(np.float32),0,.012)
n=int(DUR*SR); mix=A[:n]+reverb(B[:n].astype(np.float32),wet=.34,dec=.6)
f=int(.8*SR); mix[-f:]*=np.linspace(1,0,f); mix=np.tanh(mix*1.25)/1.25; mix=mix/np.abs(mix).max()*.93; sf.write(f'{HERE}/audio.wav',mix.astype(np.float32),SR)
for i,s in enumerate(secs): s['end']=secs[i+1]['start'] if i+1<len(secs) else DUR
# spectrogram of the hook voice (real data) for the "slices" picture
x,sr=tts(SEC,'bm_george',.78); x=resample_poly(x,16000,sr); H=480; w=np.hanning(1024); xp=np.pad(x,(512,512)); T_=len(x)//H
sp=np.array([np.abs(np.fft.rfft(xp[i*H:i*H+1024]*w,4096))**2 for i in range(T_)]); fr=np.fft.rfftfreq(4096,1/16000)
c=np.geomspace(120,4000,44); G=np.array([[sp[i][(fr>=a/1.045)&(fr<=a*1.045)].mean() for a in c] for i in range(T_)]); G=np.clip((10*np.log10(G+1e-12)-10*np.log10(G.max())+48)/48,0,1)
q18=[p for p in plays if p['n']==18][0]; seg=mix[int(q18['t']*SR):int((q18['t']+q18['d'])*SR)]; wv=[round(float(np.abs(c).max()),3) for c in np.array_split(seg,150)]
ev.sort(); ans={str(p['n']):asr(mix[int(max(0,p['t']-.02)*SR):int((p['t']+p['d']+.2)*SR)]) for p in reversed(plays) if p['n']<88}; print('AI',ans)
json.dump(dict(wave=wv,ans=ans,duration=DUR,fps=24,secs=secs,marks=marks,cap=cap,pcap=pcap,ev=ev,notes=sorted(notes),plays=plays,ks={str(k):ks(k) for k in (5,10,18,22)},spec=np.round(G,2).tolist()),open(f'{HERE}/timing.json','w'))
print('DUR',DUR,len(ev),'events'); 
for s in secs: print(s['id'],s['start'],end=' | ')
print()
if 'check' in sys.argv:
    m,_=sf.read(f'{HERE}/audio.wav')
    for p in plays: print(p['n'],p['txt'],'->',asr(m[int(max(0,p['t']-.02)*SR):int((p['t']+p['d']+.2)*SR)]),flush=True)
