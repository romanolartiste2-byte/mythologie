"""avatars des personnages : buste 84x84 unites, decrit par une ligne d'attributs tires des textes"""
import os,sys
import bb
from cartes_a import *
from geants import meches,poing,casque
C=96
def disq(s,x,y,r,ra,amb=2.4,cont=1): m=np.hypot(xx-x,yy-y)<r;s.pose(m,ra,s.vol(m,r,amb=amb,mat=ra),cont);return m
def hampe(s,x,y0,y1=100,r='brun',w=1.5): s.forme([(x-w,y0),(x+w,y0),(x+w,y1),(x-w,y1)],r,2,lisse=False,amb=2.6)
# ---- objets tenus, autour de x
def o_lance(s,x): hampe(s,x,22);s.forme([(x-3.4,22),(x,7),(x+3.4,22),(x,26)],'fer',3,lisse=False,amb=2.7);s.ligne([(x,10),(x,23)],R['fer'][6])
def o_epee(s,x): s.forme([(x-2.6,18),(x,10),(x+2.6,18),(x+2.4,62),(x-2.4,62)],'fer',2.6,lisse=False,amb=2.7);s.ligne([(x,16),(x,60)],R['fer'][3]);s.forme([(x-8,62),(x+8,62),(x+8,65),(x-8,65)],'or',2,lisse=False,amb=2.6);hampe(s,x,65,75,'cuir',1.8);disq(s,x,77,2.8,'or')
def o_marteau(s,x): hampe(s,x,44,90,'cuir',1.8);s.forme([(x-12,28),(x+10,28),(x+12,32),(x+12,42),(x+10,46),(x-12,46),(x-13,42),(x-13,32)],'fer',7,lisse=False,amb=2.5,force=4.6);s.forme([(x-9,34),(x+8,34),(x+8,39),(x-9,39)],'or',2,lisse=False,cont=0,amb=2.6)
def o_forge(s,x): hampe(s,x,44,92,'brun',1.6);s.forme([(x-9,32),(x+6,32),(x+10,37),(x+6,43),(x-9,43)],'fer',5,lisse=False,amb=2.4)
def o_hache(s,x): hampe(s,x,24,92,'brun',1.6);s.forme([(x-2,28),(x-12,20),(x-15,34),(x-11,47),(x-2,40)],'fer',6,amb=2.5);s.ligne([(x-12,22),(x-14,34),(x-11,45)],R['fer'][6])
def o_arc(s,x): s.meche((x,48),(x+13,34),(x-3,14),3.4,1.6,'brun',3);s.meche((x,48),(x+13,62),(x-3,82),3.4,1.6,'brun',2.8);s.ligne([(x-3,14),(x-3,82)],R['lin'][5],1);disq(s,x+1,48,2.6,'cuir')
def o_lyre(s,x): [s.meche((x+q*6,66),(x+q*14,48),(x+q*8,32),4,2,'or',3) for q in(-1,1)];s.forme([(x-11,31),(x+11,31),(x+11,34),(x-11,34)],'or',2,lisse=False,amb=2.8);s.forme([(x-9,62),(x+9,62),(x+7,74),(x-7,74)],'cuir',6,amb=2.5);[s.ligne([(x+q,34),(x+q*.8,66)],R['lin'][5],1) for q in(-5,-2.5,0,2.5,5)]
def o_pomme(s,x): poing(s,x,76,.8,-1,_P[0]);disq(s,x,62,7.5,'or',2.4);s.meche((x,56),(x+2,52),(x+5,50),2,1,'brun',2.6);s.meche((x+2,53),(x+7,50),(x+10,53),3.4,1,'verre',3);s.px([x-3],[59],R['or'][6],3)
def o_grenade(s,x): poing(s,x,76,.8,-1,_P[0]);disq(s,x,62,7.5,'rouge',2.4);s.forme([(x-3,56),(x-4,51),(x-1,53),(x,50),(x+1,53),(x+4,51),(x+3,56)],'rouge',2,lisse=False,amb=2.8)
def o_torche(s,x): hampe(s,x,48,92,'brun',2);s.forme([(x-5,44),(x+5,44),(x+3,51),(x-3,51)],'bronze',3,lisse=False);flammes(s,x-7,x+7,45,28,1,4,3);halo(s,x,32,30,30,(255,150,60),.55)
def o_feu(s,x): poing(s,x,80,.8,-1,_P[0]);flammes(s,x-9,x+9,73,34,1,5,4);halo(s,x,58,32,32,(255,150,60),.6)
def o_trident(s,x): hampe(s,x,34,100,'or',1.6);[s.meche((x+q*1.5,38),(x+q*11,36),(x+q*9,14),3.4,1.2,'or',3) for q in(-1,1)];s.forme([(x-2,34),(x,9),(x+2,34)],'or',2,lisse=False,amb=3)
def o_foudre(s,x): halo(s,x,46,26,46,(170,220,255),.8);s.forme([(x+2,8),(x-8,42),(x-1,42),(x-7,80),(x+10,34),(x+2,35),(x+9,8)],'or',4,lisse=False,amb=3.6);s.ligne([(x+4,12),(x-3,38),(x+3,39),(x-3,66)],R['lin'][6])
def o_jarre(s,x): s.forme([(x-5,48),(x+5,48),(x+4,53),(x+12,64),(x+9,84),(x-9,84),(x-12,64),(x-4,53)],'terre',9,amb=2.4);s.forme([(x-7,44),(x+7,44),(x+6,49),(x-6,49)],'terre',2,lisse=False,amb=2.8);[s.ligne([(x-10,y),(x+10,y)],R['noir'][1]) for y in(63,69)];[s.ligne([(x-9+4*i,68),(x-7+4*i,64),(x-5+4*i,68)],R['noir'][1]) for i in range(5)]
def o_fil(s,x): hampe(s,x,20,86,'brun',1.2);m=s.forme([(x-2,26),(x+4,30),(x+8,42),(x+4,56),(x-4,56),(x-8,42),(x-4,30)],'lin',7,amb=2.4);[pli(s,[(x-8,32+4*i),(x,34+4*i),(x+8,31+4*i)],'lin',.6,1.4) for i in range(6)];s.ligne([(x+4,54),(x+7,70),(x+3,84)],R['lin'][5],1)
def o_ble(s,x):
    for q in(-1,0,1): s.ligne([(x,90),(x+q*4,60),(x+q*10,34)],R['or'][3]);[s.meche((x+q*(6+1*i),52-5*i),(x+q*(6+i)+e*4,48-5*i),(x+q*(7+i)+e*3,43-5*i),3,1,'or',3.6) for i in range(5) for e in(-1,1)]
