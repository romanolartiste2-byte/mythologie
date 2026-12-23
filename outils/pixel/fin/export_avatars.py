import os,sys,glob
from concurrent.futures import ProcessPoolExecutor
from avatars import *
from betes import compose,BETES
import geants;from monstres_g import N,GR
A={**BETES,**geants.G,**N,**GR};D=sys.argv[1];NOM={'nidhogg':'nidhogg-reborn'}
def sc(i):
    x,y,t=SC[i];q=compose(A,NOM.get(i,i),1);h=t/2;x=min(max(x,h),W-h);y=min(max(y,h),H-h);return i,Image.fromarray(q[int((y-h)*Z):int((y+h)*Z),int((x-h)*Z):int((x+h)*Z)]).resize((168,168),0 if t==84 else Image.LANCZOS)
if __name__=='__main__':
    os.makedirs(D,exist_ok=True);L=[(os.path.basename(p)[:-4],Image.open(p)) for p in glob.glob('ex/av/*.png')]
    with ProcessPoolExecutor(4) as E: L+=E.map(sc,SC)
    for i,im in L: im.convert('RGB').save(f'{D}/{i}.webp',quality=82,method=6)
    o=Image.new('RGB',(9*170,3*170));[o.paste(im,(n%9*170,n//9*170)) for n,(i,im) in enumerate(L[-25:])];o.save('sc.png');print(len(L))
