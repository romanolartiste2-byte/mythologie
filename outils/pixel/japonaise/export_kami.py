"""Portraits des kami pour l'appli : grand (img/kami), petit (img/avatars), clin d'oeil (img/clins). python3 export_kami.py [noms]"""
import os,sys
from groupe6 import *
I=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','img')
os.makedirs(f'{I}/kami',exist_ok=True)
for n in sys.argv[1:] or K:
    a,b=portrait(n),portrait(n,1);up=lambda c,k,m='RGB':Image.fromarray(c,m).resize((c.shape[1]*k,c.shape[0]*k),0)
    up(a,4).save(f'{I}/kami/{n}.webp',lossless=True,method=6)
    e,h={'izanagi':(46,0),'omoikane':(42,0),'tajikarao':(40,0),'orochi':(38,24),'white-hare':(30,0),
     'hiruko':(38,28),'sukunabikona':(38,4),'kuebiko':(38,4),'takeminakata':(38,8),'yatagarasu':(38,24),'nurarihyon':(40,2),'fukurokuju':(38,0),'zashiki-warashi':(38,6),'nurikabe':(38,24),
     'kappa':(38,6),'kitsune':(38,18),'bakeneko':(38,0),'tanuki':(38,6),'tsukumogami':(30,14),'rokurokubi':(4,0),'kintaro':(26,4),'tsuchigumo':(38,62),'antoku':(38,12),'cat-boy':(38,12),
     'ito-soda':(28,0),'nasu-no-yoichi':(28,0),'bunbuku':(38,8),'five-headed-dragon':(42,8),'jo-and-uba':(38,8),'oke-and-woke':(38,8),'sparrow':(38,12)}.get(n,(38,0));D=n in('jo-and-uba','oke-and-woke');z=(lambda c:np.pad(c,((4,4),(4,4),(0,0)),'edge')) if D else (lambda c:c[h:h+84,e:e+84].copy());a,b=z(a),z(b);m=np.any(a!=b,2)
    up(a,1 if D else 2).save(f'{I}/avatars/{n}.webp',lossless=True,method=6)
    up(np.dstack([np.where(m[...,None],b,0),m*255]).astype(np.uint8),1 if D else 2,'RGBA').save(f'{I}/clins/{n}.webp',lossless=True,method=6)
    print(n,[os.path.getsize(f'{I}/{d}/{n}.webp')//1024 for d in('kami','avatars','clins')],'Ko')
