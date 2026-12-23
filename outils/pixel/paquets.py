import objets as O
from px import *
from objets import eclair,etin
W,H=72,100
def prep():
    O.W,O.H=W,H;O.yy,O.xx=np.mgrid[0:H,0:W]+.5;O.BB=O.B[(O.yy-.5).astype(int)%4,(O.xx-.5).astype(int)%4]
prep();yy,xx=O.yy,O.xx;rond=O.rond
def pochette(r,acc='or'):
    s=Toile(W,H);m=(xx>4)&(xx<68)&(yy>3)&(yy<97)
    for x in range(4,68,4): m&=~((np.abs(xx-x-2)<1)&((yy<5)|(yy>95)))
    v=2.4+1.3*np.cos((xx-22)/23)-.012*(yy-30)+.35*np.sin(xx*.35+yy*.09)*(np.abs(yy-50)>36);s.pose(m,r,v,1)
    # sertissages
    for a,b in((5,13),(87,95)):
        q=m&(yy>a)&(yy<b);s.pose(q,acc,np.where(xx.astype(int)%3==0,2.2,4)+.8*np.cos((xx-22)/22),0);s.c[m&((np.abs(yy-a)<.6)|(np.abs(yy-b)<.6))]=R[acc][0]
    # plis de lumiere
    for x,l in((9,30),(63,46)): s.ligne([(x,18),(x+1,18+l)],R[r][min(6,5 if x<20 else 3)])
    # cadre octogonal
    F=[(18,20),(54,20),(61,28),(61,64),(54,72),(18,72),(11,64),(11,28)]
    s.forme(F,acc,3,lisse=False,amb=2.3,force=4.4);I=[(19,23.5),(53,23.5),(57.5,29),(57.5,63),(53,68.5),(19,68.5),(14.5,63),(14.5,29)]
    k=s.masque(I,False);d=np.hypot((xx-36)/26,(yy-46)/27);s.pose(k,r,1+2.4*np.clip(1-d,0,1)+O.BB*.8,1)
    for x,y in((36,20),(36,72),(11,46),(61,46)): rond(s,x,y,3,3,acc,3,amb=2.6);rond(s,x,y,1.3,1.3,'rouge' if r!='rouge' else 'glace',1.5,c=0,amb=3)
    # cartouche : cinq cartes
    s.forme([(20,76),(52,76),(54,79.5),(52,83),(20,83),(18,79.5)],'noir',3,lisse=False,amb=1.8)
    for i in range(5): s.forme([(23.5+i*5.4,77.5),(26.5+i*5.4,77.5),(26.5+i*5.4,81.8),(23.5+i*5.4,81.8)],acc,1.5,lisse=False,amb=3,cont=0)
    return s
def arbre(s):
    s.forme([(33,40),(39,40),(40,56),(45,64),(39,61),(36,66),(33,61),(27,64),(32,56)],'brun',4,lisse=False,amb=2)
    for a,b,c in(((35,45),(28,42),(23,36)),((37,45),(44,42),(49,36)),((36,42),(35,34),(36,28))): s.meche(a,b,c,4,2,'brun',2.6)
    for x,y,r_ in((22,38,6),(50,38,6),(28,31,7),(44,31,7),(36,28,7),(36,37,6)): rond(s,x,y,r_,r_*.85,'verre',5,amb=1.8,grain=.6)
    s.px([25,31,37,44,48,40,34],[36,29,26,30,37,35,32],R['or'][5])
def temple(s):
    s.forme([(20,64),(52,64),(54,67),(18,67)],'marbre',2,lisse=False,amb=2.6);s.forme([(22,61),(50,61),(50,64),(22,64)],'marbre',2,lisse=False,amb=3)
    for x in(25,32.5,40,47): s.forme([(x-2,42),(x+2,42),(x+2,61),(x-2,61)],'marbre',2,lisse=False,amb=2.6)
    s.forme([(20,38),(52,38),(52,42),(20,42)],'marbre',2,lisse=False,amb=3);s.forme([(18,38),(36,28),(54,38)],'marbre',4,lisse=False,amb=2.6);rond(s,36,34.5,2.4,2.2,'or',2,amb=2.8)
