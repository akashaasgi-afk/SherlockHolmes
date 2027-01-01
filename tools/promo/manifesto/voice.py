"""python3 voice.py OUTDIR ; GAIA_KOKORO = folder of the model"""
import sys,os,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
K=os.environ['GAIA_KOKORO'];k=Kokoro(K+'/kokoro-v1.0.onnx',K+'/voices-v1.0.bin');o=sys.argv[1]
L=["The future belongs to awake souls.","We are building a place with no algorithm of outrage.","No feed made for addiction.","Only content that lifts the world.","Courage. Growth. Care for the forgotten.","Animals. Forests. Oceans.","No investor who takes control.","Built to outlast its builders.","This is Gaia Speak. Read our manifesto."]
t=.15;w=[np.zeros(int(24000*t))];T=[]
for s in L:
    a,r=k.create(s,voice='am_onyx',speed=1.0,lang='en-us');T.append([round(t,3),round(t+len(a)/r,3)]);w+=[a,np.zeros(int(r*.32))];t+=len(a)/r+.32
w.append(np.zeros(24000*3));t+=3
sf.write(o+'/voice.wav',np.concatenate(w),24000);json.dump({'t':T,'total':round(t,2)},open(o+'/t.json','w'));print(T,t)
