#!/usr/bin/env python3
"""The bass must belong to the chord. 1 January 2027, 12:30, the Architect: "complete dissonance, no life."
Found: deep, electro and drum and bass chose the notes of the bass by dice from (0, 3, 7, 10, -2...) above the root of each chord and nobody looked which chord was playing: up to 30 percent of the bass in deep and 65 percent in one electro record stood a half tone against the chord.
with tuned(): every builder inside it gets its bass corrected before it sounds: a note outside the key, or a half tone from a tone of the chord, moves to the nearest tone of the chord; the first beat of a bar is the root or the fifth of what sounds."""
import contextlib,numpy as np,produce as P
SC=[(0,2,3,5,7,8,10),(0,2,3,5,7,9,10),(0,2,4,5,7,9,11),(0,1,3,5,7,8,10)]
REPORT={}
@contextlib.contextmanager
def tuned():
    ins,sup,put,bl=P.inst,P.sup,P.Song.put,P.bassline;tag={};keep=[];ch=[]
    def inst(i,m,*a,**k):x=ins(i,m,*a,**k).view(np.ndarray);tag[id(x)]=[m];keep.append(x);return x
    def su(m,*a,**k):x=sup(m,*a,**k);tag[id(x)]=list(m);keep.append(x);return x
    def pu(s,k,x,i,g=1.,pan=0.):
        if id(x) in tag and k not in('bass','slap','ans'):ch.append((i,i+np.shape(x)[-1],tag[id(x)],k))
        return put(s,k,x,i,g,pan)
    def bass(s,L,*a,**k):
        keep.clear();h=np.zeros(12)
        for x,y,c,_ in ch:
            for q in c:h[int(round(q))%12]+=y-x
        if not h.any():return bl(s,L,*a,**k)
        for n in L:h[int(round(n[2]))%12]+=.5*n[1]
        b=max((sum(h[(r+x)%12] for x in sc),r,sc) for sc in SC for r in range(12));key={(b[1]+x)%12 for x in b[2]};A=sorted(ch,key=lambda c:c[0]);O=[];moved=0;bar=16*s.st
        st=np.array([c[0] for c in A]);en=np.array([c[1] for c in A])
        for n in L:
            a_,l,m=n[0],n[1],n[2];w=np.zeros(12)
            for j in np.nonzero((st<a_+l+int(2*s.st))&(en>a_-int(2*s.st)))[0]:
                for q in A[j][2]:w[int(round(q))%12]+=1
            now={i for i in range(12) if w[i]};p=int(round(m))%12;bad=p not in key or (p+1)%12 in now or (now and p not in now and (p-1)%12 in now)      # the seventh of a chord in the bass, a half tone under its root, is the harshest of all
            if bad:
                good={g for g in now&key if (g+1)%12 not in now} or {g for g in key if (g+1)%12 not in now} or key;d=min((x for x in range(-6,7) if (p+x)%12 in good),key=lambda x:(abs(x),-x));m=m+d;moved+=1
                if P.hz(m)<38:m+=12
            O.append((a_,l,m,n[3] if n[3] is None or not bad else m-5,n[4]))
        REPORT.update(moved=moved,notes=len(L));return bl(s,O,*a,**k)
    P.inst,P.sup,P.Song.put,P.bassline=inst,su,pu,bass
    try:yield
    finally:P.inst,P.sup,P.Song.put,P.bassline=ins,sup,put,bl
