"""Portraits des kami pour l'appli : grand (img/kami), petit (img/avatars), clin d'oeil (img/clins). python3 export_kami.py [noms]"""
import os,sys
from kami3 import *
I=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','img')
os.makedirs(f'{I}/kami',exist_ok=True)
for n in sys.argv[1:] or K:
    a,b=portrait(n),portrait(n,1);up=lambda c,k,m='RGB':Image.fromarray(c,m).resize((c.shape[1]*k,c.shape[0]*k),0)
    up(a,4).save(f'{I}/kami/{n}.webp',lossless=True,method=6)
    e={'izanagi':46,'omoikane':42,'tajikarao':40}.get(n,38);a,b=a[:84,e:e+84].copy(),b[:84,e:e+84].copy();m=np.any(a!=b,2)
    up(a,2).save(f'{I}/avatars/{n}.webp',lossless=True,method=6)
    up(np.dstack([np.where(m[...,None],b,0),m*255]).astype(np.uint8),2,'RGBA').save(f'{I}/clins/{n}.webp',lossless=True,method=6)
    print(n,[os.path.getsize(f'{I}/{d}/{n}.webp')//1024 for d in('kami','avatars','clins')],'Ko')
