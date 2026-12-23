"""cartes rares sans tableau connu : scenes 120x120, d'apres le texte source de chaque carte"""
import bb
if not getattr(bb,'BAS',0): bb.H=120;bb.SH=(int(120*bb.Z),bb.SH[1]);bb._iy,bb._ix=bb.np.mgrid[0:bb.SH[0],0:bb.SH[1]];bb.yy,bb.xx=(bb._iy+.5)/bb.Z,(bb._ix+.5)/bb.Z;bb.BB=bb._B[bb._iy%4,bb._ix%4]
from bb import *
from geants import epaules,meches,poing,casque,pics
C=96
from visages import minois,morpho,fiche,VIS
def cheveux(s,cx,cy,r,l=44,n=8,e=15,w=7,ton=0,seed=1,ond=6):
    g=rr(seed)
    for sx in(-1,1):
        for i in range(n): s.meche((cx+sx*(4+1.6*i),cy-19+1.5*i),(cx+sx*(e+7+1.2*i),cy-4+3*i),(cx+sx*(e+3+1.6*i+g.normal(0,1.5)),cy-10+l*(.7+.045*i)),w,2,r,(2.7 if sx<0 else 2.2)+ton)
def frange(s,cx,cy,r,ton=0,n=7):
    for i in range(n): u=i/(n-1)*2-1;s.meche((cx+u*3,cy-22),(cx+u*12,cy-22+3*abs(u)),(cx+u*15,cy-9+3*abs(u)),7,1.6,r,2.9+ton-.4*u)
def buste(s,cx,cy,r,l=32,ton=0):
    m=s.forme([(cx-l,121),(cx-l+3,cy+36),(cx-l*.6,cy+26),(cx-8,cy+23),(cx+8,cy+23),(cx+l*.6,cy+26),(cx+l-3,cy+36),(cx+l,121)],r,16,amb=1.9+ton,force=4.2)
    g=rr(int(cx+cy*3))
    for i in range(9): u=i/4-1;x=cx+u*l*.8;pli(s,[(cx+u*l*.42,cy+27+abs(u)*5),(x+g.normal(0,1.5),cy+40),(x*1.0+u*4,cy+62)],r,.7,1.2)
    pli(s,[(cx-9,cy+24.6),(cx,cy+28),(cx+9,cy+24.6)],r,.8,1.5)
def ailes(s,cx,cy,R3,l=58,ton=0,a0=-74,pas=13,cotes=(-1,1),n=8):
    for sx in cotes:
        for g_ in range(3):
            for k in range(n-g_): u=math.radians(a0+pas*k);q=(l-14*g_)*(1-.05*k);dx,dy=math.cos(u)*sx,math.sin(u);x0,y0=cx+sx*(13+2*g_),cy;s.meche((x0,y0),(x0+dx*q*.5+sx*2,y0+dy*q*.55-5),(x0+dx*q,y0+dy*q),9-g_,2,R3[g_] if isinstance(R3[g_],str) else R3[g_][k%len(R3[g_])],3.1-.18*k-(sx>0)*.4+ton)
def rayons(s,x,y,r0,r1,n,r='or',a=0):
    for k in range(n): u=k*2*math.pi/n+a;s.ligne([(x+r0*math.cos(u),y+r0*math.sin(u)),(x+(r1+6*(k%2))*math.cos(u),y+(r1+6*(k%2))*math.sin(u))],R[r][5 if k%2 else 3])
def taureau(s,cx,cy,k,r='suie',oe='braise',ton=0):
    F=lambda q:[(cx+a*k,cy+b*k) for a,b in q]
    for sx in(-1,1):
        s.meche(*F([(sx*9,-10),(sx*27,-10),(sx*24,-28)]),8*k,1.4,'lin',3.2);s.forme(F([(sx*11,-7),(sx*22,-9),(sx*25,-4),(sx*14,-1)]),r,3*k,amb=2.2+ton)
    s.forme(F([(-12,-12),(0,-15),(12,-12),(13,-2),(9,10),(8,19),(-8,19),(-9,10),(-13,-2)]),r,11*k,amb=2.2+ton,force=4.4)
    for i in range(5): s.meche(*F([(-6+3*i,-15),(-8+4*i,-10),(-7+3.6*i,-4)]),4.4*k,1.4,r,2.6+ton)
    s.forme(F([(-9,12),(9,12),(10,19),(5,23),(-5,23),(-10,19)]),'aile',5*k,amb=2.4)
    for sx in(-1,1): s.pose(((xx-cx-sx*4.6*k)/(2*k))**2+((yy-cy-17*k)/(1.5*k))**2<1,'noir',1.,0);oeil(s,cx+sx*8*k,cy-1*k,oe,max(.8,k));s.ligne(F([(sx*4,-5),(sx*12,-4)]),R[r][0])