def mjolnir(s):
    eclair(s,[(18,30),(24,36),(21,40),(28,45)]);eclair(s,[(54,30),(48,35),(52,40),(45,44)])
    s.forme([(33.5,30),(38.5,30),(38.5,50),(33.5,50)],'cuir',3,lisse=False,amb=2.4);rond(s,36,29,3,3,'or',3,amb=2.4)
    s.forme([(22,48),(50,48),(52,51),(52,58),(47,61),(39,61),(36,65),(33,61),(25,61),(20,58),(20,51)],'fer',6,lisse=False,amb=1.9,force=4.6,grain=.3)
    s.texte(30,51,'...a.a...\n.aabababa\nab.bcb.ba\n.aababaa.\n...aba...\n....a....',{'a':R['glace'][3],'b':R['glace'][5],'c':R['glace'][6]});s.ligne([(24,50),(48,50)],R['or'][4])
def foudre(s):
    for k in range(10): u=k*math.pi/5;s.ligne([(36+13*math.cos(u),46+13*math.sin(u)),(36+19*math.cos(u),46+19*math.sin(u))],R['or'][5 if k%2 else 3])
    s.forme([(40,25),(27,48),(35,48),(30,67),(47,42),(38,42),(46,25)],'or',5,lisse=False,amb=2.6,force=4.2);s.ligne([(40,28),(31,45)],R['or'][6])
def loup(s):
    for sx in(-1,1):
        s.forme([(36+sx*6,37),(36+sx*15,25),(36+sx*17,43)],'fourrure',4,lisse=False,amb=2.4 if sx<0 else 1.7);s.forme([(36+sx*9,36),(36+sx*14,29),(36+sx*14.5,39)],'rouge',3,lisse=False,cont=0,amb=1.4)
        for k in range(4): s.meche((36+sx*11,39+4*k),(36+sx*18,43+4*k),(36+sx*(20-3*k),51+4*k),5,1,'fourrure',2.6 if sx<0 else 2)
    s.forme([(25,38),(36,33),(47,38),(49,47),(42,55),(40,63),(36,65),(32,63),(30,55),(23,47)],'fourrure',9,amb=2.3,force=4.4)
    s.forme([(32.5,48),(39.5,48),(41,58),(36,60),(31,58)],'fourrure',4,amb=3.2,cont=0);s.forme([(32.5,56),(39.5,56),(38,59.5),(34,59.5)],'noir',2,amb=2)
    s.texte(26,43,'kk................kk\n.kkkk..........kkkk.\n..kaakk......kkaak..\n...kabk......kbak...\n....kk........kk....',{'k':R['noir'][0],'a':R['braise'][4],'b':R['braise'][6]})
    s.texte(30,60,'kkkkkkkkkkkk\n.wkrrrrrrkw.\n.wkkrrrrkkw.\n..w.kkkk.w..',{'k':R['noir'][0],'w':R['lin'][6],'r':R['rouge'][3]})
