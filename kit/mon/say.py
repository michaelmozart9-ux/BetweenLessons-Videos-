from kokoro_onnx import Kokoro
import soundfile as sf, numpy as np, os
k=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin")
L=["A million monkeys with typewriters would eventually write Shakespeare.","So I gave a million computers... a piano!","Totally random notes. We're waiting for Beethoven's Fifth.","The first four notes?","About six seconds.","Eight notes?","Eleven years.","Twelve?","Almost seven hundred million years!","The whole symphony? The universe ends first.","Beethoven needed four years."]
SL=[3.15,2.35,2.9,1.02,1.2,.7,1.45,.48,2.0,2.35,1.42]
def trim(y,sr):
    i=np.where(abs(y)>.012)[0]; return y[max(0,i[0]-240):i[-1]+1400]
for v in ["am_michael","am_fenrir","am_puck","bm_george","af_heart"]:
    os.makedirs(v,exist_ok=True); o=[]
    for i,x in enumerate(L):
        s=1.08
        while True:
            y,sr=k.create(x,voice=v,speed=s,lang="en-gb" if v[0]=="b" else "en-us"); y=trim(y,sr)
            if len(y)/sr<=SL[i] or s>1.55: break
            s=min(1.56,s*max(1.03,len(y)/sr/SL[i]*.99))
        sf.write(f"{v}/l{i}.wav",y,sr); o.append(f"{len(y)/sr:.2f}@{s:.2f}")
    print(v,*o)