def lion(s,cx,cy,k,r='lionne',cr='terre',ton=0):
    F=lambda q:[(cx+a*k,cy+b*k) for a,b in q];g=rr(8)
    for j in range(3):
        for i in range(16): u=2*math.pi*(i+.5*(j%2))/16;a,b=22-5*j,34-5*j+g.normal(0,1.5);s.meche(*F([(a*.8*math.cos(u),a*.8*math.sin(u)),((a+6)*math.cos(u+.12),(a+6)*math.sin(u+.12)),(b*math.cos(u),b*math.sin(u))]),8*k,1.4,cr,2.1+.4*j+ton)
    s.forme(F([(-14,-10),(0,-15),(14,-10),(15,2),(9,14),(-9,14),(-15,2)]),r,11*k,amb=2.3+ton,force=4.4)
    s.forme(F([(-9,8),(9,8),(7,18),(0,20),(-7,18)]),'noir',4*k,amb=.8,force=1);[s.meche(*F([(q*6,9),(q*6,13),(q*5.6,17)]),2.6*k,.7,'lin',4.6) for q in(-1,1)]
    for sx in(-1,1): s.forme(F([(0,3),(sx*7,2),(sx*10,7),(sx*6,12),(sx*.6,10)]),r,4*k,amb=2.9+ton);s.forme(F([(sx*3,-5),(sx*11,-8),(sx*10,-3),(sx*5,-2)]),'noir',2,cont=0,amb=.8,force=1);s.px([cx+sx*7*k,cx+sx*7*k+1],[cy-4.6*k]*2,R['braise'][5])
    s.forme(F([(-4.6,0),(4.6,0),(2.6,4),(-2.6,4)]),'suie',3*k,amb=1.8)
def rouleau(s,cx,cy,r,v,l=30,w=7,crete_=None): corps(s,[(cx-l,cy+16),(cx-l*.2,cy+20),(cx+l,cy+12),(cx+l*.5,cy),(cx-l*.7,cy-2),(cx-l*.9,cy-14)],w,w*.8,r,v,1,crete_=crete_)
# --------- GREC
def phanes():
    s=ciel('violet',3.2,1.2,100,(C,46),80,3);etoiles(s,60,120,'or');rayons(s,C,44,44,58,24);halo(s,C,44,70,70,(255,220,130),.6);ailes(s,C,58,('or','or','lin'),60)
    cheveux(s,C,46,'or',40);buste(s,C,46,'hale',30);minois(s,C,46,1,'hale','braise',so='brun',v=morpho('carte0',['coeur', 'grandsyeux', 'droit', 'pulpeuse']));frange(s,C,46,'or')
    corps(s,[(66,112),(96,100),(130,92),(122,80),(92,86),(70,80),(66,64),(74,54)],5.4,4,'verre','peste',1);tete(s,76,52,.75,1,'verre',-.1,.3,None,'or','lin')
    s.forme([(56,121),(58,100),(66,108),(74,98),(82,110),(92,102),(102,112),(112,100),(120,109),(128,98),(134,104),(136,121)],'lin',18,lisse=False,amb=2.3);return s
def chronos():
    s=ciel('nuit',4,1.2,110,(C,50),80,3);etoiles(s,90,120);rayons(s,C,50,48,60,12);ailes(s,C,62,('bleu','argent','lin'),62);rouleau(s,C,96,'bronze','peste',38,9,'bleu')
    taureau(s,C-34,62,.86);lion(s,C+34,60,.78);cheveux(s,C,46,'argent',34);visage(s,C,46,.92,'hale','or',gueule=0,sourcil='argent');meches(s,C,64,9,17,30,'argent',7,5.6);return s
def arke():
    s=ciel('nuit',4,1.,110);[s.pose(((xx-x)/30)**2+((yy-y)/9)**2<1,'nuit',1.8+1.5*(yy<y)+BB,0) for x,y in((60,14),(110,8),(140,24))]
    for i,c in enumerate(('rouge','braise','or','verre','ecume','violet')): e=np.abs(np.hypot((xx-C),(yy-118)*1.05)-(104-4*i))<2;s.pose(e,c,3.4+BB,0)
    ailes(s,C,60,(('violet','bleu','ecume','verre'),('or','braise','rouge'),'lin'),60,cotes=(-1,));ailes(s,C,60,(('violet','bleu','ecume','verre'),('or','braise','rouge'),'lin'),34,cotes=(1,),n=5)
    for x,y,c,a in((128,34,'or',6),(140,52,'ecume',-7),(146,82,'violet',5),(128,96,'braise',8),(138,20,'verre',-6)): s.meche((x-a,y-6),(x,y-2),(x+a,y+8),6,1.4,c,3)
    cheveux(s,C,48,'brun',46);buste(s,C,48,'lin',30);minois(s,C,48,1,'chair','ecume',dur=.8,v=morpho('carte1',['longue', 'percants', 'aquilin', 'moue']));frange(s,C,48,'brun');return s
def zagreus():
    s=ciel('suie',3.4,1.,120,(C,66),80,2.6)
    for x,y in((52,30),(96,18),(140,30)): visage(s,x,y,.86,'lin','braise',gueule=.35,ton=-1.1)
    s.c=np.where(((yy<56)[...,None]),(s.c*.62).astype(np.uint8),s.c);halo(s,C,72,46,50,(255,190,110),.45)
    cheveux(s,C,66,'noir',30,7);buste(s,C,66,'violet',26);[s.meche((C+q*9,50),(C+q*17,46),(C+q*15,34),6,1.2,'lin',3.2) for q in(-1,1)];minois(s,C,66,.94,'chair','or',so='noir',v=morpho('carte2',['losange', 'amande', 'retrousse', 'narquois', 'arques']))
    frange(s,C,67,'noir');[s.forme([(x-4,y),(x,y-4),(x+4,y),(x,y+3)],'verre',2.4,amb=2.4) for x,y in((82,48),(90,45),(102,45),(110,48))];[s.px([x],[y],R['violet'][5]) for x,y in((86,50),(106,50),(96,46))]
    m=np.hypot(xx-60,yy-94)<12;s.pose(m,'or',s.vol(m,4,amb=2.4),1);m=np.hypot(xx-60,yy-94)<9;s.pose(m,'glace',2.4+3*(np.abs((xx-60)+(yy-94)+3)<3),1);s.forme([(57,106),(63,106),(63,121),(57,121)],'or',3,lisse=False)
    s.forme([(122,90),(144,90),(142,97),(133,112),(124,97)],'rouge',7,lisse=False,amb=2.3);s.ligne([(123,94),(143,94)],R['or'][5]);s.forme([(131,82),(135,82),(135,90),(131,90)],'brun',2,lisse=False);return s