def o_raisin(s,x): s.meche((x,40),(x+1,34),(x+4,30),2.4,1.4,'brun',2.6);[disq(s,x+a,b,3.6,'violet',2.2) for a,b in((-7,44),(0,43),(7,44),(-4,50),(4,50),(-7,55),(0,56),(7,55),(-3,62),(4,62),(0,68))];s.forme([(x-2,42),(x-11,38),(x-8,32),(x-1,34),(x+5,30),(x+9,38)],'verre',4,amb=2.6)
def o_corne(s,x): s.meche((x-8,76),(x+16,66),(x+4,26),13,4,'lin',3,1,False);[pli(s,[(x-1+3*i,76-12*i),(x+9-1*i,70-12*i)],'lin',1.4,1.6) for i in range(4)];s.forme([(x-14,72),(x-4,68),(x-1,79),(x-11,84)],'or',3,amb=2.8)
def o_coupe(s,x): s.forme([(x-11,50),(x+11,50),(x+8,62),(x+2,67),(x-2,67),(x-8,62)],'or',7,amb=2.5);hampe(s,x,66,76,'or',1.8);s.forme([(x-7,76),(x+7,76),(x+8,79),(x-8,79)],'or',2,lisse=False);s.pose(((xx-x)/9)**2+((yy-50)/2.4)**2<1,'rouge',2.6,1)
def o_serpent(s,x): corps(s,[(x-2,96),(x+9,82),(x-7,68),(x+7,54),(x-3,42)],4.2,3.4,'verre','peste',1,n=90);tete(s,x-4,40,.78,-1,'verre',-.1,.4,None,'or','lin')
def o_baton(s,x): hampe(s,x,16,100,'brun',1.8);disq(s,x,14,3.6,'brun')
def o_caducee(s,x): hampe(s,x,12,100,'brun',1.8);corps(s,[(x-1,92),(x+9,80),(x-8,66),(x+8,52),(x-6,38),(x+3,28)],3.2,2.6,'mousse','peste',1,n=120);tete(s,x+5,26,.66,1,'mousse',-.1,.2,None,'or','lin')
def o_sceptre(s,x): hampe(s,x,20,100,'or',1.5);disq(s,x,15,5,'or');[s.meche((x+q*2,17),(x+q*8,13),(x+q*4,7),3,1,'or',3.4) for q in(-1,1)]
def o_balance(s,x): hampe(s,x,28,86,'or',1.2);s.forme([(x-13,29),(x+13,29),(x+13,31.4),(x-13,31.4)],'or',2,lisse=False,amb=2.8);[(s.ligne([(x+q*12,31),(x+q*12-5,48)],R['or'][4],1),s.ligne([(x+q*12,31),(x+q*12+5,48)],R['or'][4],1),s.forme([(x+q*12-6,48),(x+q*12+6,48),(x+q*12+3,53),(x+q*12-3,53)],'or',3,amb=2.5)) for q in(-1,1)]
def o_filet(s,x):
    m=s.masque([(x-12,30),(x+8,26),(x+14,60),(x+6,88),(x-12,84)]);u,v=(xx+yy)/5,(xx-yy)/5;s.pose(m&((np.abs(u-np.round(u))<.13)|(np.abs(v-np.round(v))<.13)),'lin',4.4-.02*(yy-30),1)
