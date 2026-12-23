"""scenes fluides, 60 images (PXZ=2). python3 scenes_fluides.py <dossier> [ids]"""
import sys,os,time
from concurrent.futures import ProcessPoolExecutor
import monstres_g
from betes import *;import geants
from monstres_g import N,GR
A={**BETES,**geants.G,**N,**GR};A['thora-serpent']=A.pop('ragnar');A['lejre-beast']=A.pop('bodvar-bjarki')
D=sys.argv[1];n=60
SC={'fenrir':(88,44,92),'jormungand':(70,36,78),'ymir':(96,42,84),'surt':(96,46,84),'thjazi':(104,36,80),'thrym':(88,42,86),'utgarda-loki':(96,38,80),'nidhogg-reborn':(74,38,78),'garm':(116,50,84),'skoll-hati':(50,46,72),'fafnir':(66,38,76),'glam':(94,44,84),'kronos':(80,42,84),'erinyes':(96,42,80),'typhon':(96,42,84),'python':(78,36,76),'cerberus':(96,46,90),'medusa':(96,42,84),'minotaur':(96,42,84),'hydra':(88,42,76),'scylla-charybdis':(50,46,84),'polyphemus':(88,42,84),'sphinx':(82,36,74),'calydonian-boar':(96,50,92),'chimera':(54,44,80)}
def un(k):
    if os.path.exists(f'{D}/{k}.webp'): return k+' deja'
    t=time.time();P=[Image.fromarray(compose(A,k,i*8/n).copy()) for i in range(n)]
    if k in SC:
        x,y,w=SC[k];h=w/2;x=min(max(x,h),W-h);y=min(max(y,h),H-h);Q=[p.crop((int((x-h)*Z),int((y-h)*Z),int((x+h)*Z),int((y+h)*Z))).resize((168,168),0) for p in P[::2]]
        Q[0].save(f'{D}/av-{k}.webp',save_all=True,append_images=Q[1:],duration=67,loop=0,quality=80,method=4)
    P[0].save(f'{D}/.{k}',format='WEBP',save_all=True,append_images=P[1:],duration=33,loop=0,lossless=True,quality=75,method=4);os.rename(f'{D}/.{k}',f'{D}/{k}.webp');return f'{k} {time.time()-t:.0f}s'
if __name__=='__main__':
    with ProcessPoolExecutor(4) as E:
        for x in E.map(un,sys.argv[2:] or list(A)): print(x,flush=True)
    print('FINI')