def despoina():
    s=ciel('noir',3.4,1.1,120)
    for x in(46,146): s.forme([(x-9,0),(x+9,0),(x+9,121),(x-9,121)],'marbre',8,lisse=False,amb=1.2);[s.ligne([(x-5+4*i,0),(x-5+4*i,120)],R['marbre'][1]) for i in range(4)]
    for x in(64,128): s.forme([(x-3,60),(x+3,60),(x+1.6,121),(x-1.6,121)],'bronze',3,lisse=False);flammes(s,x-6,x+6,60,26,1,4,int(x));halo(s,x,46,40,44,(255,150,60),.6)
    buste(s,C,52,'bleu',34,.1);s.forme([(C-24,84),(C-22,44),(C-14,24),(C,17),(C+14,24),(C+22,44),(C+24,84),(C,96)],'bleu',11,amb=2.1);s.forme([(C-15,72),(C-15,44),(C-8,32),(C,29),(C+8,32),(C+15,44),(C+15,72),(C,82)],'noir',8,amb=.8,force=1.2)
    for q in range(-3,4): s.meche((C+q*4,30),(C+q*5.4,54),(C+q*4.8,82-abs(q)*2),6,3,'lin',1.7-.25*abs(q),0)
    s.c[(np.abs(xx-C)<14)&(yy>34)&(yy<74)&(BB>.12)]=R['noir'][1];[s.px([C+q*6,C+q*6+1,C+q*6-1],[52,52,52],R['or'][5]) for q in(-1,1)]
    s.forme([(C-17,33),(C-14,22),(C-8,26),(C,16),(C+8,26),(C+14,22),(C+17,33),(C,28)],'or',2.6,lisse=False,amb=2.5)
    s.forme([(C-14,96),(C+14,96),(C+16,112),(C-16,112)],'bois',5,lisse=False,amb=2.6);s.forme([(C-17,92),(C+17,92),(C+16,98),(C-16,98)],'or',2.4,lisse=False,amb=2.4);return s
def kairos():
    s=ciel('bleu',4.6,1.5,110);[s.pose(((xx-x)/l)**2+((yy-y)/5)**2<1,'bleu',4.6+(yy<y)+BB*.6,0) for x,y,l in((50,30,24),(140,18,28),(132,70,22),(54,84,20))]
    ailes(s,C,64,('lin','or','lin'),58);buste(s,C,50,'chair',30);s.forme([(C-32,100),(C-8,78),(C+12,121),(C-34,121)],'rouge',8,amb=2.2);minois(s,C,50,1,'chair','verre',so='brun',masc=1,v=morpho('carte3',['carree', 'lourds', 'droit', 'petite']))
    for i in range(5): s.meche((C-3+2*i,31),(C-9+3*i,24),(C-13+3.6*i,46+3*abs(i-2)),7,1.6,'brun',2.8)
    s.forme([(112,100),(158,84),(160,88),(118,110)],'fer',4,lisse=False,amb=2.8);s.forme([(98,112),(114,101),(119,109),(104,119)],'brun',3,lisse=False)
    s.ligne([(133,60),(133,90)],R['or'][2]);s.ligne([(132,60),(132,90)],R['or'][5]);s.forme([(118,65),(147,57),(147,60),(118,68)],'or',2,lisse=False,amb=2.8)
    for x,y in((119,67),(146,59)): s.ligne([(x,y),(x-6,y+14)],R['or'][4]);s.ligne([(x,y),(x+6,y+14)],R['or'][4]);s.forme([(x-8,y+14),(x+8,y+14),(x+4,y+19),(x-4,y+19)],'or',3,amb=2.4)
    return s
def lyssa():
    s=ciel('nuit',2.6,1.,120,(C,50),76,2.4);halo(s,C,54,70,70,(190,30,50),.55);g=rr(5)
    for i in range(11):
        u=math.radians(-172+16.4*i);r0=16;L=38+7*(i%3);p=[(C+r0*math.cos(u),44+r0*math.sin(u)),(C+(r0+12)*math.cos(u+.25),44+(r0+12)*math.sin(u+.25)),(C+L*math.cos(u-.12),44+L*.92*math.sin(u-.12))];corps(s,p,4.6,3.4,('verre','mousse')[i%2],'peste',1 if i<6 else -1,n=70);sx=-1 if i<6 else 1;tete(s,p[2][0]+sx*2,p[2][1],.5,sx,('verre','mousse')[i%2],0,.6,None,'braise','lin',dents=False)
    buste(s,C,50,'noir',32,.3);minois(s,C,50,1.06,'chair','braise',lev='rouge',dur=1.2,v=morpho('carte4',['fine', 'tombants', 'nezlong', 'sourire']));frange(s,C,49,'noir')
    for sx in(-1,1): s.ligne([(C+sx*7,54),(C+sx*8,62),(C+sx*7,68)],R['rouge'][3]);[s.meche((C+sx*(6+4*i),28+i),(C+sx*(16+3*i),30+4*i),(C+sx*(18+2*i),52+5*i),5,1.4,'noir',2.5) for i in range(4)]
    s.forme([(C-26,96),(C+26,96),(C+28,101),(C-28,101)],'or',2.4,lisse=False,amb=2.3);return s
