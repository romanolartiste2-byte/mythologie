"""Toutou, Medjed, Nehebkaou, le serpent aux nombreux visages"""
from chasse_base import *
from chasse_b import tete_faucon
# ---- TOUTOU : le sphinx maitre des demons, oasis de Dakhla
def tut_f(f):
    s=ciel('lapis',4.6,1.,74);etoiles(s,70,60,'lin',21);[etoile5(s,x,y,2.6,'or',5) for x,y in((120,10),(150,22),(178,9),(8,30),(104,24))]
    halo(s,150,74,70,30,(255,150,70),.6);crete(s,70,12,'carn',2.2,31,6,1);crete(s,79,8,'carn',3,33,6,1)
    # le temple, porte et pylone
    for q in(-1,1): s.forme([(158+q*4,80),(158+q*5,44),(158+q*21,44),(158+q*25,80)],'stuc',9,lisse=False,amb=1.7+(q<0)*.5);s.forme([(158+q*4,41),(158+q*23,41),(158+q*21.6,45),(158+q*4.6,45)],'stuc',2,lisse=False,amb=2.4);signes(s,158+q*13,49,74,('ra','oeil','djed') if q<0 else ('ankh','plume','vip'),R['minium'][3])
    s.forme([(153,54),(163,54),(163,80),(153,80)],'noir',3,lisse=False,amb=1,force=1);soleil(s,158,49,2.8);halo(s,158,70,14,18,(255,170,70),.8)
    sol(s,84,'carn',2.8)
    # sa troupe : demons a couteau, en file
    for i,x in enumerate((136,150,164,178)):
        r='duat';y=95-1.*(i%2);s.forme([(x-4,y+4),(x-4.6,y-6),(x-3,y-13),(x+3,y-13),(x+4.6,y-6),(x+4,y+4)],r,4,amb=2.6)
        if i%2: s.forme([(x-3,y-13),(x-4,y-18),(x+1,y-20),(x+4,y-17),(x+3,y-13)],r,3,amb=2.8);[s.meche((x+a,y-19),(x+a+1,y-23),(x+a+2,y-26),2.2,1,r,3) for a in(-1.4,1)]
        else: s.forme([(x-8,y-16),(x-3,y-19),(x+3,y-19),(x+4,y-14),(x-2,y-13),(x-8,y-14)],r,3,amb=2.8)
        s.px([x-1.6],[y-16.6],R['braise'][5]);s.ligne([(x-4,y-8),(x-8,y-6)],R[r][4]);s.forme([(x-9,y-5),(x-10.6,y-12),(x-8,y-15),(x-7,y-6)],'silex',2,amb=3.6)
    return s
