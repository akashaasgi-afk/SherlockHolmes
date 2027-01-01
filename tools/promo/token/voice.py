import soundfile as sf,numpy as np,json
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/kk/kokoro-v1.0.onnx','/tmp/kk/voices-v1.0.bin')
L=["One tree. Gold on one side. Silver on the other.","Each token is meant to stand for one gram. No metal is held yet.","The new contracts are already on the blockchain. And they are locked.","They unlock on the second of January, twenty twenty-seven, at eleven thirty-three at night, U T C.","Unlocking does not open sales. No opening date is promised.","Gaia Speak."]
t=0.5;o=[];T=[]
o.append(np.zeros(int(24000*t)))
for i,s in enumerate(L):
    a,sr=k.create(s,voice='am_onyx',speed=1.0,lang='en-us'); T.append([round(t,3),round(t+len(a)/sr,3)]); g=0.55 if i not in(0,) else 0.35; o+= [a,np.zeros(int(sr*g))]; t+=len(a)/sr+g
o.append(np.zeros(int(24000*3.2)));t+=3.2
sf.write('voice.wav',np.concatenate(o),24000);json.dump({'t':T,'total':round(t,2)},open('t.json','w'));print(T,t)
