#!/usr/bin/env python3
"""The notes themselves, before any sound: does the bass belong to the chord that plays over it? 1 January 2027, 12:30, the Architect: "complete dissonance".
Reads every note that a builder plays (bass, chords, tunes) and finds the key that fits them best.
  python3 tools/factory/notes.py STYLE SEED [SEED...] [--raw]    -> bass outside the key in percent, tunes outside the key in percent, and half-tone clashes of bass and chord"""
import sys,os,json,numpy as np
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import produce as P,nightset as N
FIX='--raw' not in sys.argv
class Done(Exception):pass
SC=[(0,2,3,5,7,8,10),(0,2,3,5,7,9,10),(0,2,4,5,7,9,11),(0,1,3,5,7,8,10)]
def look(style,seed):
    ch=[];ba=[];put=P.Song.put;ins=P.inst;sup=P.sup;bl=P.bassline;ms=P.master;last=[None]
    def inst(i,m,*a,**k):x=ins(i,m,*a,**k).view(np.ndarray);last[0]=('i',[m],len(x)/P.R,id(x));tag[id(x)]=([m],len(x));keep.append(x);return x
    def su(m,*a,**k):x=sup(m,*a,**k);tag[id(x)]=(list(m),x.shape[-1]);keep.append(x);return x
    def pu(s,k,x,i,g=1.,pan=0.):
        if id(x) in tag and k not in('bass','slap'):m,n=tag[id(x)];ch.append((i,i+n,m,k))
        put(s,k,x,i,g,pan)
    def bass(s,L,*a,**k):ba.extend((x[0],x[0]+x[1],x[2]) for x in L);raise Done
    tag={};keep=[];P.inst,P.sup,P.Song.put,P.bassline=inst,su,pu,bass
    import harmony
    try:
        if FIX:
            with harmony.tuned():N.make(style,seed)
        else:N.make(style,seed)
    except Done:pass
    finally:P.inst,P.sup,P.Song.put,P.bassline,P.master=ins,sup,put,bl,ms
    h=np.zeros(12)
    for a,b,m,k in ch:
        for q in m:h[int(round(q))%12]+=b-a
    for a,b,m in ba:h[int(round(m))%12]+=b-a
    best=max(((sum(h[(r+x)%12] for x in s),r,s) for s in SC for r in range(12)));key={(best[1]+x)%12 for x in best[2]}
    tb=sum(b-a for a,b,_ in ba)+1;ob=sum(b-a for a,b,m in ba if int(round(m))%12 not in key);tt=sum((b-a)*len(m) for a,b,m,_ in ch)+1;ot=sum(b-a for a,b,m,_ in ch for q in m if int(round(q))%12 not in key)
    cl=0
    for a,b,m in ba:
        now={int(round(q))%12 for x,y,c,_ in ch if x<b and y>a and min(b,y)-max(a,x)>.06*P.R for q in c}
        if any((int(round(m))+d)%12 in now for d in(1,)) :cl+=b-a
    return 100*ob/tb,100*ot/tt,100*cl/tb,len(ba)
if __name__=='__main__':
    R=[]
    for z in [a for a in sys.argv[2:] if a!='--raw']:
        r=look(sys.argv[1],int(z));R.append(r);print(sys.argv[1],z,'bass outside the key %.0f%%, tunes outside %.0f%%, bass against chord %.0f%%, notes %d'%r,flush=True)
    print(sys.argv[1],'MIDDLE',np.round(np.median(R,0)))