def tut(f,h=0):
    s=Toile(W,H);b=1.*S(f);r='fauve'
    # queue : un cobra dresse
    corps(s,[(118,62+b),(134,58+b),(141,44+b),(130,34+b),(124,24+b),(127,14+b)],5.4,4.6,'vert','pap',1,n=150)
    X,Y=126,15+b;s.forme([(X-3,Y+18),(X-10,Y+10),(X-9,Y+1),(X-3,Y-5),(X+4,Y-5),(X+9,Y+1),(X+10,Y+10),(X+4,Y+18)],'vert',6,amb=2.4,force=4.4);s.forme([(X-3,Y+17),(X-4,Y+4),(X+4,Y+4),(X+4,Y+17)],'pap',4,cont=0,amb=2.8);[s.ligne([(X-3.4,Y+5+3*i),(X+3.4,Y+5+3*i)],R['pap'][2]) for i in range(4)]
    s.forme([(X-6,Y-2),(X-5,Y-9),(X,Y-12),(X+5,Y-9),(X+6,Y-2),(X,Y+3)],'vert',5,amb=2.8);[s.px([X+q*3.2,X+q*3.2+.5],[Y-5]*2,R['braise'][5 if not h else 1]) for q in(-1,1)];w=1.5*S(f,1);s.ligne([(X,Y+2),(X+w,Y+6)],R['carn'][4])
    # pattes du fond
    for P in([(108,66+b),(118,80),(108,94)],[(74,70+b),(84,82),(76,94)]): s.meche(*P,12,7,r,1.5,1,False);s.forme(capsule((P[2][0],95),(P[2][0]-8,96),4,3.4),r,4,amb=1.8)
    s.forme([(60,56+b),(80,50+b),(104,54+b),(122,54+b),(130,64+b),(126,78+b),(108,80+b),(86,78+b),(64,84+b)],r,17,amb=2.3,force=4.4)
    # aile repliee sur le flanc
    for j,c in enumerate(('lapis','carn','turq')): [s.meche((78+4*i,56+3*j+b),(90+5*i-2*j,58+5*j+b),(98+5.4*i-3*j,64+6*j-2*i+b),5.4,1.6,c,3-.1*i) for i in range(6-j)]
    s.meche((118,62+b),(130,78),(120,93),15,7,r,2.7,1,False);s.forme(capsule((119,94.6),(109,96),4.6,3.8),r,4,amb=2.9);[s.ligne([(106+3*i,93),(105+3*i,98)],R[r][1]) for i in range(3)]
    s.meche((60,66+b),(56,80),(47,92),16,9,r,2.8,1,False);s.forme(capsule((46,94),(35,96),5.2,4.2),r,4,amb=3);[s.ligne([(32+3.4*i,93),(31+3.4*i,98.6)],R[r][1]) for i in range(3)]
    couteau(s,31,95,28,-152);[s.ligne([(103,97),(96,95)],R['silex'][5])];couteau(s,105,96,21,-168)
    # tetes qui sortent de la nuque : crocodile et faucon
    croco(s,82,30+b,.5,1,.1 if h else .5,h,f=f);tete_faucon(s,26,28+b,.62,-1,h,'suieb',f,0)
    # nemes et visage de face, comme sur les steles
    b+=6;cx,cy,k=55,37+b,1.12
    for q in(-1,1): m=mi(s,q,cx,[(10,14+b),(19,20+b),(28,44+b),(29,66+b),(20,72+b),(12,60+b)],'lapis',8,amb=2.2-(q>0)*.4);z=(yy-.4*np.abs(xx-cx))%4.4;s.pose(m&(z<1.8),'or',s.vol(m,8,amb=2.5-(q>0)*.4),0)
    s.forme([(cx-10,54+b),(cx+10,54+b),(cx+13,68+b),(cx-13,68+b)],'cuivre',8,amb=1.7);collier(s,cx,60+b,25,19,('or','turq','carn','lapis','or'))
    visage_e(s,cx,cy,k,h,'cuivre','lin','brun','noir',mach=1.06,sev=.35,nez=1.1,larg=1.04)
    m=s.forme([(cx-18,28+b),(cx-16,17+b),(cx-8,11+b),(cx,10+b),(cx+8,11+b),(cx+16,17+b),(cx+18,28+b),(cx+9,23+b),(cx,22+b),(cx-9,23+b)],'lapis',7,amb=2.4);z=np.hypot(xx-cx,yy-34-b)%4.2;s.pose(m&(z<1.6),'or',s.vol(m,7,amb=2.6),0);s.forme([(cx-18,28+b),(cx-9,23+b),(cx,22+b),(cx+9,23+b),(cx+18,28+b),(cx+17,31+b),(cx+9,26+b),(cx,25+b),(cx-9,26+b),(cx-17,31+b)],'or',2,amb=2.8)
    # couronne : cornes de belier, deux plumes, disque
    for q in(-1,1): s.meche((cx,10+b),(cx+q*14,14+b),(cx+q*25,7+b),3.4,1.2,'ivoire',3);s.forme([(cx+q*1,10+b),(cx+q*2,-2+b),(cx+q*7,-6+b),(cx+q*10,1+b),(cx+q*8,10+b)],'turq',4,amb=2.7);[s.ligne([(cx+q*3,9-3*i+b),(cx+q*8.6,7-3*i+b)],R['turq'][2]) for i in range(4)]
    soleil(s,cx,5+b,5.4);uraeus(s,cx,21+b,.72);return s
# ---- MEDJED : la maison d'Osiris, le tir de l'oeil
def med_f(f):
    s=ciel('vert',1.8,1.1,100,(C,50),100,2.2);s.pose(yy<9,'vert',1.6,0);plafond(s,3,9,13)
    lisiere(s,10);[s.meche((4+8*i,24),(4+8*i,20),(4+8*i,16),4,2,('carn','lapis','or')[i%3],2.6,1) for i in range(25)]
    for x in(16,176): colonne(s,x,18,92,9,'vert',.8,1,('or','carn','or'));signes(s,x,50,86,('djed','ankh','oeil','ra'),R['jaune'][4])
    for x in(40,152): [s.ligne([(x-9,30),(x-9,78)],R['vert'][4]),s.ligne([(x+9,30),(x+9,78)],R['vert'][4])];signes(s,x-4,32,76,('oeil','vip','eau','maison','plume') if x<90 else ('djed','roseau','pain','oeil','ra'),R['jaune'][3]);signes(s,x+5,32,76,('pain','ankh','roseau','plume') if x<90 else ('eau','plume','ankh','vip'),R['jaune'][3])
    sol(s,86,'vert',2.6);s.pose((yy>86)&(yy<87.4),'or',4,0);return s