def o_rocher(s,x): from monstres_n import roc;roc(s,x+2,40,19,'pierre',.8,5);poing(s,x-6,64,.9,-1,_P[0])
def o_massue(s,x): s.forme([(x-2,92),(x+2,92),(x+7,40),(x+8,22),(x,14),(x-8,22),(x-7,40)],'brun',7,amb=2.2);[disq(s,x+a,b,1.8,'brun',1.4) for a,b in((-3,24),(4,30),(-2,38),(3,46))]
def o_toison(s,x): [s.meche((x-10+5*(i%5),34+5*(i//5)),(x-12+5.4*(i%5),40+5*(i//5)),(x-9+5*(i%5),46+5*(i//5)),6,2,'or',3) for i in range(40)];s.forme([(x-7,30),(x+7,30),(x+5,42),(x,47),(x-5,42)],'or',5,amb=2.6);[s.meche((x+q*6,31),(x+q*15,28),(x+q*12,40),4,1.4,'or',3.4) for q in(-1,1)]
def o_plume(s,x): s.meche((x-3,86),(x+6,56),(x-1,20),11,2,'plume',3);s.ligne([(x-3,88),(x+2,56),(x-1,24)],R['plume'][2])
def o_globe(s,x): m=disq(s,x-4,30,21,'bleu',2.2);[s.px([x-4+a],[30+b],R['or'][5]) for a,b in((-10,-6),(-4,-12),(4,-4),(9,6),(-6,8),(2,12),(12,-6))];s.ligne([(x-24,34),(x-4,40),(x+16,34)],R['or'][4]);poing(s,x-2,56,.9,-1,_P[0])
def o_corbeau(s,x):
    s.forme([(x-8,66),(x-6,50),(x+2,46),(x+9,56),(x+12,84),(x+3,78)],'noir',8,amb=2.6);[s.meche((x-4+3*i,56+2*i),(x-1+3*i,64+3*i),(x+5+2*i,78+3*i),6,1.6,'noir',3.2) for i in range(3)];s.forme([(x-9,50),(x-10,43),(x-4,38),(x+3,42),(x+2,50)],'noir',6,amb=2.8);s.meche((x-8,45),(x-14,45),(x-18,49),4.4,1,'fer',2.6);oeil(s,x-5,44,'or',.75)
def o_oiseau(s,x): s.forme([(x-7,56),(x-4,46),(x+3,46),(x+8,56),(x+3,68),(x-3,68)],'ecume',7,amb=2.6);s.forme([(x-5,46),(x-6,40),(x,36),(x+5,41),(x+3,48)],'ecume',5,amb=2.9);s.meche((x-5,42),(x-11,42),(x-15,45),3,1,'braise',2.6);oeil(s,x-2,41,'or',.6);s.forme([(x-4,55),(x+3,55),(x+2,66),(x-3,66)],'braise',4,cont=0,amb=2.4);s.meche((x+3,66),(x+6,74),(x+5,82),5,2,'bleu',3)
def o_gui(s,x): s.meche((x-2,88),(x+2,60),(x-1,34),2.4,1.4,'mousse',2.8);[s.meche((x,40+9*i),(x+q*7,36+9*i),(x+q*12,40+9*i),4.6,1.4,'mousse',3.4) for i in range(5) for q in(-1,1)];[disq(s,x+a,b,2.2,'lin',3) for a,b in((-2,42),(3,50),(-3,60),(2,68))]
def o_moignon(s,x): s.forme(capsule((x+2,96),(x-1,60),8,6),_P[0],7,amb=2.4);s.forme(capsule((x-1,64),(x-1,56),6.8,6.4),'lin',6,amb=2.5);[pli(s,[(x-7,57+3*i),(x-1,59+3*i),(x+6,56+3*i)],'lin',.6,1.4) for i in range(4)]
def o_chaine(s,x): [s.forme(arc(x+(i%2)*2-1,22+8*i,4,5,0,359,2.2),'fer',2,lisse=False,amb=2.6) for i in range(6)];s.forme(arc(x,74,7,6,0,359,3.4),'fer',3,lisse=False,amb=2.7);poing(s,x,84,.8,-1,_P[0])
def o_anneau(s,x): poing(s,x,78,.8,-1,_P[0]);s.forme(arc(x,60,9,9,0,359,3.4),'or',3,lisse=False,amb=2.8)
def o_fouet(s,x): o_baton(s,x)
O={k[2:]:v for k,v in globals().items() if k.startswith('o_')}
_P=['chair']
# ---- coiffes
def couronne(s,x,y,r='or',p=1): s.forme([(x-17,y-8),(x-18,y-20),(x-11,y-15),(x-7,y-25),(x-3,y-16),(x,y-28),(x+3,y-16),(x+7,y-25),(x+11,y-15),(x+18,y-20),(x+17,y-8),(x,y-12)],r,3,lisse=False,amb=2.5);[disq(s,x+a,y-12.6-.4*(a==0),1.7,'rouge' if a==0 else 'verre',3) for a in(-10,0,10)]
def feuilles(s,x,y,r): [s.meche((x+q*(1+4*i),y-19+2*i+.5*i*i*.5),(x+q*(4+4*i),y-25+2.4*i+.3*i*i),(x+q*(9+3.6*i),y-21+3.4*i+.3*i*i),4.4,1,r,3.2) for q in(-1,1) for i in range(4)]
def fleurs(s,x,y): feuilles(s,x,y,'verre');[(disq(s,x+a,y+b,2.7,r,2.8),disq(s,x+a,y+b,.9,'or',4,0)) for a,b,r in((-14,-13,'rouge'),(-8,-19,'lin'),(0,-21,'rouge'),(8,-19,'lin'),(14,-13,'rouge'))]
def diademe(s,x,y): s.forme([(x-15.6,y-9),(x-9,y-16),(x,y-21),(x+9,y-16),(x+15.6,y-9),(x+9,y-12.6),(x,y-15.6),(x-9,y-12.6)],'or',2.4,amb=2.7);disq(s,x,y-17,1.8,'glace',3.4)
def nasal(s,x,y): s.forme([(x-18,y-6),(x-16,y-18),(x-7,y-28),(x,y-33),(x+7,y-28),(x+16,y-18),(x+18,y-6),(x,y-11)],'fer',10,amb=2.4,force=4.6);s.forme([(x-18,y-9),(x,y-14),(x+18,y-9),(x+18,y-5),(x,y-10),(x-18,y-5)],'or',2,amb=2.5);s.forme([(x-2,y-12),(x+2,y-12),(x+1.6,y+4),(x-1.6,y+4)],'fer',2,lisse=False,amb=2.8);[s.px([x+a],[y+b],R['fer'][6]) for a,b in((-13,-14),(13,-14),(-6,-22),(6,-22))]
def capuche(s,x,y,r): 
    m=s.masque([(x-25,y+44),(x-24,y-4),(x-15,y-22),(x,y-31),(x+15,y-22),(x+24,y-4),(x+25,y+44)])&~(((xx-x)/15.6)**2+((yy-y+1)/22)**2<1)&~((np.abs(xx-x)<13)&(yy>y));s.pose(m,r,s.vol(m,8,amb=2.1,mat=r),1);[pli(s,[(x+q*17,y-12+4*i),(x+q*20,y+8+4*i),(x+q*18,y+34)],r,.7,1.2) for q in(-1,1) for i in range(2)]
def petase(s,x,y): s.forme([(x-14,y-13),(x-11,y-26),(x,y-30),(x+11,y-26),(x+14,y-13)],'cuir',8,amb=2.5);s.forme([(x-25,y-11),(x,y-18),(x+25,y-11),(x+14,y-8),(x,y-11),(x-14,y-8)],'cuir',4,amb=2.6);[s.meche((x+q*14,y-16),(x+q*(22+2*i),y-22+2*i),(x+q*(30-3*i),y-30+6*i),6,1.4,'lin',3.4) for q in(-1,1) for i in range(3)]
def bonnet(s,x,y,r,phry=0): s.forme([(x-17,y-8),(x-14,y-20),(x-4,y-32),(x+4,y-32),(x+14,y-20),(x+17,y-8),(x,y-13)],r,9,amb=2.4);pli(s,[(x-16,y-10),(x,y-15),(x+16,y-10)],r,.8,1.4);s.meche((x-2,y-28),(x+2,y-39),(x+12,y-30),11,6,r,2.8) if phry else None
def lionne(s,x,y):
    for i in range(18): u=math.radians(180+i*180/17);s.meche((x+15*math.cos(u),y-4+17*math.sin(u)),(x+23*math.cos(u),y-6+25*math.sin(u)),(x+27*math.cos(u-.2),y+30*math.sin(u-.2)),8,1.6,'terre',2.5)
    s.forme([(x-18,y-6),(x-16,y-20),(x-7,y-28),(x+7,y-28),(x+16,y-20),(x+18,y-6),(x,y-14)],'lionne',9,amb=2.5);[(s.forme([(x+q*9,y-24),(x+q*17,y-31),(x+q*19,y-21)],'lionne',3,amb=2.7),oeil(s,x+q*7,y-21,'or',.85)) for q in(-1,1)];s.forme([(x-4,y-19),(x+4,y-19),(x,y-15)],'suie',2,amb=1.8);[s.meche((x+q*a,y-13+abs(q*a)*.15),(x+q*a,y-10),(x+q*a,y-6.6+abs(a)*.1),2.4,.6,'lin',4.6) for q in(-1,1) for a in(3,8,13)]
    [s.meche((x+q*17,y+2),(x+q*22,y+22),(x+q*12,y+40),9,5,'lionne',2.6) for q in(-1,1)]
def boucles(s,x,y,r,bas=0):
    for j in range(4):
        for i in range(10+j): u=(i/(9+j)*2-1);disq(s,x+u*(15.5+1.4*j)*(1 if j else .8),y-22+j*3.4+9.*u*u,3.5,r,2.3+.12*j)
    for q in(-1,1): [disq(s,x+q*(15.8-.3*j),y-8+4*j,3.,r,2.3) for j in range(2+bas)]
def tresses(s,x,y,r): [[s.forme([(x+q*17-4,y+8+7*i),(x+q*17,y+5+7*i),(x+q*17+4,y+8+7*i),(x+q*17,y+14+7*i)],r,4,amb=2.7) for i in range(6)] for q in(-1,1)]
def barbe(s,x,y,r,st,q,masc=1):
    """q : reperes rendus par minois ; st : style"""
    by=y+q['by'];bas=y+q['bas'];d=bas-by
    def mous(l=9.4,h=4.6): [s.meche((x+e*.6,by-3.2),(x+e*l*.55,by-3.4),(x+e*l,by+h-2),3.4,1.1,r,3.2) for e in(-1,1)]
    def levre(): s.forme([(x-4,by+.4),(x+4,by+.4),(x+2,by+2.4),(x-2,by+2.4)],'terre',2,cont=0,amb=2.4)
    if st=='naissante': m=(((xx-x)/13.5)**2+((yy-by-2)/(d+3))**2<1)&(yy>by-4.4)&(np.hypot((xx-x)/1.7,yy-by-.6)>2.4);t=s.c.astype(int);m&=(t[...,0]>t[...,2]+30)&(yy<bas+.5);s.c[m]=(s.c[m]*.76+np.array(R[r][2])*.24).astype(np.uint8);return
    if st=='moustache': [s.meche((x+e*.4,by-3),(x+e*7,by-3.6),(x+e*11,by+8),4.6,1.2,r,3) for e in(-1,1)];return
    if st=='bouc': meches(s,x,by+2.4,5,5.4,d+9,r,5,4,.2,1);mous(6.6,2);return
    if st=='boucle':
        for j in range(4):
            for i in range(9-j): u=(i/(8-j))*2-1;disq(s,x+u*(13-2.2*j),by-3.4*abs(u)**2+3.4+j*(d*.45+.6),3.5,r,2.1+.2*j)
        mous(8.6,4);levre();return
    if st=='courte': meches(s,x,by-.6,9,12.4,d+6,r,7,4.4,.1,1);module(s,np.hypot((xx-x)/1.7,yy-by-.8)<2.1,r,-3);levre();mous();return
    if st=='large': meches(s,x,by-1,11,16,d+15,r,9,5.4,.1,2.6)
    elif st=='fourche': [meches(s,x+e*4.4,by-.4,6,7.4,d+17,r,4+e,4.6,.1,1.4) for e in(-1,1)]
    elif st=='tressee':
        meches(s,x,by-.6,9,12.6,d+6,r,6,4.4,0,1);[s.forme([(x+e*4.6-3.2,bas+3+5.4*i),(x+e*4.6,bas+.6+5.4*i),(x+e*4.6+3.2,bas+3+5.4*i),(x+e*4.6,bas+8+5.4*i)],r,3,amb=2.9) for e in(-1,1) for i in range(4)];[s.forme([(x+e*4.6-2.4,bas+22),(x+e*4.6+2.4,bas+22),(x+e*4.6+2.4,bas+25),(x+e*4.6-2.4,bas+25)],'or',2,lisse=False,amb=2.8) for e in(-1,1)]
    else: meches(s,x,by-.6,9,12.4,d+27,r,6,4.8,.1,2.6)
    module(s,np.hypot((xx-x)/1.7,yy-by-.8)<2.1,r,-3);levre();mous(10.4,5.6)
def longs(s,x,y,r,l,f=0):
    """cheveux de derriere : tombent droit le long du visage"""
    g=rr(int(l*7+x))
    for q in(-1,1):
        for i in range(6): e=12+i*1.7;s.meche((x+q*(6+1.8*i),y-19+1.6*i),(x+q*(e+5.4),y-2+3*i),(x+q*(e+1.4+g.normal(0,.8)),y-8+l*(.82+.05*i)+g.normal(0,1.6)),7,2.2,r,(2.7 if q<0 else 2.15)-.08*i)
def coiffe(s,x,y,r,st,f):
    """cheveux de devant"""
    if st=='degarni': [s.meche((x+q*13,y-15),(x+q*19,y-8),(x+q*18,y+9+3*i),6,1.6,r,2.8-.3*i) for i in(1,0) for q in(-1,1)];return
    if st=='raiecote': [s.meche((x-6+q*.5,y-22),(x+(-13 if q<0 else 10),y-24),(x+q*16.4,y+(0 if q<0 else 3)+4*i),7.4,1.8,r,3-.3*i) for i in(1,0) for q in(-1,1)];s.meche((x-5,y-22),(x+7,y-19),(x+15.6,y-8),6,1.6,r,3.2);return
    if st=='herisse': g=rr(int(x+y));[s.meche((x+u*13,y-17+5*u*u),(x+u*17,y-24+6*u*u),(x+u*24+g.normal(0,1.5),y-31+13*u*u+g.normal(0,2)),7,1,r,2.8-.3*u) for u in np.linspace(-1,1,11)];[s.meche((x+u*8,y-21),(x+u*13,y-18),(x+u*14.4,y-10+3*abs(u)),5,1.2,r,3.1) for u in np.linspace(-1,1,6)];return
    if st=='court': [s.meche((x+u*7-3,y-23+3*u*u),(x+u*15,y-22+5*u*u),(x+u*15.6+2,y-10+4*abs(u)),6.6,1.6,r,3-.3*u) for u in np.linspace(-1,1,8)];return
    if st in('chignon','queuehaute'): 
        for i in range(9): u=i/4-1;s.meche((x+u*14.6,y-7-9*(1-u*u)),(x+u*13,y-17-3*(1-u*u)),(x+u*3,y-25),6.4,3.4,r,3-.35*u)
        [s.meche((x+q*14.4,y-8),(x+q*17,y-2),(x+q*15.4,y+6),3,1,r,3) for q in(-1,1)];return
    if st=='tressehaute' or st=='couronne':
        [s.meche((x+q*.5,y-21),(x+q*11,y-21),(x+q*15.8,y-4),7,2,r,3) for q in(-1,1)];L=[(x+17.4*math.cos(a),y-6-19*math.sin(a)) for a in np.linspace(.1,math.pi-.1,12)];[s.forme([(a-3.6,b+1.4),(a-1,b-3.4),(a+3.6,b-1.4),(a+1,b+3.4)],r,3.4,amb=2.9) for a,b in L]
        if st=='tressehaute': [s.meche((x+q*15,y),(x+q*19,y+14),(x+q*15,y+30),5,2,r,2.8) for q in(-1,1)]
        return
    if st=='ondule':
        [s.meche((x+q*.5,y-22.6),(x+q*13,y-24),(x+q*17,y-6),8,4,r,3) for q in(-1,1)]
        for q in(-1,1):
            for j in range(5 if f else 3): s.meche((x+q*(16+j*.6),y-8+9*j),(x+q*(23+j*.6),y-3+9*j),(x+q*(17+j*.6),y+4+9*j),7,4.4,r,2.7+.3*(j%2))
        return
    if f: [s.meche((x+q*.5,y-22.6),(x+q*12,y-23),(x+q*(16.6-.6*i),y-1+5*i),8-1.4*i,2,r,3-.3*i) for i in(2,1,0) for q in(-1,1)]
    else: [s.meche((x+q*1,y-22),(x+q*13,y-23),(x+q*17,y-3+3*i),7,1.6,r,2.9-.3*i) for i in(1,0) for q in(-1,1)]
def personne(s,x,y,sp,obj=1,cle=''):
    t=sp.split();sx,ch,bn,po,ir,ha=t[:6];X=set(t[6:]);bn=int(bn);f=sx=='f';w=VIS.get(cle,[]);so_=None;co='';st={1:'courte',2:'courte',3:'longue'}.get(bn,'')
    for q in w:
        if q[:2]=='p=': po=q[2:]
        elif q[:3]=='ch=': ch=q[3:]
        elif q[:3]=='so=': so_=q[3:]
        elif q[:2]=='c_': co=q[2:]
        elif q[:2]=='b_': st=q[2:]
        elif q[0]=='+': X.add(q[1:])
        elif q[0]=='-': X.discard(q[1:])
    if co=='boucles': X.add('boucles')
    v=fiche(cle);v['dents']='dents' in w;y+=(v['fo_'][4]<1)*1.;bn=0 if not st else bn;
    _P[0]=po;age='age' in X
    if 'ailes' in X: ailes(s,x,y+22,('lin','plume','lin'),46,0,-66,15,n=7)
    if 'papillon' in X: [(s.forme([(x+q*14,y+24),(x+q*36,y-8),(x+q*44,y+8),(x+q*34,y+28)],'violet',9,amb=2.6),s.forme([(x+q*14,y+28),(x+q*36,y+32),(x+q*30,y+48)],'glace',7,amb=2.4),disq(s,x+q*35,y+6,4,'or')) for q in(-1,1)]
    if 'rayons' in X: rayons(s,x,y-6,25,33,20);halo(s,x,y-6,46,46,(255,210,110),.6)
    if 'halo' in X: halo(s,x,y-4,44,44,(255,240,190),.7)
    if 'lune' in X: m=(np.hypot(xx-x,yy-y+22)<15)&(np.hypot(xx-x,yy-y+30)>14);s.pose(m,'lin',s.vol(m,4,amb=3),1)
    if 'capuche' in X or 'voile' in X: s.forme([(x-25,y+44),(x-24,y-4),(x-15,y-22),(x,y-31),(x+15,y-22),(x+24,y-4),(x+25,y+44)],'noir' if 'capuche' in X else ha,9,amb=1)
    court='chauve' in X or 'boucles' in X
    if co in('degarni','court','herisse') or 'court' in X: [s.meche((x+q*11,y-14),(x+q*(17-i),y-6+3*i),(x+q*(15-i),y+(9 if co!='degarni' else 18)+2*i),6,1.8,ch,2.5) for q in(-1,1) for i in range(3)]
    elif co=='chignon': disq(s,x,y-28,8.6,ch,2.3);[pli(s,[(x-7,y-30+4*i),(x,y-33+4*i),(x+7,y-30+4*i)],ch,.6,1.2) for i in range(3)]
    elif co=='queuehaute': [s.meche((x,y-24),(x+20,y-34),(x+(26-3*i),y+4+6*i),9,2,ch,2.6-.1*i) for i in range(4)]
    elif co=='couronne': longs(s,x,y,ch,26)
    elif co=='queue': longs(s,x,y,ch,20);s.meche((x+12,y),(x+22,y+16),(x+18,y+38),8,2,ch,2.5)
    elif not court: longs(s,x,y,ch,(60 if 'long' in X else 50) if f else 34)
    buste(s,x,y,ha,30 if f else 35+3*('masc' in X))
    if 'fourrure' in X: [s.meche((x-28+5.2*i,y+27+abs(i-5.4)*1.2),(x-29+5.4*i,y+34),(x-27+5.2*i,y+43+2*(i%2)),8,2,'fourrure',2.8) for i in range(12)]
    if 'cape' in X or not f: disq(s,x-19,y+30,4,'or');disq(s,x-19,y+30,1.6,'rouge',3,0)
    if f: s.forme([(x-14,y+25),(x-8,y+23),(x,y+31),(x+8,y+23),(x+14,y+25),(x,y+36)],'or',2.4,amb=2.4)
    q=minois(s,x,y,1,po,ir,lev='rouge' if f else 'terre' if po!='mort' else 'aile',so=so_ or('argent' if age or ch=='argent' else 'brun' if ch in('or','roux','lin') else ch if ch in('noir','brun') else 'noir'),ferme='aveugle' in X,dur=1.9*('dur' in X)+.4*(not f),age=age or 'pattes' in w,masc=0 if f else .45 if 'jeune' in w else 1,bouche=1,v=v)
    if st: barbe(s,x,y,ch,st,q)
    if 'boucles' in X: boucles(s,x,y,ch,1)
    elif 'chauve' not in X: frange(s,x,y-1.6,ch,0,7) if 'frange' in X else coiffe(s,x,y,ch,co,f)
    if 'tresses' in X: tresses(s,x,y,ch)
    if 'mimort' in X:
        q=(xx>x+.6)&(np.abs(xx-x)<20)&(np.abs(yy-y)<34)
        tt=s.c.astype(int);v=q&(tt[...,0]>tt[...,2]+14);l=tt@np.array([.3,.59,.11]);M_=R['mort'];g=np.clip(np.digitize(l,(62,95,125,160,205))+1,1,5);s.c[v]=np.array(M_,np.uint8)[g[v]]
    for c in('voile','capuche'):
        if c in X: capuche(s,x,y,ha)
    if 'cicatrice' in X: s.ligne([(x-11,y-8),(x-7,y+1),(x-8,y+8)],R['rouge'][3]);s.ligne([(x-10,y-8),(x-6,y+1),(x-7,y+8)],R[po][6],1)
    if 'cousu' in X: [s.ligne([(x+a,y+10.6),(x+a+.6,y+15.4)],R['noir'][1],1) for a in(-4,-2,0,2,4)]
    if 'larmes' in X: [s.ligne([(x+q*7,y+1),(x+q*7.6,y+7),(x+q*7,y+13)],R['rouge'][3]) for q in(-1,1)]
    if 'rousseur' in X: [s.px([x+q*a],[y+b],R[po][3],1) for q in(-1,1) for a,b in((6,5),(8,6.6),(10,5),(8.6,4),(5,7))]
    if 'bijou' in X: [disq(s,x+u*13,y+30-7*u*u+1,2.5,('or','rouge')[i%2],2.8) for i,u in enumerate(np.linspace(-1,1,9))]
    if 'bandeau' in X: s.pose(((xx-x-7)/5)**2+((yy-y+1)/3.8)**2<1,'noir',1.8,1);s.ligne([(x-14,y-13),(x+4,y-4)],R['cuir'][2]);s.ligne([(x+11,y-3),(x+15,y-1)],R['cuir'][2])
    if 'chapeau' in X: s.forme([(x-12,y-14),(x-10,y-32),(x+4,y-36),(x+12,y-28),(x+13,y-14)],'bleu',9,amb=2.2);s.forme([(x-31,y-8),(x-16,y-15),(x,y-17),(x+16,y-15),(x+31,y-9),(x+16,y-8),(x,y-10.6),(x-16,y-8)],'bleu',4,amb=2.3);s.forme([(x-12,y-18),(x,y-20),(x+13,y-18),(x+13,y-15),(x,y-17),(x-12,y-15)],'cuir',2,amb=2.7)
    for k,g in dict(couronne=couronne,diademe=diademe,nasal=nasal,petase=petase,fleurs=fleurs,lionne=lionne).items():
        if k in X: g(s,x,y)
    if 'laurier' in X: feuilles(s,x,y,'mousse')
    if 'laurieror' in X: feuilles(s,x,y,'or')
    if 'bonnet' in X: bonnet(s,x,y,'brun')
    if 'phrygien' in X: bonnet(s,x,y,'rouge',1)
    if 'casque' in X: casque(s,x,y-3,1.06,'bronze',ha if ha in('rouge','bleu','violet','noir') else 'rouge')
    if 'cornes' in X: [s.meche((x+q*8,y-18),(x+q*20,y-22),(x+q*18,y-36),6,1.4,'lin',3) for q in(-1,1)]
    if obj:
        for k in t[6:]:
            if k in O: O[k](s,x+(30 if x>=C else -30))
F={'Aesir':'bleu','Vanir':'verre','Giant':'nuit','Norn':'violet','Dwarf':'suie','Human':'cuir','Other':'violet','Creature':'nuit','Olympian':'bleu','Titan':'violet','Primordial':'nuit','God':'verre','Hero':'terre','Mortal':'cuir','Monster':'suie'}
SP={'nordique':'''odin m argent 3 chair glace bleu age bandeau chapeau lance
frigg f or 0 chair bleu lin voile diademe fil
thor m roux 3 chair glace rouge dur marteau
sif f or 0 chair verre verre tresses diademe
loki m roux 0 chair verre mousse cousu dur filet
sigyn f brun 0 chair ecume violet coupe
baldr m or 1 chair bleu lin halo
nanna f or 0 chair verre rouge fleurs
hod m brun 1 chair lin nuit aveugle gui
tyr m brun 2 chair bleu cuir dur moignon
heimdall m or 1 chair or lin halo corne
bragi m argent 3 chair bleu violet age lyre
idunn f or 0 chair verre rouge tresses pomme
vidar m brun 2 chair verre suie dur epee
vali m noir 0 chair glace rouge dur arc
forseti m or 2 chair bleu violet diademe sceptre
ull m or 2 chair glace bleu fourrure arc
hermod m brun 1 chair bleu rouge nasal
freyr m or 2 chair verre verre halo ble
freyja f or 0 chair ecume rouge long bijou plume
skadi f noir 0 chair glace bleu fourrure arc
gerd f brun 0 chair glace lin halo diademe
hel f noir 0 chair verre noir mimort long
buri m argent 3 chair glace givre
borr m brun 2 chair bleu bleu
bestla f argent 0 chair glace givre diademe
mimir m argent 3 mort glace ecume age corne
aegir m ecume 3 hale ecume mer couronne coupe
ran f ecume 0 chair ecume mer long filet
kvasir m brun 2 chair or violet coupe
angrboda f noir 0 hale braise suie dur fourrure long
farbauti m noir 2 hale braise suie dur
laufey f brun 0 chair verre mousse laurier
magni m roux 0 chair glace rouge marteau
modi m roux 1 chair bleu cuir dur forge
sigmund m brun 2 chair bleu bleu epee
signy f brun 0 chair bleu rouge diademe feu
sigurd m brun 1 chair glace rouge dur epee
regin m noir 3 hale or cuir dur age forge
brynhild f or 0 chair glace fer nasal lance
gudrun f brun 0 chair verre violet diademe coupe
gunnar m noir 1 chair bleu violet couronne lyre
atli m noir 2 hale or rouge dur couronne
volund m brun 2 chair verre cuir plume
hervor f brun 0 chair bleu cuir nasal epee
angantyr m argent 2 mort glace noir dur epee
frodi m or 2 chair bleu violet couronne anneau
gefjon f or 0 chair verre terre tresses ble
helgi m or 1 chair bleu rouge nasal lance
sigrun f noir 0 chair glace violet nasal lance
starkad m argent 2 chair glace suie dur age cicatrice epee
hrolf-kraki m brun 2 chair bleu rouge couronne anneau
bodvar-bjarki m brun 3 chair or brun fourrure dur
hjalti m or 0 chair verre cuir court frange epee
skuld-of-lejre f noir 0 chair violet violet couronne long baton
ragnar m brun 2 chair glace fourrure fourrure serpent
thora f or 0 chair verre verre diademe serpent
aslaug f or 0 chair glace terre long tresses
grettir m roux 1 chair bleu cuir rousseur dur epee''',
'grecque':'''gaia f brun 0 hale verre mousse long fleurs ble
uranus m bleu 3 hale or nuit halo globe
rhea f brun 0 chair or violet voile couronne
oceanus m ecume 3 hale ecume mer cornes
themis f brun 0 chair or lin diademe balance
mnemosyne f noir 0 chair violet violet voile
atlas m brun 2 hale or cuir dur boucles globe
prometheus m brun 2 hale braise terre boucles torche
epimetheus m brun 2 hale verre lin boucles jarre
metis f noir 0 chair ecume ecume diademe
leto f or 0 chair bleu bleu voile
helios m or 0 hale braise or boucles rayons
zeus m argent 3 hale or lin laurieror dur foudre
hera f brun 0 chair or violet couronne sceptre
poseidon m noir 3 hale ecume mer diademe trident
demeter f or 0 chair verre mousse laurieror ble
athena f brun 0 chair glace or casque lance
apollo m or 0 hale or lin boucles laurier lyre
artemis f brun 0 chair verre lin lune diademe arc
ares m noir 1 hale braise rouge casque dur lance
aphrodite f or 0 chair ecume rouge long fleurs pomme
hephaestus m brun 2 hale braise suie bonnet forge
dionysus m noir 0 hale violet violet laurier raisin
hades m noir 3 chair violet noir couronne dur sceptre
hestia f brun 0 chair braise rouge voile feu
persephone f roux 0 chair verre noir fleurs grenade
eros m or 0 chair bleu lin boucles ailes arc
hecate f noir 0 chair violet violet lune long torche
perseus m brun 0 hale ecume lin boucles petase epee
heracles m brun 2 hale verre lionne dur lionne massue
theseus m or 0 hale bleu bleu boucles epee
jason m or 0 hale verre rouge court toison
bellerophon m brun 0 hale bleu ecume boucles diademe lance
achilles m or 0 hale verre rouge casque lance
hector m noir 2 hale or bleu casque lance
odysseus m brun 2 hale ecume cuir bonnet arc
orpheus m brun 0 chair violet violet boucles laurier lyre
pandora f roux 0 chair verre lin fleurs jarre
semele f noir 0 chair violet rouge diademe foudre
andromeda f noir 0 hale ecume lin diademe chaine
ariadne f noir 0 hale verre rouge tresses diademe fil
daedalus m argent 2 hale or cuir boucles age plume
icarus m brun 0 hale bleu lin boucles ailes
medea f noir 0 hale or verre long diademe serpent
eurydice f or 0 chair glace lin fleurs serpent
oedipus m brun 2 hale lin violet boucles aveugle larmes baton
paris m brun 0 hale verre bleu phrygien pomme
helen f or 0 chair glace violet long diademe bijou
agamemnon m noir 2 hale or violet couronne dur sceptre
penelope f brun 0 chair verre bleu voile fil
sisyphus m brun 2 hale or suie boucles dur rocher
circe f or 0 chair or violet long diademe coupe
cadmus m noir 2 hale bleu rouge boucles diademe lance
harmonia f roux 0 chair ecume lin diademe bijou
jocasta f noir 0 chair violet rouge couronne age
antigone f noir 0 chair bleu noir jarre
tiresias m argent 3 hale lin violet age aveugle baton
polynices m noir 1 hale braise violet casque lance
eteocles m brun 1 hale bleu bleu casque lance
creon m argent 2 hale or rouge age dur couronne
pelops m brun 0 hale verre or boucles diademe
atreus m noir 2 hale braise suie couronne dur
clytemnestra f roux 0 chair verre rouge couronne dur hache
orestes m brun 0 hale glace noir boucles dur epee
electra f noir 0 chair glace noir voile jarre
enceladus m noir 2 terre braise suie dur rocher
alcyoneus m roux 3 terre or suie dur
porphyrion m noir 3 cuir braise rouge dur massue
atalanta f or 0 hale verre mousse tresses arc
meleager m or 0 hale bleu rouge boucles lance
althaea f brun 0 chair or violet diademe dur feu
iobates m argent 2 hale verre verre boucles age couronne
asclepius m brun 3 hale verre lin boucles caducee
coronis f noir 0 chair bleu rouge corbeau
chiron m brun 3 hale or fourrure laurier arc
hygieia f brun 0 chair verre lin serpent
psyche f or 0 chair violet lin papillon diademe
daphne f brun 0 chair verre mousse long laurier
pygmalion m brun 2 hale bleu lin boucles forge
alcestis f brun 0 chair bleu lin voile diademe
admetus m or 1 hale bleu bleu boucles couronne
hippomenes m brun 0 hale verre ecume boucles pomme
melampus m noir 2 hale or mousse boucles serpent
ceyx m or 2 hale ecume mer boucles couronne
alcyone f noir 0 chair ecume ecume long oiseau
aristaeus m or 0 hale or peste boucles laurier jarre'''}
DU={'nornes':('f argent 0 chair glace noir age capuche','f brun 0 chair verre verre capuche','f or 0 chair ecume violet capuche fil'),'valkyries':('f noir 0 chair glace rouge nasal','f or 0 chair bleu fer nasal lance'),'brokk-eitri':('m noir 3 hale or cuir dur','m roux 3 hale verre brun forge'),'ask-embla':('m brun 0 chair verre lin','f or 0 chair bleu lin laurier'),'fenja-menja':('f noir 0 chair glace cuir tresses dur','f roux 0 chair verre brun tresses dur'),
'muses':('f brun 0 chair violet lin laurier','f noir 0 chair verre rouge laurier','f or 0 chair bleu bleu laurier lyre'),'moirai':('f brun 0 chair verre lin voile','f noir 0 chair violet violet voile age','f argent 0 chair glace noir voile age fil'),'baucis-philemon':('m argent 2 hale bleu brun age','f argent 0 chair verre lin age voile')}
SC={'fenrir':(88,44,92),'jormungand':(70,36,78),'ymir':(96,42,84),'surt':(96,46,84),'thjazi':(104,36,80),'thrym':(88,42,86),'utgarda-loki':(96,38,80),'nidhogg':(74,38,78),'garm':(116,50,84),'skoll-hati':(50,46,72),'fafnir':(66,38,76),'glam':(94,44,84),'kronos':(80,42,84),'erinyes':(96,42,80),'typhon':(96,42,84),'python':(78,36,76),'cerberus':(96,46,90),'medusa':(96,42,84),'minotaur':(96,42,84),'hydra':(88,42,76),'scylla-charybdis':(50,46,84),'polyphemus':(88,42,84),'sphinx':(82,36,74),'calydonian-boar':(96,50,92),'chimera':(54,44,80)}
def fond(m,g): 
    s=ciel(F.get(g,'nuit'),2.4,1.3,110,(C,40),66,2.4);return s
def cheval(s,r,cr,ail=0):
    if ail: ailes(s,C+14,58,('lin','plume','lin'),52,0,-70,15,(1,),7)
    s.forme([(70,121),(76,74),(92,44),(112,40),(128,62),(134,121)],r,16,amb=2.2);s.forme([(98,24),(110,30),(112,44),(98,58),(80,70),(68,78),(60,76),(57,68),(62,60),(78,44),(86,30)],r,12,amb=2.5,force=4.4)
    [s.forme([(x,28),(x+3,12),(x+9,26)],r,4,lisse=False,amb=2.6) for x in(94,102)];[s.meche((104+1.6*i,26+7*i),(120+i,34+7*i),(118+2*i,54+7*i),9,1.6,cr,2.7) for i in range(9)];[s.meche((98-2*i,24),(92-2*i,32),(90-2.4*i,42),6,1.4,cr,3) for i in range(3)];oeil(s,86,42,'or',1.5);s.pose(((xx-62)/2.2)**2+((yy-69)/1.6)**2<1,'noir',1.,0);pli(s,[(59,75),(66,74),(72,71)],r,.7,1.6);pli(s,[(82,60),(90,54),(94,44)],r,.6,1)
def special(i):
    s=ciel('nuit',2.4,1.2,110,(C,42),66,2.4)
    if i=='sleipnir': s=ciel('bleu',4,1.4,100);cheval(s,'argent','loup')
    elif i=='pegasus': s=ciel('bleu',5,2,100);cheval(s,'plume','lin',1)
    elif i=='audhumla': s=ciel('givre',4.6,1.6,100);taureau(s,C,46,1.5,'plume','or',.2)
    elif i=='huginn-muninn':
        from monstres_n import aigle
        s=ciel('bleu',4,1.2,100);aigle(s,C-20,38,1.3,-1,'noir','fer',0,.2,'or',ton=.9);aigle(s,C+18,48,1.4,1,'noir','fer',0,.5,'or',ton=.7)
    elif i=='ratatosk':
        s=ciel('mousse',3,1.2,100);s.forme([(50,96),(80,88),(140,92),(150,102),(50,108)],'bois',7,amb=2.6);[s.meche((112,84-2*i),(142+3*math.sin(i),66-5*i),(118-3*i,18+5*i),15,3,'roux',2.6+.1*(i%3)) for i in range(8)]
        s.forme([(78,92),(80,66),(94,56),(110,66),(114,92)],'roux',12,amb=2.4);s.forme([(88,92),(88,72),(98,66),(104,78),(102,92)],'lin',8,cont=0,amb=2.4);s.forme([(74,46),(80,34),(94,30),(106,38),(107,52),(97,62),(84,60),(76,54)],'roux',10,amb=2.6);[s.forme([(x,34),(x+q,16),(x+8,32)],'roux',3,amb=2.5) for x,q in((86,0),(97,7))];oeil(s,88,44,'or',1.6);s.pose(np.hypot(xx-75,yy-49)<2,'noir',2,1);[s.meche((79+2*i,55),(79+2*i,57),(79+2*i,60),2,1.4,'lin',5) for i in(0,1)];s.forme(capsule((84,72),(76,70),4,3),'roux',4,amb=2.7);disq(s,73,71,5,'cuir')
    elif i=='chaos':
        a=np.arctan2(yy-44,xx-C);d=np.hypot(xx-C,yy-44);s.pose(yy>0,'violet',np.clip(1+.055*d+1.4*np.sin(a*3+d*.16)+BB*1.2,1,5),0);s.pose(d<13+2*np.sin(a*5),'noir',1.,1);etoiles(s,70,100)
    return s
def dessine(m,i,g):
    if i in SC:
        from betes import compose
        return ('sc',i)
    if i in('sleipnir','pegasus','audhumla','huginn-muninn','ratatosk','chaos'): return special(i)
    s=fond(m,g)
    if i in DU:
        L=DU[i];n=len(L)
        for e,(x,sp) in enumerate(zip(((-19,19) if n==2 else (-26,26,0)),L)): personne(s,C+x,44 if n==2 else (38 if x else 50),sp,x>=0 and n==2 or x==0,cle=i+str(e))
        return s
    for l in SP[m].split('\n'):
        if l.split()[0]==i: personne(s,C-6 if any(k in O for k in l.split()[7:]) else C,44,l.split(' ',1)[1],cle=i);return s
def un(a):
    m,i,g=a
    if i in SC: return i,None
    s=dessine(m,i,g)
    return (i,None if s is None else s.c[int(2*Z):int(86*Z),int(54*Z):int(138*Z)])
if __name__=='__main__':
    import json
    from concurrent.futures import ProcessPoolExecutor
    D=sys.argv[1];ch=sys.argv[2:];T=[(m,p['id'],p['groupe']) for m in('nordique','grecque') for p in json.load(open(f'data/{m}/personnages.json')) if not ch or p['id'] in ch or m in ch]
    with ProcessPoolExecutor(4) as E: L=list(E.map(un,T,chunksize=4))
    print('manquants:',[i for i,c in L if c is None and i not in SC]);L=[(i,Image.fromarray(c)) for i,c in L if c is not None]
    for i,im in L: im.save(f'{D}/{i}.png')
    n=11 if len(L)>30 else 6;q=168 if n==6 else 142;o=Image.new('RGB',(n*q,-(-len(L)//n)*q));[o.paste(im.resize((q-2,q-2),0),(k%n*q,k//n*q)) for k,(i,im) in enumerate(L)];o.save('av.png')