def cabiri():
    s=ciel('nuit',4.8,1.2,70);etoiles(s,60,50);s.pose(yy>66,'mer',2.6+1.4*(np.sin(yy*1.5+np.sin(xx*.2)*2)>.6),0);s.forme([(80,64),(112,64),(106,71),(86,71)],'brun',3,lisse=False);s.ligne([(96,64),(96,40)],R['brun'][4]);s.forme([(84,42),(108,42),(110,58),(82,58)],'lin',6,amb=2.3)
    for x,r,b in((64,'rouge','noir'),(128,'bleu','brun')):
        y=62;buste(s,x,y,r,28);cheveux(s,x,y,b,30,6,13);minois(s,x,y,.95,'hale','ecume',so=b,masc=1,lev='terre',v=morpho('carte5'+str(int(x)),['ronde', 'ecartes', 'nezlarge', 'rieur', 'pattes']));meches(s,x,y+11,7,11,20,b,int(x),4.6,.3,1.5)
        s.forme([(x-16,y-8),(x-13,y-18),(x-3,y-34),(x+3,y-34),(x+13,y-18),(x+16,y-8),(x,y-12)],r,8,amb=2.4);[s.px([x+a,x+a],[y-20+b_,y-21+b_],R['or'][5]) for a,b_ in((-7,3),(0,-2),(7,3),(0,6))]
    s.forme([(93,84),(99,84),(98,121),(94,121)],'bronze',3,lisse=False);flammes(s,88,104,84,24,1,5,6);halo(s,96,72,54,48,(255,160,70),.6);poing(s,96,106,.7,1,'hale');return s
def campe():
    s=ciel('suie',2.6,1.,120,(C,60),80,2.4);[s.forme([(x-2.4,0),(x+2.4,0),(x+2.4,121),(x-2.4,121)],'fer',2.4,lisse=False,amb=1.2) for x in range(42,156,16)]
    corps(s,[(118,121),(148,104),(150,70),(136,36),(108,14),(84,14)],8,5,'suie','peste',-1,crete_='suie');s.forme([(86,8),(94,14),(88,22),(78,20)],'suie',5,amb=2.4);s.meche((82,14),(68,14),(66,30),7,1,'rouge',3.2)
    for i,(x,y,sx) in enumerate(((54,46,-1),(48,70,-1),(54,96,-1),(138,52,1),(146,76,1),(138,100,1))): corps(s,[(C+sx*16,96),(C+sx*28,y+18),(x-sx*4,y+4),(x,y)],5.4,4.4,('mousse','loup','verre')[i%3],'peste',sx,n=90);tete(s,x+sx*3,y,.78,sx,('mousse','loup','verre')[i%3],0,.6,None,'braise','lin','mousse')
    cheveux(s,C,52,'noir',50,8);buste(s,C,52,'fer',28);[s.forme(arc(C-20+10*i,92+j*8,6,6,10,170,4),'fer',2,lisse=False,amb=2.6-.2*j) for j in range(3) for i in range(5)];minois(s,C,52,1.06,'chair','braise',dur=.8,v=morpho('carte6',['maigre', 'percants', 'aquilin', 'triste', 'creux']));frange(s,C,52,'noir');return s
def ophio():
    s=ciel('nuit',4.4,1.2,80);etoiles(s,50,60);crete(s,84,16,'mousse',2,4);s.pose(yy>90,'mer',2.8+1.4*(np.sin(yy*1.6+np.sin(xx*.18)*2)>.5),1)
    corps(s,[(116,84),(146,96),(154,74),(138,58),(146,36),(136,24)],12,3,'ecume','mousse',-1,crete_='verre');s.meche((136,25),(130,14),(120,16),7,1,'verre',3);s.meche((137,25),(144,12),(152,14),7,1,'verre',2.6)
    s.forme([(66,66),(110,58),(128,76),(122,104),(74,108)],'suie',18,amb=2.2);[s.forme([(x-6,88),(x+6,88),(x+5,112),(x-5,112)],'suie',6,amb=2.) for x in(74,104)];[s.forme([(x-6,110),(x+6,110),(x+7,117),(x-7,117)],'noir',3,lisse=False,amb=2.6) for x in(74,104)]
    taureau(s,82,56,1.16,'suie','or',.3);m=yy>104+2*np.sin(xx*.2);s.pose(m&(BB>-.2),'mer',3+1.4*(np.sin(yy*1.4+xx*.1)>.6),0);return s