def med(f,h=0):
    s=Toile(W,H);b=1.*S(f)
    # pieds nus, de profil tous les deux, comme sur le papyrus
    for x in(C-13,C+13): s.forme([(x-5,80),(x+5,80),(x+5,90),(x+4,96),(x-13,96.6),(x-15,93.6),(x-8,91),(x-5,87)],'cuivre',5,amb=2.5);[s.ligne([(x-14+2.4*i,93),(x-14.4+2.4*i,96)],R['cuivre'][1]) for i in range(3)];s.forme([(x-5.4,83),(x+5.4,83),(x+5.4,86.4),(x-5.4,86.4)],'or',2,lisse=False,amb=2.6)
    P=[(C-38,86+b*.4),(C-39,62+b),(C-34,34+b),(C-22,14+b),(C,6+b),(C+22,14+b),(C+34,34+b),(C+39,62+b),(C+38,86+b*.4),(C+20,88.6+b*.4),(C,87+b*.4),(C-20,88.6+b*.4)];m=s.forme(P,'ivoire',26,amb=2.5,force=4.3)
    # plis du drap
    for x0,x1,u in((-20,-31,.2),(-10,-17,.4),(8,12,.4),(20,30,.2),(-2,-3,.7)): s.meche((C+x0,(56 if u<.5 else 70)+b),(C+(x0+x1)/2,72+b),(C+x1,87+b*.4),2.4,1.4,'ivoire',2.1,0);s.ligne([(C+x0-1.6,60+b if u<.5 else 73+b),(C+x1-2.2,86+b*.4)],R['ivoire'][6])
    z=np.abs(yy-81-b*.6+.004*(xx-C)**2);s.pose(m&(z<1.6),'carn',3.4-1.2*(xx-C)/38+BB*.6,0);s.pose(m&(np.abs(yy-85.4-b*.5)<.6),'lapis',3,0)
    # ceinture rouge nouee
    y=62+b;t=y+3-.004*(xx-C)**2;s.pose(m&(np.abs(yy-t)<2.6),'carn',3.6-1.4*(xx-C)/38+1.*(yy<t-1)+BB*.5,0);s.pose(m&(np.abs(np.abs(yy-t)-3)<.5),'noir',2,0)
    s.meche((C-1,63+b),(C-7,70+b),(C-6,78+b),5,3,'carn',3.4);s.meche((C+1,63+b),(C+7,69+b),(C+8,76+b),5,3,'carn',3);rond(s,C,62+b,4,3.4,'carn',amb=3)
    e=fermes(h)
    for q in(-1,1):
        x,y=C+q*13,38+b;s.meche((C+q*4,29+b),(C+q*13,21.6+b),(C+q*25,29+b),4,1.6,'noir',1.5,0)
        if e: s.ligne([(x-8,y),(x,y+2.6),(x+8,y)],R['noir'][0]);s.ligne([(x-8,y+1),(x,y+3.6),(x+8,y+1)],R['noir'][0])
        else:
            s.forme([(x-10,y+1),(x-5,y-5),(x+3,y-6),(x+10,y-1),(x+4,y+4.6),(x-4,y+5)],'noir',3,cont=0,amb=.9,force=1);n=s.masque([(x-8,y+.6),(x-4,y-3.4),(x+2.6,y-4.4),(x+8,y-.8),(x+3,y+3),(x-3,y+3.4)]);s.pose(n,'jaune',5.4+BB,0);s.pose(n&(np.hypot(xx-x,yy-y+.4)<3.6),'carn',3.6+1.2*(yy>y),0);s.pose(np.hypot(xx-x,yy-y+.4)<1.7,'noir',1,0);s.px([x-1.6,x-1.1],[y-2]*2,R['lin'][6])
        s.meche((x+q*8,y),(x+q*13,y+1),(x+q*17,y-1),2,.9,'noir',1.4,0)
    if not h: # le trait de l'oeil
        g=.5+.5*S(f,1)
        for i,(a,w) in enumerate(((158,2.6),(170,1.4),(147,1.4))): u=math.radians(a);d=(xx-C+13)*math.cos(u)+(yy-38-b)*math.sin(u);v=-(xx-C+13)*math.sin(u)+(yy-38-b)*math.cos(u);w2=(w+.5*g)*(1+.012*d);n=(d>9)&(np.abs(v)<w2);s.pose(n,'jaune',5.2+1.2*(np.abs(v)<w2*.45)-.012*d+BB,0)
    return s
