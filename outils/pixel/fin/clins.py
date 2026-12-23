"""yeux fermes des portraits (seuls les pixels qui changent), poses sur le portrait fixe. python3 clins.py <dossier>"""
import sys,json
from concurrent.futures import ProcessPoolExecutor
import avatars,bb
from avatars import *
def un(a):
    m,i,g=a
    if i in SC or i=='chaos': return i,-1
    o=[]
    for cl in(0,1):
        bb.CL.update(f=1.,n=0);bb.cligne=lambda n=0,cl=cl:bool(cl);s=avatars.dessine(m,i,g)
        if s is None: return i,None
        o.append(s.c[int(2*Z):int(86*Z),int(54*Z):int(138*Z)].copy())
    d=np.any(o[0]!=o[1],2)
    if d.any(): Image.fromarray(np.dstack([np.where(d[...,None],o[1],0),d*255]).astype(np.uint8),'RGBA').save(f'{sys.argv[1]}/{i}.webp',lossless=True,method=6)
    return i,int(d.sum())
if __name__=='__main__':
    T=[(m,p['id'],p['groupe']) for m in('nordique','grecque') for p in json.load(open(f'../../../data/{m}/personnages.json'))]
    with ProcessPoolExecutor(2) as E: L=list(E.map(un,T,chunksize=4))
    print('absents',[i for i,n in L if n is None],'sans clin',[i for i,n in L if n==0],'scenes',[i for i,n in L if n==-1])
