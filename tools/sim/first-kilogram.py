import numpy as np, json
rng=np.random.default_rng(2027);N=10000;D=180
def run(clips=2,medv=300,share=0.0,inf_week=0,infmed=50000,wm=1,sm=1,target='buy',seed=1):
    r=np.random.default_rng(seed)
    ctr=r.triangular(.002,.006,.015,N);ictr=r.triangular(.003,.01,.025,N)
    wish=np.clip(r.triangular(.04,.10,.18,N)*wm,0,.6);buy=r.triangular(.02,.05,.12,N);pcs=r.triangular(3,8,20,N)
    k=r.lognormal(np.log(share),.7,N)*sm if share>0 else np.zeros(N) # visits brought by each wisher
    grow=r.triangular(1.0,1.006,1.02,N)  # daily growth of audience
    tot=np.zeros(N);hit=np.full(N,np.inf);prev=np.zeros(N)
    for d in range(1,D+1):
        v=clips*medv*grow**d*r.lognormal(0,1.0,N)*ctr
        if inf_week and d>=7 and (d-7)%7==0:
            for _ in range(inf_week): v+=r.lognormal(np.log(infmed),1.2,N)*ictr
        v+=prev*k; w=v*wish; w=np.minimum(w,2e6); prev=w
        tot+=w*pcs*(buy if target=='buy' else 1)
        hit=np.where((tot>=1000)&np.isinf(hit),d,hit)
    f=lambda q:(lambda x:None if np.isinf(x) else int(x))(np.sort(hit)[int(q*N)])
    return dict(p30=round(float((hit<=30).mean()*100)),p90=round(float((hit<=90).mean()*100)),p180=round(float((hit<=180).mean()*100)),med=f(.5),good=f(.1))
S={'A само клипове':{}, 'B + бутон споделяне':dict(share=1.5),'C + 1 инфлуенсър седмично (50k)':dict(share=1.5,inf_week=1),'D + 3 инфлуенсъра седмично':dict(share=1.5,inf_week=3),'E + 3 на седмица, по 200k':dict(share=1.5,inf_week=3,infmed=200000)}
for t in('wish','buy'):
    print('==',t)
    for n,a in S.items(): print(n,run(target=t,**a))
print('butterfly around C, buy')
b=dict(share=1.5,inf_week=1)
print('base',run(**b))
for n,a in {'x2 гледания на клиповете':dict(medv=600),'x2 аудитория на инфлуенсъра':dict(infmed=100000),'x2 желания от посетител':dict(wm=2),'x2 споделяне':dict(sm=2),'x3 споделяне':dict(sm=3),'x2 желания и x3 споделяне':dict(wm=2,sm=3)}.items(): print(n,run(**{**b,**a}))
# one day
for ctr,w,bu,p in((.01,.1,.05,10),(.02,.15,.10,10),(.005,.06,.03,5)):
    print('views for 1000 pieces in a day',ctr,w,bu,p,round(1000/p/bu/w/ctr))