def med_d(s,f):
    # table d'offrandes
    x,y=162,88;s.forme([(x-1.8,y-9),(x+1.8,y-9),(x+4.4,y+8),(x-4.4,y+8)],'stuc',3,lisse=False,amb=2);s.forme([(x-14,y-12),(x+14,y-12),(x+12,y-8.6),(x-12,y-8.6)],'stuc',3,lisse=False,amb=2.6)
    [s.forme([(x-10+6*i,y-12),(x-10.6+6*i,y-20),(x-8+6*i,y-22),(x-5.4+6*i,y-20),(x-6+6*i,y-12)],('pap','jaune')[i%2],3,amb=2.6) for i in range(4)];lotus(s,x-1,y-25,.95,'lin','turq')
    x=30;s.forme([(x-2,y-14),(x+2,y-14),(x+4,y+8),(x-4,y+8)],'or',3,lisse=False,amb=2);s.forme([(x-7,y-19),(x+7,y-19),(x+4,y-13),(x-4,y-13)],'or',3,amb=2.6);flammes(s,x-5,x+5,y-19,14,f,4,3);halo(s,x,y-24,34,28,(255,180,80),.6)
# ---- NEHEBKAOU : bras et jambes d'homme, les deux jarres
def neh_f(f):
    s=ciel('carn',2.6,1.2,90,(C,40),100,1.6);s.pose(yy<8,'carn',1.4+BB*.6,0);plafond(s,3,8,16,'jaune')
    for i in range(5): x=6+45*i;s.forme([(x-3,10),(x+3,10),(x+3.6,84),(x-3.6,84)],'sang',4,lisse=False,amb=2.2);s.forme([(x-3,10),(x-6,6),(x+6,6),(x+3,10)],'jaune',3,lisse=False,amb=2)
    for x,q in((29,1),(164,-1)): # les sept cobras avales, en frise
        for i in range(3 if q>0 else 4): uraeus(s,x-(12 if q>0 else 16)+10.6*i+(2 if q>0 else 0),32,1.,f,'jaune','carn')
        s.pose((np.abs(xx-x)<20)&(yy>39)&(yy<41),'jaune',3.4,1)
    sol(s,84,'sang',2.8);s.pose((yy>84)&(yy<85.4),'jaune',3.6,0)
    # pains, vases, fruits
    for x,y in((14,92),(26,94),(20,86),(176,92),(166,95),(172,86)): rond(s,x,y,6.4,3.6,'pap',amb=2.7);[s.ligne([(x-2+3*i,y-2),(x-1+3*i,y+1)],R['pap'][2]) for i in range(2)]
    grappe(s,38,90,1.,f);return s
