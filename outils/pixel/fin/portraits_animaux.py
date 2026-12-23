"""animaux : clignement ; Chaos : tourbillon"""
import sys
import bb,avatars
from avatars import *
D=sys.argv[1];cut=lambda s:Image.fromarray(s.c[int(2*Z):int(86*Z),int(54*Z):int(138*Z)].copy())
for i in('sleipnir','pegasus','audhumla','huginn-muninn','ratatosk'):
    o=[]
    for cl in(0,1): bb.cligne=lambda n=0,cl=cl:bool(cl);o.append(cut(avatars.special(i)))
    S=[(0,2300),(1,120),(0,1500),(1,90),(0,160),(1,90)];o[0].save(f'{D}/av-{i}.webp',save_all=True,append_images=[o[k] for k,_ in S[1:]],duration=[d for _,d in S],loop=0,lossless=True,method=6)
    print(i,(np.array(o[0])!=np.array(o[1])).any(2).mean())
o=[]
for k in range(45):
    p=2*math.pi*k/45;s=ciel('nuit',2.4,1.2,110,(C,42),66,2.4);a=np.arctan2(yy-44,xx-C);d=np.hypot(xx-C,yy-44);s.pose(yy>0,'violet',np.clip(1+.055*d+1.4*np.sin(a*3+d*.16-p)+BB*1.2,1,5),0);s.pose(d<13+2*np.sin(a*5+p),'noir',1.,1);etoiles(s,70,100);o.append(cut(s))
o[0].save(f'{D}/av-chaos.webp',save_all=True,append_images=o[1:],duration=50,loop=0,lossless=True,quality=80,method=4)
