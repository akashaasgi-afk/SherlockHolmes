import soundfile as sf,numpy as np,json
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/kk/kokoro-v1.0.onnx','/tmp/kk/voices-v1.0.bin')
L=["Every tree was once a seed.","It did not ask the forest for permission to grow.","It put its roots down. And it kept going.","A new year. A new sound. A new beginning.","We are Gaia Speak. Our radio is on the air, day and night.","Happy twenty twenty-seven."]
t=0.4;o=[np.zeros(int(24000*t))];T=[]
for s in L:
    a,sr=k.create(s,voice='am_onyx',speed=1.0,lang='en-us');T.append([round(t,3),round(t+len(a)/sr,3)]);g=0.5;o+=[a,np.zeros(int(sr*g))];t+=len(a)/sr+g
o.append(np.zeros(int(24000*2.4)));t+=2.4
sf.write('voice.wav',np.concatenate(o),24000);json.dump({'t':T,'total':round(t,2)},open('t.json','w'));print(T,t)