from boss_c import grappe
def neh(f,h=0):
    s=Toile(W,H);b=1.1*S(f);r='bleus';v='jaune'
    # queue derriere, enroulee
    corps(s,[(C+4,74),(C+26,84),(C+52,84),(C+66,72),(C+62,56+b),(C+48,54+b),(C+46,66)],12,3,r,v,1,n=200,ton=-.2)
    # jambes d'homme, accroupi de face
    for q in(-1,1):
        s.forme(capsule((C+q*8,80),(C+q*34,72+b*.5),9,8),'cuivre',8,amb=2.2+(q<0)*.3,force=4.4);s.forme(capsule((C+q*34,73+b*.5),(C+q*29,94),7.6,5),'cuivre',7,amb=2.5+(q<0)*.3,force=4.4);rond(s,C+q*34,71+b*.5,5.4,5,'cuivre',cont=0,amb=3)
        s.forme([(C+q*24,91),(C+q*34,91),(C+q*42,96),(C+q*42,99),(C+q*24,99)],'cuivre',4,amb=2.7);[s.ligne([(C+q*(41-2.6*i),95.6),(C+q*(41-2.6*i),98.6)],R['cuivre'][1]) for i in range(4)];s.forme([(C+q*23.6,86),(C+q*35.6,86),(C+q*35.4,90),(C+q*23.8,90)],'or',3,lisse=False,amb=2.5)
    # corps de serpent dresse, ventre d'or
    m=s.forme([(C-14,98),(C-22,84),(C-24,66+b),(C-27,54+b),(C-17,45+b),(C-13,32+b),(C+13,32+b),(C+17,45+b),(C+27,54+b),(C+24,66+b),(C+22,84),(C+14,98)],r,16,amb=2.2,force=4.4);ecailles(s,m,r,xx+40,yy+.01*(xx-C)**2+40,4,1.1);n=m&(np.abs(xx-C)<11+2.*np.sin((yy-34)*.06));s.pose(n,v,s.vol(n,12,amb=2.9)-1.6*(((yy+.02*(xx-C)**2)%5.4)<1.2),1)
    s.forme([(C-22,82),(C,86),(C+22,82),(C+18,96),(C+6,100),(C-6,100),(C-18,96)],'lin',8,amb=2.5);[s.meche((C+4*i,85),(C+3*i,91),(C+2.4*i,99),1.6,1,'lin',2,0) for i in range(-3,4)];s.forme([(C-23,78),(C,82.6),(C+23,78),(C+23,82),(C,87),(C-23,82)],'carn',2.4,amb=2.8);rond(s,C,84.4,3.2,3,'or',amb=2.8)
    collier(s,C,46+b,26,13,('or','carn','turq','or'))
    face_serp(s,C,24+b,1.3,h,.0 if h else .42+.1*S(f,1),r,v,'braise',f)
    # bras d'homme et jarres rondes
    for q in(-1,1):
        t=(q<0)*.35;y=(2 if h else 0)+b;s.forme(capsule((C+q*25,56+b),(C+q*49,62+b),8,6.6),'cuivre',7,amb=2.3+t,force=4.4);s.forme(capsule((C+q*49,62+b),(C+q*38,40+y),6.8,5),'cuivre',6,amb=2.6+t,force=4.4)
        s.forme([(C+q*36,47+y),(C+q*46,43+y),(C+q*48,48+y),(C+q*38,52+y)],'or',3,lisse=False,amb=2.6)
        X,Y=C+q*33,31+y;rond(s,X,Y,9.4,8.6,'ivoire',8,amb=2.6);s.pose(((xx-X)/9)**2+((yy-Y)/8.4)**2<(np.abs(yy-Y-1)<2)*1.,'turq',3.4-.12*(xx-X)+BB*.6,0);s.forme([(X-4.6,Y-7),(X-5.6,Y-11),(X+5.6,Y-11),(X+4.6,Y-7)],'ivoire',3,lisse=False,amb=2.8);s.pose(((xx-X)/4.6)**2+((yy-Y+10.8)/1.2)**2<1,'bleus',4.4,0)
        for i in range(4): s.forme(capsule((X+q*8-q*1.4*i,Y+3.4+2.2*i-3),(X+q*(1-.6*i),Y+4+2.2*i-3),1.9,1.7),'cuivre',2.6,amb=2.9+t)
    return s
def neh_d(s,f): rond(s,48,95,6,3.4,'pap',amb=2.8);rond(s,146,96,6,3.4,'pap',amb=2.8);lotus(s,60,95,.9,'lin','turq')
# ---- NOMBREUX-VISAGES : minuit, autour du corps du soleil
def mul_f(f):
    s=ciel('suieb',1.4,1.,100);halo(s,C,62,100,60,(255,190,90),1.1)
    [etoile5(s,x,y,2.4,'jaune',4) for x,y in((8,10),(30,6),(184,10),(162,5),(12,40),(180,42),(24,26),(168,28))]
    for i in range(16): u=math.radians(-180+12*i);d=np.abs((xx-C)*math.sin(u)-(yy-62)*math.cos(u));av=((xx-C)*math.cos(u)+(yy-62)*math.sin(u))>0;module(s,av&(d<np.hypot(xx-C,yy-62)*.035)&(np.hypot(xx-C,yy-62)<92),'suieb',.9)
    t=np.sin(yy*1.25+np.sin(xx*.19+f*math.pi/4)*1.8);s.pose((yy>88),'suieb',2.4+1.6*(t>.6)+BB*.6,1);return s