def hydre(s):
    for a,b,c,d in(((36,66),(16,60),(22,40),-1),((37,66),(58,60),(51,40),1),((36,67),(33,50),(36,34),0)):
        s.meche(a,b,c,9,6,'verre',2.7);x,y=c;q=[(x-4,y-3),(x+(5 if d>=0 else 2),y-5),(x+(11 if d>0 else 4),y),(x+(10 if d>0 else 3),y+4),(x-1,y+5),(x-5,y+2)] if d>0 else [(2*x-u,v) for u,v in[(x-4,y-3),(x+5,y-5),(x+11,y),(x+10,y+4),(x-1,y+5),(x-5,y+2)]] if d<0 else [(x-6,y-3),(x,y-7),(x+6,y-3),(x+4,y+6),(x,y+9),(x-4,y+6)]
        s.forme(q,'verre',5,amb=2.4)
        if d: s.px([x+d*3,x+d*4],[y-1,y-1],R['braise'][5]);s.ligne([(x+d*4,y+2),(x+d*9,y+2)],R['verre'][0]);s.px([x+d*7,x+d*9],[y+3,y+3],R['lin'][6]);s.ligne([(x+d*11,y+2),(x+d*13,y+4)],R['rouge'][4])
        else: s.px([x-3,x-2,x+2,x+3],[y,y+1,y+1,y],R['braise'][5]);s.ligne([(x-3,y+5),(x+3,y+5)],R['verre'][0]);s.px([x-2,x+2],[y+6,y+6],R['lin'][6]);s.ligne([(x,y+7),(x,y+11)],R['rouge'][4])
def nornes(s):
    for k,(x,r) in enumerate(((25,'or'),(36,'glace'),(47,'rouge'))):
        s.forme([(x-1.2,28),(x+1.2,28),(x+1.2,66),(x-1.2,66)],'brun',2,lisse=False,amb=2.8);rond(s,x,43+3*(k==1),5,9,r,5,amb=2.2,force=4.6)
        for q in range(-7,8,2): w=5*math.sqrt(1-(q/9)**2);s.ligne([(x-w,43+3*(k==1)+q+1),(x+w,43+3*(k==1)+q-1)],R[r][2])
        rond(s,x,57+2*(k==1),5.5,2.2,'pierre',2,amb=3)
def casque(s):
    s.forme([(24,42),(27,33),(36,29),(45,33),(48,42),(48,56),(44,66),(39.5,66),(38,54),(34,54),(32.5,66),(28,66),(24,56)],'bronze',8,amb=2,force=4.7)
    s.texte(25,43,'...kkkkk......kkkkk...\n..kkkkkkkk..kkkkkkkk..\n...kkaakkk..kkkaakk...\n....kkkkk....kkkkk....\n......kk......kk......',{'k':R['noir'][0],'a':R['braise'][5]});s.forme([(34.5,40),(37.5,40),(38,55),(36,57),(34,55)],'or',2,lisse=False,amb=2.6);s.forme([(34,56),(38,56),(38.6,67),(33.4,67)],'noir',2,lisse=False,cont=0,amb=1)
    for k in range(13): u=math.radians(190+13.3*k);s.meche((36+10*math.cos(u),38+9*math.sin(u)),(36+13*math.cos(u),37+13*math.sin(u)),(36+17*math.cos(u+.1),38+15*math.sin(u+.1)),4,2,'rouge',3-.08*abs(k-4))
def draupnir(s):
    q=np.abs(np.hypot((xx-36)/16,(yy-47)/16)-.8)<.2;s.pose(q,'or',s.vol(q,3.4,amb=2.1,force=4.8),1)
    for k in range(16): u=k*math.pi/8;s.px([36+12.8*math.cos(u)],[47+12.8*math.sin(u)],R['or'][1]);s.px([36+12.8*math.cos(u)-1],[46+12.8*math.sin(u)],R['or'][6])
    for x,y in((36,62),(24,55),(48,55),(27,35),(45,35)): q=np.abs(np.hypot(xx-x,yy-y)-2.8)<1;s.pose(q,'or',s.vol(q,1.5,amb=3),1)
    s.forme([(31,32),(36,26),(41,32),(36,37)],'rouge',4,lisse=False,amb=2.4,force=4.8);s.px([34,35],[31,30],R['rouge'][6])
def lyre(s):
    rond(s,36,58,12,9,'bronze',8,amb=2,force=4.6)
    for sx in(-1,1): s.meche((36+sx*8,56),(36+sx*19,43),(36+sx*10,28),4.6,3.4,'or',3.4 if sx<0 else 2.8,pointe=False)
    s.forme([(22,30),(50,30),(50,33.5),(22,33.5)],'or',2,lisse=False,amb=2.6)
    for k in range(5): s.ligne([(31+2.5*k,34),(32+2*k,60)],R['lin'][5])
    s.forme([(30,60),(42,60),(42,62.5),(30,62.5)],'brun',2,lisse=False,amb=2.4)
