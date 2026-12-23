"""marchands fluides, 48 images. python3 marchands_fluides.py <dossier> njord hermes"""
import sys,os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
from scene import *
def im(a): return compo(*a).copy()
if __name__=='__main__':
    D=sys.argv[1]
    for n in sys.argv[2:]:
        with ProcessPoolExecutor(2) as E: L=list(E.map(im,[(n,i/4) for i in range(48)]))
        ch=[float((L[i]!=L[i-1]).any(2).mean()) for i in range(48)]
        P=[Image.fromarray(c) for c in L];P[0].save(f'{D}/m-{n}.webp',save_all=True,append_images=P[1:],duration=33,loop=0,lossless=True,quality=85,method=4)
        x,y=(58,2) if n=='njord' else (60,0);Q=[p.crop((x,y,x+70,y+70)) for p in P[::2]];Q[0].save(f'{D}/av-{n}.webp',save_all=True,append_images=Q[1:],duration=67,loop=0,lossless=True,quality=80,method=4)
        print(n,'images identiques a la precedente',sum(c==0 for c in ch),'/48',os.path.getsize(f'{D}/m-{n}.webp')//1024,'Ko')
