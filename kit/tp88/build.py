# "Can a piano talk?" long video. Every piano word = key presses of the sampled grand (talk.py); the source voice is only analysed, never mixed in.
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
def N(txt,after=.22,speed=1.12,show=None):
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
    global t; x,sr=tts(txt,'af_heart',.78); k=(txt,n)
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
SEC="Why are you not practising?"; notes=[]

# ---- 1 HOOK: the piano speaks on frame 0
S('hook'); P("Hello. Can you hear me?",show=True,after=.25)
N("That was a piano.",after=.12); N("There's no voice recording in there. It's only piano notes.",after=.3)
P("Please stop hitting me.",show=True,after=.45); N("Um. Sorry.",after=.35)
fx(whoosh(.45),.10,-.2); S('game'); M('game')
N("This piano has a secret message for you.",after=.15); N("I'll play it on one key. Then five. Then more, until you understand it.",after=.15)
M('ai'); N("I gave the same test to an AI.",after=.12); N("Try to get it before the AI does.",after=.4)
# ---- 2 ROUNDS
def level(n,say_,after_lines,ai=None,tag=None):
    fx(whoosh(.35),.08,-.15); S(f'k{n}',n=n); fx(boom(.8),.05); N(say_,after=.3); P(SEC,n,after=.4,tag=tag)
    if ai: marks[f'ai{n}']=round(t,3)
    for l in after_lines: N(l,after=.2)
    gap(.25)
level(1,"One key.",["Nope. That's an annoyed doorbell. The AI guessed bagpipes."],ai=1)
level(5,"Five keys.",["That's a robot falling down the stairs."])
level(10,"Ten keys. That's every finger you've got.",["The AI's answer was, and I quote: music."],ai=1)
level(18,"Eighteen.",["The AI still says music.","If you've got it already, you just beat a computer. Comment the number eighteen."],ai=1)
# ---- 3 HOW
fx(whoosh(.45),.09,-.2); S('how'); M('how')
N("Quick, while you're thinking. How is this even possible?",after=.2)
N("Your voice isn't one note. It's a whole stack of notes at once.",after=.2); N("Say ee, and you get this stack.",after=.1,show='Say "eee" and you get this stack.')
M('ee'); P("eee",88,after=.25); N("Say oo, and it's a different one.",after=.1,show="Say \"ooo\" and it's a different one."); M('oo'); P("ooo",88,after=.3)
S('slice'); M('slice'); N("So the computer cuts a voice into thin slices. Thirty-three of them, every second.",after=.2)
M('ask'); N("For each slice, it asks: which piano keys sound closest to this?",after=.15); N("Then it hits those keys, thirty-three times a second.",after=.15); N("That's why no human can play it.",after=.4)
# ---- 4 LAST ROUNDS + REVEAL
fx(whoosh(.4),.09,-.2); S('k23',n=23); M('back'); N("Okay, back to your message. Twenty-three keys.",after=.3); P(SEC,23,after=.4); marks['ai23']=round(t,3)
N("And that's where the AI got it. Every word.",after=.35)
fx(riser(.9),.05,-.5); S('k88',n=88); fx(boom(1.2),.08); N("Last chance. All eighty-eight keys.",after=.3); P(SEC,88,after=.2)
M('think'); 
for i in range(6): fx(click(i%2==0),.05,i*.5)
gap(3.0); fx(boom(1.4),.10); fx(sparkle(),.03); S('reveal'); M('reveal'); P(SEC,88,show=True,after=.5); N("Rude.",after=.5)
# ---- 5 TWIST
fx(whoosh(.45),.08,-.2); S('twist',n=18); M('twist'); N("Now here's the weird bit.",after=.15); N("Let's go back to eighteen keys. This is the exact same sound as before.",after=.3)
P(SEC,18,after=.5); N("You can hear it now, can't you?",after=.35); S('brain'); M('brain')
N("The piano didn't change. Your brain did.",after=.2); N("Once it knows the words, it fills in the gaps by itself.",after=.2)
N("Scientists found the same thing with voices made out of whistles. And it's really hard to switch off.",after=.4)
# ---- 6 WHO
fx(whoosh(.4),.07,-.2); S('abl'); M('abl'); N("I didn't invent this, by the way.",after=.12)
N("In two thousand and nine, a composer called Peter Ablinger did it on a real piano, with eighty-eight mechanical fingers.",after=.15,show="In 2009, a composer called Peter Ablinger did it on a real piano, with 88 mechanical fingers.")
N("Mine is a computer playing recorded piano notes. I couldn't afford the fingers.",after=.45)
# ---- 7 PITCH
S('pitch'); M('pitch'); P("Go and practise!",show=True,after=.35); N("Fine. It's got a point.",after=.2)
N("You've got ten fingers, not eighty-eight. So you need a plan.",after=.15); M('phone')
N("Tell Between Lessons your piece and your grade.",after=.1); N("It tells you what to practise each day, which hand, and how fast.",after=.15)
N("Day one is free, no card. The link's in the description.",after=.45)
# ---- 8 FINALE: Auld Lang Syne (trad.), then the last words, no captions first
fx(whoosh(.5),.08,-.2); S('auld'); M('auld'); N("One last thing. The piano wants to say something nice, for once.",after=.35)
Q=.56; t0=t; mel=[("C4",1),("F4",1.5),("F4",.5),("F4",1),("A4",1),("G4",1.5),("F4",.5),("G4",1),("A4",1),("F4",1.5),("F4",.5),("A4",1),("C5",1),("D5",2.6)]
b=0; mb=[]
for n,l in mel: mb.append((n,b,l)); b+=l
def pn(m,tt,d,v,g=1): notes.append([round(tt,3),m,round(d,3),round(v,2)]); piano(B,m,tt,d,v*g)
from plib import P as PN
for n,bb,l in mb: pn(PN(n)+12,t0+bb*Q,l*Q*.98,.62,.62); pn(PN(n),t0+bb*Q,l*Q*.98,.4,.62)
for bb,ch in [(1,"F2 C3 A3 C4"),(3,"F2 C3 A3 C4"),(5,"C3 G3 Bb3 E4"),(7,"C3 E3 Bb3 C4"),(9,"F2 C3 A3 F4"),(11,"A2 F3 A3 C4"),(13,"Bb2 F3 Bb3 D4")]:
    for j,c in enumerate(ch.split()):
        for r in range(1): pn(PN(c),t0+(bb+j*.5)*Q,(2.2-j*.5)*Q,.36,.62)