def atlantis():
    s=ciel('braise',3.6,1.,40);s.pose(yy>30,'mer',2.6+1.3*(np.sin(yy*1.2+np.sin(xx*.16)*2)>.6),0)
    for i,(rx,ry) in enumerate(((56,34),(46,27.6),(38,22.4),(28,16),(20,11))):
        d=((xx-C)/rx)**2+((yy-74)/ry)**2<1;e=((xx-C)/rx)**2+((yy-78)/ry)**2<1
        if i%2==0: s.pose(e,'terre',1.8+BB,1);s.pose(d,('marbre','or','lin')[i//2],3.4+BB*.8+(yy<74),1)
        else: s.pose(d,'ecume',3+1.3*(np.sin(yy*1.8+xx*.2)>.6),1)
    g=rr(4)
    for k in range(34):
        u=k*2*math.pi/34;q=(51,31) if k%2 else (33,19.4);x,y=C+q[0]*math.cos(u),74+q[1]*math.sin(u)
        if abs(x-C)>9 or y<74: s.forme([(x-2.6,y-5-3*g.random()),(x+2.6,y-5),(x+2.6,y+1),(x-2.6,y+1)],'marbre',2,lisse=False,amb=2.6);s.forme([(x-3.4,y-5),(x,y-9),(x+3.4,y-5)],'rouge',2,lisse=False,amb=2.8)
    s.forme([(C-15,72),(C+15,72),(C+15,77),(C-15,77)],'marbre',2,lisse=False,amb=3);[s.forme([(x-1.6,56),(x+1.6,56),(x+1.6,72),(x-1.6,72)],'or',1.6,lisse=False,amb=2.8) for x in(84,90,96,102,108)];s.forme([(C-17,56),(C,45),(C+17,56)],'or',4,lisse=False,amb=2.6)
    # la vague
    m=(yy<26+18*np.clip((xx-104)/52,0,1)**1.4*3.2)&(yy>30-34*np.clip((xx-100)/50,0,1))&(xx>104);s.pose(m,'ecume',2+2.6*(np.sin((xx*.6-yy*.5))>.2)+BB,1)
    for i in range(12): y=2+i*6;x=118+6*math.sin(i*.9)-i*.9*0;s.meche((x+16,y),(x+2,y-3),(x-8,y+6),8,2,'ecume',4.2)
    return s
def achille():
    s=ciel('braise',4.4,1.2,90);m=xx>C;s.pose(m,'bleu',np.clip(1.8+3.6*np.clip(yy/80,0,1)+BB*.9,1,6),0)
    s.forme([(36,84),(36,56),(44,56),(44,50),(52,50),(52,58),(62,58),(62,46),(72,46),(72,62),(84,62),(84,84)],'suie',5,lisse=False,amb=1.6);flammes(s,34,90,62,34,1,7,4);sol(s,84,'suie',2.6);disque(s,136,28,8,'or')
    m=(yy>70+6*np.sin(xx*.08))&(xx>C);s.pose(m,'mousse',3.4+BB+(yy<74),0);s.forme([(126,66),(144,66),(144,78),(126,78)],'lin',4,lisse=False);s.forme([(123,66),(135,57),(147,66)],'terre',3,lisse=False);[s.meche((x,96),(x+1,88),(x+3,80),2.4,1,'or',3.4) for x in range(128,156,4)]
    buste(s,C,58,'bronze',34);[s.forme(arc(C+q*28,94,15,14,185,355,12),'bronze',6,lisse=False,amb=2.2) for q in(-1,1)];minois(s,C,58,1,'hale','ecume',so='or',masc=1,lev='terre',v=morpho('carte7',['large', 'lourds', 'casse', 'sourire', 'epais']));casque(s,C,55,1.02,'bronze','rouge')
    s.c=np.where(((xx>C)&(xx<C+30)&(yy>18)&s.a&(BB>.28))[...,None],np.clip(s.c*.8+np.array([10,20,40]),0,255).astype(np.uint8),s.c);return s
# --------- NORDIQUE
def od():
    s=ciel('braise',4,1.1,74);disque(s,C,62,15,'braise',6);halo(s,C,62,60,46,(255,190,90),.5);crete(s,72,22,'nuit',2.4,7);m=(np.abs(xx-C)<3+(yy-72)*.62)&(yy>72);sol(s,72,'mousse',2.2);s.pose(m,'terre',3.2+BB*1.2,0)
    s.forme([(C-20,113),(C-17,72),(C-12,56),(C,51),(C+12,56),(C+17,72),(C+21,113),(C+8,110),(C,114),(C-9,110)],'bleu',12,amb=2.);[s.ligne([(C+q*5,64),(C+q*9,108)],R['bleu'][1]) for q in(-1.4,-.4,.6,1.5)]
    s.forme([(C-9,56),(C-8,42),(C,38),(C+8,42),(C+9,56)],'brun',6,amb=2.2);s.forme([(C-19,45),(C,39),(C+19,45),(C+8,49),(C-8,49)],'cuir',4,amb=2.4);s.forme([(C-9,43),(C-6,30),(C+2,27),(C+8,33),(C+9,43)],'cuir',5,amb=2.5)
    s.forme([(121,30),(124,30),(126,117),(122,117)],'brun',2,lisse=False,amb=2.8);s.forme(capsule((112,74),(122,70),5,4),'bleu',4,amb=2.4);g=rr(12)
    for a,b in g.random((15,2)): x,y=40+a*112,14+b*98;s.meche((x,y-6),(x+.5,y-2),(x,y+3),3+2*b,4.4,'or',3.6,1,False);s.px([x-1],[y],R['or'][6])
    return s
def dog(s,x,y):
    s.forme([(x-12,121),(x-12,y+20),(x-6,y+10),(x+7,y+10),(x+13,y+22),(x+13,121)],'cuir',9,amb=2.2);[s.forme([(x+q*8,y-9),(x+q*14,y-6),(x+q*14,y+7),(x+q*8,y+3)],'brun',4,amb=2.2) for q in(-1,1)]
    s.forme([(x-9,y-8),(x,y-12),(x+9,y-8),(x+9,y+2),(x+5,y+11),(x-5,y+11),(x-9,y+2)],'cuir',8,amb=2.5);s.forme([(x-5,y+2),(x+5,y+2),(x+5,y+10),(x-5,y+10)],'peste',4,cont=0,amb=3);s.forme([(x-3,y+2),(x+3,y+2),(x,y+6)],'noir',2,amb=2);[oeil(s,x+q*4.6,y-2,'or',.8) for q in(-1,1)];s.ligne([(x-3,y+9),(x,y+8),(x+3,y+9)],R['noir'][0])
def nehal():
    s=ciel('ecume',5,1.8,90);s.forme([(44,121),(44,40),(58,20),(C,8),(134,20),(148,40),(148,121)],'pierre',9,lisse=False,amb=2.6,grain=.4);s.forme([(54,121),(54,46),(66,28),(C,18),(126,28),(138,46),(138,121)],'nuit',7,lisse=False,amb=1.6);[s.forme([(x-4,46),(x+4,46),(x+4,121),(x-4,121)],'marbre',4,lisse=False,amb=2.4) for x in(50,142)]
    cheveux(s,C,52,'roux',32);buste(s,C,52,'verre',34);s.forme([(C-32,96),(C-24,78),(C,74),(C+24,78),(C+32,96),(C,104)],'rouge',10,amb=2.3);m=np.hypot(xx-C,yy-84)<5;s.pose(m,'or',s.vol(m,4,amb=2.4),1)
    minois(s,C,52,1,'chair','verre',so='roux',v=morpho('carte8',['ovale', 'amande', 'nezfin', 'petite']));frange(s,C,52,'roux');s.forme([(C-19,38),(C-16,26),(C,20),(C+16,26),(C+19,38),(C,32)],'lin',6,amb=2.3)
    for x,y in((108,95),(118,92),(128,95),(113,88),(123,86)): m=np.hypot(xx-x,yy-y)<6;s.pose(m,'rouge' if x%2 else 'braise',s.vol(m,5,amb=2),1);s.px([x-2],[y-3],R['lin'][6])
    s.forme([(100,97),(136,97),(131,116),(105,116)],'peste',7,lisse=False,amb=2.3);[s.ligne([(103,y),(133,y)],R['peste'][1]) for y in(102,107,112)];[s.ligne([(x,98),(x+1,115)],R['peste'][5]) for x in range(106,133,6)];dog(s,66,88);return s
def metier(s,y0=12,y1=104,ton=0):
    for x in(46,146): s.forme([(x-4,y0-6),(x+4,y0-6),(x+4,121),(x-4,121)],'bois',4,lisse=False,amb=2.8)
    s.forme([(38,y0),(154,y0),(154,y0+7),(38,y0+7)],'bois',4,lisse=False,amb=3);[s.ligne([(x,y0+7),(x,y1)],R['rouge'][3 if (x//4)%2 else 2]) for x in range(54,140,4)]
def crane(s,x,y,k=1): s.forme([(x-6*k,y-3*k),(x-4*k,y-8*k),(x+4*k,y-8*k),(x+6*k,y-3*k),(x+4*k,y+3*k),(x+3.4*k,y+7*k),(x-3.4*k,y+7*k),(x-4*k,y+3*k)],'lin',5*k,amb=2);[s.pose(np.hypot(xx-x-q*2.6*k,yy-y+2*k)<1.7*k,'noir',1.,0) for q in(-1,1)];s.ligne([(x-2,y+5*k),(x+2,y+5*k)],R['noir'][1])
def tisseuses():
    s=ciel('nuit',2.4,1.,120,(C,50),80,2.6);metier(s,10,98);halo(s,C,40,70,50,(200,40,50),.4)
    m=(yy>17)&(yy<46+2*np.sin(xx*.5))&(xx>53)&(xx<140);s.pose(m,'rouge',2.6+1.1*((xx//4+yy//3)%2)+BB*.6,1);[s.ligne([(54,y),(139,y)],R['rouge'][5]) for y in(24,38)]
    for x in range(60,140,13): crane(s,x,104)
    s.forme([(44,56),(120,50),(132,53),(120,56),(44,60)],'fer',3,lisse=False,amb=2.8);s.forme([(40,50),(45,50),(45,66),(40,66)],'or',2,lisse=False);s.forme(capsule((28,59),(40,58),2.6,2.6),'cuir',3)
    for x,sx,r in((66,1,'noir'),(126,-1,'or')): buste(s,x,82,'violet' if sx>0 else 'bleu',21);cheveux(s,x,80,r,32,6,12,6);minois(s,x,80,.86,'chair','glace',dur=.8,v=morpho('carte9'+str(int(x)),['coeur', 'grandsyeux', 'droit', 'pulpeuse']));frange(s,x,81,r,0,5)
    for x in(76,96,116): s.ligne([(x,62),(x+10,70)],R['brun'][5]);s.meche((x+10,70),(x+12,70),(x+14,74),3.4,1,'fer',3.6)
    return s
def toile_guerre():
    s=ciel('rouge',4.8,1.2,100);disque(s,C,30,15,'lin');halo(s,C,30,60,50,(255,120,90),.5);crete(s,84,14,'suie',1.8,14)
    for x,sx,r,b in((62,-1,'fer','or'),(130,1,'bronze','noir')):
        buste(s,x,58,r,25);cheveux(s,x,56,b,42,7,13,6);minois(s,x,56,.92,'hale','glace',so='brun',dur=2,v=morpho('carte10'+str(int(x)),['longue', 'percants', 'aquilin', 'moue']));frange(s,x,57,b,0,6)
        s.forme([(x-15,46),(x-12,36),(x,31),(x+12,36),(x+15,46),(x,42)],r,6,amb=2.4,force=4.6)
    g=np.where((yy.astype(int)//5)%2,3,-3)+3*np.sin(yy*.5)
    for sx in(-1,1):
        m=(yy>88+3*np.sin(xx*.3))&(sx*(xx-C)>5+g*sx+ (118-yy)*.12)&(np.abs(xx-C)<50);s.pose(m,'rouge',2.7+1.2*((xx//4+yy//3)%2)+BB*.6,1);[s.meche((C+sx*(11-2*(k%2)),92+6*k),(C+sx*5,93+6*k),(C+sx*2,90+6*k),2,.7,'rouge',4.4,0) for k in range(5)];poing(s,C+sx*24,91,.72,-sx,'hale')
    return s
def harpe():
    s=ciel('mousse',2.4,.9,120,(C,40),70,2.2);[s.forme([(x-10,y-7),(x+10,y-7),(x+10,y+6),(x-10,y+6)],'pierre',5,lisse=False,amb=1.6) for y in range(6,120,14) for x in(38+(y//14%2)*6,154-(y//14%2)*6)]
    epaules(s,C-8,62,30,'hale',0,60);cheveux(s,C-8,36,'roux',34);minois(s,C-8,40,1,'hale','ecume',so='roux',dur=.8,masc=1,lev='terre',v=morpho('carte11',['losange', 'amande', 'retrousse', 'narquois', 'arques']));frange(s,C-8,39,'roux');meches(s,C-8,53,9,13,20,'roux',5,5)
    for y in(74,82,90): s.forme([(60,y),(116,y-2),(116,y+3),(60,y+5)],'peste',2,lisse=False,amb=2.6)
    s.forme([(114,110),(110,58),(118,50),(122,54),(120,106)],'or',4,amb=2.4);s.forme([(114,54),(128,42),(146,50),(148,57),(130,52),(118,60)],'or',4,amb=2.6);s.forme([(114,106),(146,52),(151,56),(120,114)],'bois',4,lisse=False,amb=3);[s.ligne([(119+4*i,56-1.5*min(i,3)),(119+4*i,102-6.6*i)],R['lin'][5]) for i in range(7)]
    for x,y,sx,r,fe in((50,100,1,'verre',1),(66,112,1,'mousse',1),(140,108,-1,'verre',1),(150,88,-1,'loup',1)): corps(s,[(x-sx*24,y+12),(x-sx*16,y+2),(x-sx*7,y+7),(x,y)],5.4,4.6,r,'peste',sx,n=90);tete(s,x+sx*3,y,.82,sx,r,.25,0,None,'or','lin',ferme=fe)
    corps(s,[(34,66),(46,58),(38,44),(46,36)],5,4.6,'rouge','peste',1,n=90);tete(s,50,36,.78,1,'rouge',.1,.9,None,'braise','lin');return s
def enigme():
    s=ciel('nuit',4,1.1,110);etoiles(s,40,60);s.forme([(108,96),(156,92),(150,108),(114,108)],'bois',4,amb=2.6);s.meche((152,94),(160,86),(154,78),5,1.4,'bois',3);flammes(s,110,150,96,48,1,7,3);halo(s,134,80,56,60,(255,140,50),.6)
    buste(s,80,56,'nuit',40,1);cheveux(s,80,56,'argent',52);visage(s,80,58,.98,'hale','glace',gueule=0,sourcil='argent')
    x,y=80+7.6*.98,58-1.4;s.pose(((xx-x)/5.4)**2+((yy-y)/3.6)**2<1,'noir',1.4,1);s.ligne([(x-4,y-7),(x+2,y+7)],R['hale'][2]);s.ligne([(62,42),(98,64)],R['cuir'][2])
    meches(s,80,76,11,20,34,'argent',5,5.6);s.forme([(38,46),(56,38),(80,34),(104,38),(124,48),(106,50),(80,46),(54,50)],'bleu',6,amb=2.);s.forme([(60,41),(64,20),(76,8),(90,12),(98,24),(101,42),(80,38)],'bleu',11,amb=2.2);s.forme([(61,38),(80,34),(101,39),(101,43),(80,39),(61,43)],'cuir',2,lisse=False,amb=2.8)
    s.forme([(122,28),(134,22),(148,30),(152,42),(140,40),(126,38)],'noir',6,amb=2.6);s.forme([(114,27),(122,24),(127,30),(121,34)],'noir',4,amb=2.8);s.meche((117,28),(112,29),(107,33),4,1,'fer',3);oeil(s,121,28,'or',.7);[s.meche((136,30),(146,28),(154,34+5*i),5,1.4,'noir',3) for i in range(3)];return s
def njal():
    s=ciel('nuit',2.6,1.,90,(C,60),80,2.6);halo(s,C,50,80,70,(255,110,40),.6);flammes(s,36,156,60,56,1,11,3)
    s.forme([(38,70),(C,18),(154,70),(150,76),(C,30),(42,76)],'bois',5,lisse=False,amb=3);s.forme([(46,74),(C,32),(146,74),(146,121),(46,121)],'suie',9,lisse=False,amb=1.4)
    for x in(48,144): s.forme([(x-5,66),(x+5,66),(x+5,121),(x-5,121)],'bois',4,lisse=False,amb=2.8)
    [s.meche((C+q*2,24),(C+q*10,12),(C+q*18,8),6,1.4,'bois',3.4) for q in(-1,1)];flammes(s,54,74,121,46,3,4,8);flammes(s,120,140,121,46,5,4,9);flammes(s,60,132,52,16,2,8,5)
    halo(s,C,84,40,34,(255,170,80),.45);s.forme([(62,92),(130,92),(132,121),(60,121)],'bois',5,lisse=False,amb=2.8);[s.forme([(x-14,80),(x+14,80),(x+13,96),(x-13,96)],'lin',6,amb=2.4) for x in(80,112)]
    minois(s,80,78,.74,'hale','bleu',so='argent',ferme=1,bouche=0,masc=1,age=1,v=morpho('carte12',['carree', 'lourds', 'droit', 'petite']));cheveux(s,80,78,'argent',22,5,9,5);meches(s,80,87,7,8,14,'argent',4,3.6,.4,1);cheveux(s,112,78,'argent',26,5,10,5,-.3);minois(s,112,78,.74,'chair','bleu',so='argent',ferme=1,bouche=0,v=morpho('carte13',['fine', 'tombants', 'nezlong', 'sourire']));frange(s,112,80,'argent',-.3,5)
    s.forme([(56,104),(66,97),(80,101),(C,98),(112,101),(126,97),(136,104),(138,121),(54,121)],'cuir',10,amb=2.4,grain=.3);[s.pose(((xx-x)/a)**2+((yy-y)/b)**2<1,'lin',4+BB,0) for x,y,a,b in((74,110,7,4),(104,108,9,4),(122,114,5,3))];return s
def haches():
    from betes import fenrir
    s=ciel('rouge',4.6,1.1,90);disque(s,C,40,40,'braise',4.4);halo(s,C,40,80,70,(255,120,50),.5);b=fenrir(0,0,False);d=8;c=np.roll(b.c,int(d*Z),1);a=np.roll(b.a,int(d*Z),1);s.c[a]=c[a]
    def arme(L): 
        for p,r,ra,am in L: s.forme(p,r,ra,lisse=False,amb=am)
    arme([([(48,30),(54,26),(140,114),(134,119)],'brun',3,2.6)]);s.forme([(44,42),(38,26),(48,12),(64,10),(60,22),(66,32),(58,40)],'fer',8,amb=2.4,force=4.6);s.ligne([(39,28),(47,14),(62,11)],R['lin'][6])
    arme([([(148,6),(153,12),(76,96),(69,90)],'fer',4,2.7),([(60,82),(84,106),(80,110),(56,86)],'or',3,2.4),([(66,96),(71,101),(56,115),(51,110)],'cuir',3,2.6)]);s.ligne([(147,12),(74,92)],R['fer'][2]);m=np.hypot(xx-51,yy-114)<5;s.pose(m,'or',s.vol(m,4,amb=2.4),1);return s
G={'grecque':dict(phanes=phanes,arke=arke,zagreus=zagreus,despoina=despoina,kairos=kairos,lyssa=lyssa,cabiri=cabiri,campe=campe,ophiotaurus=ophio,atlantis=atlantis),'nordique':dict(od=od,nehalennia=nehal)}
G['grecque'].update({'chronos-orphic':chronos,'choice-of-achilles':achille});G['nordique'].update({'weavers-of-the-spear-web':tisseuses,'web-of-war':toile_guerre,'gunnars-harp':harpe,'odins-last-riddle':enigme,'burning-of-njal':njal,'axe-age-wolf-age':haches})
def image(f,k=4): return Image.fromarray(f().c[:,int(36*Z):int(156*Z)]).resize((120*k,120*k),0)
def _un(a): return a[0],a[1],image(G[a[0]][a[1]],int(a[2]))
if __name__=='__main__':
    import sys
    from concurrent.futures import ProcessPoolExecutor
    D=sys.argv[1] if len(sys.argv)>1 else None;L=[(m,i,4 if D else 3) for m in G for i in G[m]]
    with ProcessPoolExecutor(4) as E: O=list(E.map(_un,L))
    if D:
        for m,i,im in O: im.save(f'{D}/{i}.webp',lossless=True,quality=90,method=5)
    else:
        S_=Image.new('RGB',(5*366,4*366));[S_.paste(o[2],(n%5*366,n//5*366)) for n,o in enumerate(O)];S_.save('cartes_a.png')
