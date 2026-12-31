#!/usr/bin/env python3
"""A deeper fall before the peak, the simple way: the quiet blocks of 4 bars that the song already has become a few decibels quieter, with soft edges. Nothing else changes.
  python3 tools/factory/dip.py song.wav out.wav BPM DECIBELS      then check.py ("fall before the drop", limit 9)
31 December 2026, three drum and bass songs: fall 7.9, 6.2, 8.1 became 10.4, 10.0, 9.9; enjoyment, quality, words and style the same or a little better."""
import os
import sys,numpy as np,soundfile as sf
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import make,json
f,o,bpm,db=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]);x,r=sf.read(f);w='/tmp/dip48.wav';import subprocess;subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ar','48000',w]);t,p,s=make.beat(w,bpm);n=int(960/t*r);a=int(p*r);N=(len(x)-a)//n
l=np.array([20*np.log10(np.sqrt((x[a+i*n:a+(i+1)*n]**2).mean())+1e-6) for i in range(N)]);pk=np.median(l[l>=np.percentile(l,60)]);k=np.flatnonzero(l>=np.percentile(l,60));q=[i for i in range(k[0],k[-1]) if l[i]<pk-3.5]
g=np.zeros(len(x))
for i in q:g[a+i*n:a+(i+1)*n]=-db
m=int(n/8);c=np.cumsum(np.r_[0,np.pad(g,(m//2,m-m//2-1),'edge')]);c=np.r_[c,c[-1]];g=((c[m:m+len(g)]-c[:len(g)])/m)
sf.write(o,x*(10**(g/20))[:,None],r);print('dips at blocks',q)
