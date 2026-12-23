"""portraits qui respirent et clignent des yeux"""
import sys,json
from concurrent.futures import ProcessPoolExecutor
import avatars,bb
from avatars import *
P0=avatars.personne;DY=[0]
avatars.personne=lambda s,x,y,*a,**k:P0(s,x,y+DY[0],*a,**k)
def un(a):
    m,i,g=a;D=sys.argv[1]
    if i in SC or i in('sleipnir','pegasus','audhumla','huginn-muninn','ratatosk','chaos'): return i,0
    o=[]
    for dy,cl in((0,0),(1,0),(1,1),(0,1)):
        DY[0]=dy;bb.CL.update(f=1.,n=0);bb.cligne=lambda n=0,cl=cl:bool(cl)
        s=avatars.dessine(m,i,g)
        if s is None: return i,None
        o.append(Image.fromarray(s.c[int(2*Z):int(86*Z),int(54*Z):int(138*Z)].copy()))
    j=sum(map(ord,i))%7*90;S=[(0,900+j),(1,800),(2,110),(1,350),(0,1000),(1,1200-j),(0,300),(3,110)]
    o[0].save(f'{D}/av-{i}.webp',save_all=True,append_images=[o[k] for k,_ in S[1:]],duration=[d for _,d in S],loop=0,lossless=True,quality=85,method=6)
    v=np.array(Image.open('../../../img/avatars/%s.webp'%i).convert('RGB'))[::2,::2];return i,float((v!=np.array(o[0])).any(2).mean()),float((np.array(o[1])!=np.array(o[2])).any(2).mean())
if __name__=='__main__':
    T=[(m,p['id'],p['groupe']) for m in('nordique','grecque') for p in json.load(open(f'../../../data/{m}/personnages.json'))]
    with ProcessPoolExecutor(2) as E: L=list(E.map(un,T,chunksize=4))
    print(len(L),'ecarts',[x for x in L if x[1] is None or x[1]>0][:12],'sans clignement',[x[0] for x in L if len(x)>2 and x[2]==0])