def mul(f,h=0):
    s=Toile(W,H);b=1.*S(f);r='ivoire';v='vin'
    # l'interieur de l'ovale
    m=((xx-C)/62)**2+((yy-68)/20)**2<1;s.pose(m,'carn',4.4-2.4*np.hypot((xx-C)/62,(yy-68)/20)+.4*S(f,1)+BB*.9,1);[etoile5(s,x,y,2,'jaune',6) for x,y in((62,58),(130,60),(140,74),(52,72))]
    # la momie couchee
    y=72;s.forme([(50,y+6),(56,y+3),(132,y+3),(140,y+7),(134,y+9),(56,y+9)],'or',3,amb=2.2)
    s.forme([(64,y-3),(72,y-8),(92,y-9),(114,y-7),(128,y-5),(133,y-9),(137,y-8),(137,y+3),(128,y+4),(70,y+4)],'lin',8,amb=2.5);[s.ligne([(74+6*i,y-8),(70+6*i,y-1),(73+6*i,y+4)],R['lin'][3]) for i in range(9)];[s.forme([(a,y-8.6),(a+3,y-8.6),(a+3,y+4),(a,y+4)],'carn',3,lisse=False,cont=0,amb=2.6) for a in(84,104)]
    s.forme([(49,y+3),(48,y-5),(53,y-8),(62,y-2),(72,y-3),(71,y+4)],'lapis',5,amb=2.2);[s.ligne([(50+3*i,y-5+i),(49+3.6*i,y+3)],R['or'][4]) for i in range(6)];s.forme([(53,y-2),(53,y-7),(57,y-9),(61,y-9),(62.6,y-11.6),(64.4,y-9),(66,y-8),(67,y-9),(68.4,y-7.6),(70,y-4),(66,y-.6),(58,y)],'jaune',5,amb=2.8);s.ligne([(57.6,y-6),(60.6,y-6.6)],R['noir'][0]);s.meche((66,y+1),(69,y+4),(72,y+3),2,1,'lapis',2.6)
    # scarabee sur la tete du dormeur
    X,Y=52,y-11;[s.meche((X+q*3,Y+c),(X+q*7,Y+c-1),(X+q*8,Y+c+3),1.6,1,'noir2',2.6) for q in(-1,1) for c in(-2,1,3)];rond(s,X,Y,4.6,4.4,'scara',5,amb=2.7);s.ligne([(X,Y-2),(X,Y+4)],R['scara'][1]);s.ligne([(X-5,Y-1.6),(X+5,Y-1.6)],R['or'][5]);rond(s,X,Y-5,2.4,1.6,'scara',amb=3)
    # le corps en ovale, la queue vers la gueule
    corps(s,[(C+4,46+b*.4),(C-34,46+b*.4),(C-66,56),(C-76,70),(C-60,86),(C-20,93),(C+24,93),(C+62,86),(C+76,70),(C+68,57),(C+46,49),(C+26,49)],10,3,r,v,-1,n=300)
    # cinq cous
    g=0 if h else .5+.15*S(f,1)
    for i,(x,yy_,q) in enumerate(((C-46,30,-1),(C+46,30,1),(C-27,18,-1),(C+27,18,1))):
        d=.9*S(f,i+1);P=[(C+q*(6 if i>1 else 12),50),(C+q*(10 if i>1 else 26),40+d),(x-q*4,yy_+7+d),(x-q*2,yy_+d)];corps(s,P,7.6,6.2,r,v,q,n=90);tete_serp(s,x,yy_+d,.78,q,g,h,r,v,a=-6 if i<2 else -16,oe='braise',f=f+i,sourcil='vin')
    m=s.forme([(C-8,56),(C-8.6,40),(C-7,26+b),(C+7,26+b),(C+8.6,40),(C+8,56),(C,59)],r,8,amb=2.3);ecailles(s,m,r,xx,yy,3.4,.9);n=m&(np.abs(xx-C)<4.4);s.pose(n,v,s.vol(n,5,amb=2.8)-1.4*((yy%4)<1.1),1);face_serp(s,C,20+b,.94,h,g,r,v,'braise',f);return s
def mul_d(s,f): halo(s,60,58,24,20,(255,220,120),.35+.1*S(f,1))
A3={'tutu-of-kellis':(tut_f,tut,rien),'medjed':(med_f,med,med_d),'nehebkau':(neh_f,neh,neh_d),'many-faced-serpent':(mul_f,mul,mul_d)}
if __name__=='__main__': sauve(A3,sys.argv[2:])