def eventail(s):
    for k,(u,r) in enumerate(((-.42,'bleu'),(0,'rouge'),(.42,'verre'))):
        c,q=math.cos(u),math.sin(u);X=36+u*22;Y=45+abs(u)*6;f=lambda a,b:(X+a*c-b*q,Y+a*q+b*c)
        s.forme([f(-9,-14),f(9,-14),f(9,14),f(-9,14)],'or',2,lisse=False,amb=2.5);s.forme([f(-7,-12),f(7,-12),f(7,12),f(-7,12)],r,6,lisse=False,amb=2,cont=0);x,y=f(0,0);rond(s,x,y,3.6,3.6,'or',3,amb=2.7)
    x,y=36,45;s.texte(34,42,'.kkk.\nk...k\n...k.\n..k..\n.....\n..k..',{'k':R['or'][0]})
def gemme(s):
    for k in range(12): u=k*math.pi/6;s.ligne([(36+17*math.cos(u),46+17*math.sin(u)),(36+21*math.cos(u),46+21*math.sin(u))],R['or'][5 if k%2 else 4])
    P=dict(a=(26,33),b=(46,33),c=(53,42),d=(36,63),e=(19,42),f=(30,42),g=(42,42),h=(36,33))
    s.forme([P[k] for k in'abcde'],'glace',5,lisse=False,cont=2)
    for q,t in(('aef',5),('ahf',6),('hfg',4.4),('hbg',3.6),('bgc',2.6),('efd',4),('fgd',2.8),('gcd',1.6)): m=s.masque([P[k] for k in q],False);s.pose(m,'glace',np.full((H,W),float(t)),0)
    etin(s,((25,30,2),(49,57,1)),'or')
def oeil(s):
    s.forme([(16,46),(26,36),(36,33),(46,36),(56,46),(46,55),(36,58),(26,55)],'or',5,amb=2.2);s.forme([(20,46),(28,39),(36,37),(44,39),(52,46),(44,52),(36,54),(28,52)],'lin',6,amb=2.8)
    rond(s,36,45.5,7,7.4,'braise',6,amb=2);rond(s,36,45.5,2,5.6,'noir',2,c=0,amb=1);s.px([33,33,34],[42,43,42],R['lin'][6])
    for k in range(7): u=math.radians(200+23*k);s.ligne([(36+20*math.cos(u),44+12*math.sin(u)),(36+24*math.cos(u),44+17*math.sin(u))],R['or'][5])
    s.meche((36,58),(35,62),(36,67),3.4,1,'glace',4)
PQ={'nordique-std':('or',arbre,'fer'),'grecque-std':('bleu',temple,'or'),'nordique-gods':('mer',mjolnir,'or'),'grecque-gods':('nuit',foudre,'or'),'nordique-monsters':('rouge',loup,'fer'),'grecque-monsters':('rouge',hydre,'or'),
'nordique-fates':('bois',nornes,'or'),'grecque-heroes':('cuir',casque,'or'),'nordique-relics':('verre',draupnir,'or'),'grecque-relics':('verre',lyre,'or'),'x-type':('bleu',eventail,'fer'),'x-epic':('violet',gemme,'or'),'x-neuf':('noir',oeil,'or')}
R['violet']=hx('0e0718 27104a 45207c 6c38b0 9c62da c89cf0 f0dcff')
def paquet(k): r,f,a=PQ[k];s=pochette(r,a);f(s);return s
if __name__=='__main__':
    S=Image.new('RGB',(7*300,2*410),'#111')
    for i,k in enumerate(PQ): S.paste(paquet(k).vue(4,(17,17,17)),(i%7*300+6,i//7*410+5))
    S.save('paquets.png')