t=t0+b*Q+.15; S('hny'); M('hny'); P("Happy New Year!",88,after=.55,gain=1.05); M('hnytxt'); fx(sparkle(5,9,1.4),.05); fx(boom(1.6),.09); P("Happy New Year!",88,show=True,after=.3)
for j,c in enumerate("F2 C3 F3 A3 C4 F4 A4 C5 F5".split()): pn(PN(c),t+j*.05,3.0,.6,.62)
M('chord'); gap(3.6); DUR=round(t,3)
# ---- light music bed under the talking parts only (own simple pattern, never under a piano sentence)
def bed(a,b,g=.16):
    ch=["F3 A3 C4 E4","D3 F3 A3 C4","Bb2 D3 F3 A3","C3 E3 G3 Bb3"]; tt=a; i=0; st=.3
    while tt<b-.2:
        c=ch[(i//8)%4].split(); p=[0,2,1,3,2,3,1,2][i%8]
        if not any(q['t']-.25<tt<q['t']+q['d']+.1 for q in plays): piano(B,PN(c[p])+12,tt,.28,.30*g/.16)
        if i%8==0 and not any(q['t']-.25<tt<q['t']+q['d']+.1 for q in plays): add(B,kick(90,42),tt,.03)
        tt+=st; i+=1
bed(marks['game'],secs[[s['id'] for s in secs].index('k1')]['start']); bed(marks['how'],marks['back']); bed(marks['brain'],marks['pitch']); bed(marks['phone'],marks['auld'])
n=int(DUR*SR); mix=A[:n]+reverb(B[:n].astype(np.float32),wet=.2,dec=.4)
f=int(.8*SR); mix[-f:]*=np.linspace(1,0,f); mix=np.tanh(mix*1.25)/1.25; mix=mix/np.abs(mix).max()*.93; sf.write(f'{HERE}/audio.wav',mix.astype(np.float32),SR)
for i,s in enumerate(secs): s['end']=secs[i+1]['start'] if i+1<len(secs) else DUR
# spectrogram of the hook voice (real data) for the "slices" picture
x,sr=tts(SEC,'af_heart',.78); x=resample_poly(x,16000,sr); H=480; w=np.hanning(1024); xp=np.pad(x,(512,512)); T_=len(x)//H
sp=np.array([np.abs(np.fft.rfft(xp[i*H:i*H+1024]*w,4096))**2 for i in range(T_)]); fr=np.fft.rfftfreq(4096,1/16000)
c=np.geomspace(120,4000,44); G=np.array([[sp[i][(fr>=a/1.045)&(fr<=a*1.045)].mean() for a in c] for i in range(T_)]); G=np.clip((10*np.log10(G+1e-12)-10*np.log10(G.max())+48)/48,0,1)
ev.sort(); json.dump(dict(duration=DUR,fps=30,secs=secs,marks=marks,cap=cap,pcap=pcap,ev=ev,notes=sorted(notes),plays=plays,ks={str(k):ks(k) for k in (5,10,18,23)},spec=np.round(G,2).tolist()),open(f'{HERE}/timing.json','w'))
print('DUR',DUR,len(ev),'events'); 
for s in secs: print(s['id'],s['start'],end=' | ')
print()
if 'check' in sys.argv:
    m,_=sf.read(f'{HERE}/audio.wav')
    for p in plays: print(p['n'],p['txt'],'->',asr(m[int(max(0,p['t']-.02)*SR):int((p['t']+p['d']+.2)*SR)]),flush=True)
