import soundfile as sf,numpy as np,json
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/kk/kokoro-v1.0.onnx','/tmp/kk/voices-v1.0.bin')
L=["One gram is tiny. About one large paper clip.","What if yours was gold?","We are planning small pieces of real gold, and real silver. One gram each.","Nothing is on sale yet. We hold no metal, and we take no money.","One tap tells us you would want one. No name. No email.","One gram you can hold in your hand."]
t=0.3;o=[np.zeros(int(24000*t))];T=[]
for s in L:
    a,sr=k.create(s,voice='bf_emma',speed=1.0,lang='en-gb');T.append([round(t,3),round(t+len(a)/sr,3)]);g=0.4;o+=[a,np.zeros(int(sr*g))];t+=len(a)/sr+g
o.append(np.zeros(int(24000*3)));t+=3
sf.write('voice.wav',np.concatenate(o),24000);json.dump({'t':T,'total':round(t,2)},open('t.json','w'));print(T,t)
