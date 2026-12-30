#!/usr/bin/env python3
"""The country ear: when a stranger hears the song, does it sound like that country? Two open listening models (LAION CLAP, as in ear.py) compare every song of
every country in radio/t with the music of 16 countries. python3 tools/factory/soul.py [Country ...]     place 1 is best of 16
The average of all our country songs is taken away first, else every song looks alike. An opinion of a model, weak on small differences: a place above 4 means
"listen again to the prompt and to countries/<Country>.md", never "wrong". People from the country and the Architect stand above it."""
import sys,os,json,glob,numpy as np
sys.dont_write_bytecode=True;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import ear
N=dict(India='Indian',Japan='Japanese',Ireland='Irish',Egypt='Egyptian Arabic',Tanzania='Tanzanian Swahili',Turkey='Turkish',Greece='Greek',Bulgaria='Bulgarian',Mali='Malian West African',Brazil='Brazilian',Cuba='Cuban',Spain='Spanish flamenco',China='Chinese',Mexico='Mexican',Russia='Russian',USA='American country')
ear.D={k:v+' folk music with '+v+' singing and instruments' for k,v in N.items()};K=list(N)
F=[(os.path.basename(p)[6:-5],x) for p in sorted(glob.glob(ear.HERE+'/../../radio/t/world-*.json')) for x in json.load(open(p))]
Z=ear.raw([f"{ear.HERE}/../../radio/t/{x['id']}.mp3" for _,x in F])
C=sorted({c for c,_ in F});m=np.mean([[Z[i][[j for j,(c,_) in enumerate(F) if c==k]].mean(0) for k in C] for i in range(len(Z))],1);z=(Z-m[:,None]).mean(0)  # every country weighs the same in the average
for j,(c,x) in enumerate(F):
    if c in K and (len(sys.argv)<2 or c in sys.argv[1:]):o=[K[i] for i in np.argsort(-z[j])];print(c,x['id'],'era',x.get('era'),'place',o.index(c)+1,'sounds like',o[:3],flush=True)
