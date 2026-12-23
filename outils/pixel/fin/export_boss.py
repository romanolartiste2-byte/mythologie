import os,sys
from concurrent.futures import ProcessPoolExecutor
import monstres_g
from betes import *;import geants
A={**BETES,**geants.G};D=sys.argv[1]
up=lambda c:Image.fromarray(c).resize((W*4,H*4),0)
def un(k):
    L=[up(compose(A,k,f)) for f in range(8)]
    L[0].save(f'{D}/{k}.webp',save_all=True,append_images=L[1:],duration=140,loop=0,lossless=True,quality=60,method=4)
    L[1].save(f'{D}/{k}-f.webp',lossless=True,quality=90,method=5);up(compose(A,k,1,1)).save(f'{D}/{k}-h.webp',lossless=True,quality=90,method=5)
    return k
if __name__=='__main__':
    with ProcessPoolExecutor(4) as E: print(*E.map(un,sys.argv[2:] or A))
