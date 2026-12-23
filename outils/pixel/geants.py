from bb import *
from betes import S,rien
def meches(s,cx,y0,n,larg,ht,r,seed=3,w=6,ton=0,var=3):
    """barbe ou criniere en rideaux"""
    g=rr(seed)
    for rg_ in range(3):
        N=n-rg_
        for i in sorted(range(N),key=lambda i:-abs(i/(N-1)*2-1)):
            u=i/(N-1)*2-1;a=1-.22*rg_;s.meche((cx+u*larg*.62*a,y0-abs(u)*ht*.16),(cx+u*larg*1.08*a,y0+ht*.45*a),(cx+u*larg*.7*a,y0+ht*a*(1-.4*abs(u)**1.5)+g.normal(0,var)),w*(1-.1*rg_),1.2,r,2.1+.42*rg_+ton)
def epaules(s,cx,y,l,r,ton=0,h=50):
    s.forme([(cx-l,y+h),(cx-l+2,y+16),(cx-l*.8,y+3),(cx-l*.36,y-3),(cx,y-5),(cx+l*.36,y-3),(cx+l*.8,y+3),(cx+l-2,y+16),(cx+l,y+h)],r,20,amb=1.8+ton,force=4.2)
def poing(s,x,y,k,sx,r,ton=0):
    s.forme([(x-9*k,y-7*k),(x+9*k,y-7*k),(x+10*k,y+4*k),(x+6*k,y+9*k),(x-7*k,y+9*k),(x-10*k,y+3*k)],r,6*k,amb=2+ton)
    for i in range(4): s.forme(capsule((x-(6.6-4.5*i)*k,y-1*k),(x-(6.4-4.4*i)*k,y+7*k),2.5*k,2.3*k),r,3*k,amb=2.4+ton)
    s.forme(capsule((x+sx*8*k,y-4*k),(x-sx*2*k,y-3.6*k),2.6*k,2.3*k),r,3*k,amb=2.7+ton)
def pics(s,L,r='givre',ton=0):
    for x,y,dx,dy,w in L: s.forme([(x-w,y),(x+dx,y+dy),(x+w,y+1)],r,3,lisse=False,amb=2.6+ton,force=4.4)
# ---- YMIR
def ymir_f(f):
    s=ciel('nuit',4.4,1.1,90,(96,40),120,3);halo(s,0,70,70,80,(80,170,240),.6);halo(s,192,70,60,80,(255,110,40),.7)
    for i in range(13): x=i*16;pics(s,[(x,-2,2,14+9*rr(i).random(),6)],'givre',-1)
    pics(s,[(8,104,4,-60,14),(30,104,-3,-38,10),(166,104,4,-44,12),(186,104,-2,-66,13)],'givre',-1.2);return s
def ymir(f,h=0):
    s=Toile(W,H);b=1.2*S(f);cx=96
    epaules(s,cx,56+b,72,'givre',-.2)
    pics(s,[(44,60+b,-8,-24,8),(56,56+b,-3,-28,8),(33,66+b,-10,-16,7),(148,60+b,8,-24,8),(136,56+b,3,-28,8),(159,66+b,10,-16,7)],'givre')
    for sx in(-1,1):
        for i in range(6): s.meche((cx+sx*(10+2*i),12+3*i+b),(cx+sx*(28+i),24+5*i+b),(cx+sx*(30-i),52+5*i+b),8,2,'ecume',2.3 if sx<0 else 1.8)
    visage(s,cx,36+b,1.34,'givre','glace',h,.2 if h else .75+.15*S(f,1),sourcil='ecume')
    meches(s,cx,61+b,11,25,44,'ecume',5,7)
    pics(s,[(cx-18,15+b,-7,-18,5),(cx-8,10+b,-3,-16,5),(cx+2,9+b,2,-13,5),(cx+12,11+b,5,-17,5),(cx+20,17+b,9,-15,4)],'glace')
    s.ligne([(74,24+b),(79,32+b),(76,38+b)],R['glace'][4]);s.ligne([(116,46+b),(111,52+b)],R['glace'][4])
    for sx in(-1,1): poing(s,cx+sx*62,90+b*.5,1.25,-sx,'givre',.3 if sx<0 else 0)
    return s
def neige(s,f,n=46):
    for k,(a,b,c) in enumerate(rr(17).random((n,3))): u=(b+f/8)%1;s.px([(a*W+5*math.sin(u*6+k))%W],[u*H],R['givre'][6 if c>.5 else 4])
# ---- UTGARDA-LOKI
def utg_f(f):
    s=ciel('violet',2.6,1.,80,(96,36),110,2.6)
    for k,x in enumerate((10,48,144,182)): s.forme([(x-8,-4),(x+8,-4),(x+8,104),(x-8,104)],'bois',7,lisse=False,amb=2.2,grain=.4);[s.texte(x-3,6+16*j,'..k..\n.k.k.\nk.h.k\n.k.k.\n..k..',{'k':R['bois'][1],'h':R['violet'][4]}) for j in range(6)]
    for x in(29,163): s.forme([(x-4,44),(x+4,44),(x+2,52),(x-2,52)],'fer',3,lisse=False);flammes(s,x-5,x+5,44,18,f,4,int(x),'ecume');halo(s,x,36,30,30,(60,200,190),.5)
    return s
def utg(f,h=0):
    s=Toile(W,H);b=S(f);cx=96
    # doubles illusoires
    epaules(s,cx,64+b,52,'violet',-.3,44)
    for sx in(-1,1):
        for i in range(5): s.meche((cx+sx*(14+7*i),60+b+2*i),(cx+sx*(18+8*i),70+b+3*i),(cx+sx*(14+8*i),82+b+4*i),10,2,'loup',2.5 if sx<0 else 2)
    s.forme([(cx-30,14+b),(cx-20,2+b),(cx,-3+b),(cx+20,2+b),(cx+30,14+b),(cx+30,44+b),(cx+20,66+b),(cx-20,66+b),(cx-30,44+b)],'violet',9,amb=1.7);s.forme([(cx-22,14+b),(cx,4+b),(cx+22,14+b),(cx+22,44+b),(cx+12,62+b),(cx-12,62+b),(cx-22,44+b)],'noir',9,amb=.8,force=1)
    visage(s,cx,33+b,1.12,'mort','violet',h,0,sourcil='noir',larg=.9)
    s.meche((cx-9,48+b),(cx+1,53+b),(cx+11,45+b),2.6,1.2,'noir',1.2,0)
    if not h: 
        for i in range(-3,4): s.px([cx+1+i*2],[49.6+b-abs(i)*.4],R['lin'][5])
    meches(s,cx,56+b,7,11,26,'noir',9,4.6,.8,1.5)
    s.forme([(cx-21,18+b),(cx-22,6+b),(cx-15,12+b),(cx-9,2+b),(cx-4,11+b),(cx,0+b),(cx+4,11+b),(cx+9,2+b),(cx+15,12+b),(cx+22,6+b),(cx+21,18+b),(cx,14+b)],'or',3,lisse=False,amb=2.3);s.forme([(cx-3,12+b),(cx,8+b),(cx+3,12+b),(cx,16+b)],'violet',2,lisse=False,amb=3)
    for sx in(-1,1):
        x,y=cx+sx*50,72+b*2*sx
        s.forme(capsule((cx+sx*44,100),(x,y+10),11,6),'violet',8,amb=1.8);s.forme(capsule((x,y+8),(x,y+3),6,6.4),'mort',5,amb=2.2)
        for i in range(4): s.meche((x-5+3.4*i,y+1),(x-8+5*i,y-7),(x-7+4.6*i,y-13+2*abs(i-1.5)),4,1.8,'mort',3)
        m=np.hypot(xx-x-sx,yy-(y-23))<7+S(f,sx);s.pose(m,'violet',s.vol(m,7,amb=2.8)+BB,1);s.texte(int(x+sx)-2,int(y-25),'..a..\n.aba.\nabbba\n.aba.\n..a..',{'a':R['violet'][5],'b':R['lin'][6]})
    return s
def brume(s,f,r='violet',y0=86):
    for k in range(9): x=(k*25+f*3.1+9*(k%2))%(W+40)-20;m=((xx-x)/22)**2+((yy-(y0+9*(k%2)))/6)**2<1;s.pose(m&(BB>-.1),r,3.2+(yy<y0),0)
# ---- GLAM
def glam_f(f):
    s=ciel('nuit',4.2,1.1,70);disque(s,44,26,13,'lin');halo(s,44,26,60,50,(130,160,220),.5);etoiles(s,40,46)
    for k,(x,y,l) in enumerate(((44,31,30),(80,17,26),(150,28,34))): m=(((xx-x-1.5*S(f,k))/l)**2+((yy-y)/3.4)**2<1);s.pose(m,'nuit',2.4+BB+(yy<y),0)
    crete(s,72,20,'givre',2.6,31,8)
    s.forme([(140,62),(162,48),(186,62)],'mousse',4,lisse=False,amb=1.5);s.forme([(144,62),(182,62),(182,76),(144,76)],'bois',4,lisse=False,amb=2.2);s.forme([(158,65),(166,65),(166,76),(158,76)],'braise',9,lisse=False,amb=3.4);sol(s,76,'givre',4.4);return s
def glam(f,h=0):
    s=Toile(W,H);b=1.1*S(f);cx=94
    epaules(s,cx,58+b,64,'mort',-.6)
    g=rr(6)
    for rg_ in range(3):
        for i in range(16):
            u=(i+.5*(rg_%2))/15.5*2-1
            if abs(u)<=1: x=cx+u*(56-5*rg_);y=56+rg_*12-9*(1-u*u)+b;s.meche((x,y),(x+u*5,y+9),(x+u*9+g.normal(0,2),y+18+g.random()*10),10,1.6,'fourrure',1.9+.35*rg_)
    for sx in(-1,1):
        for i in range(7): s.meche((cx+sx*(4+3*i),9+1.6*i+b),(cx+sx*(20+2.6*i),20+4*i+b),(cx+sx*(21+1.4*i+g.normal(0,2)),52+5*i+b),7,1.4,'suie',1.9 if sx<0 else 1.5)
    visage(s,cx,37+b,1.3,'mort','lin',h,.25 if h else .8+.12*S(f,1),larg=.94,sourcil='mort')
    halo_=None
    for q in([(70,40),(74,50),(80,55)],[(118,42),(114,51),(110,55)],[(82,17),(90,20),(98,18)]): s.ligne([(x,y+b) for x,y in q],R['mort'][1])
    s.ligne([(104,14+b),(110,24+b),(107,30+b)],R['rouge'][2]);s.ligne([(105,14+b),(111,24+b)],R['rouge'][3])
    for i in range(6): s.meche((cx-10+4*i,11+b),(cx-14+6*i,18+b),(cx-15+6*i,28+b-3*abs(i-2.5)),4,1,'suie',2)
    for sx in(-1,1):
        x,y=cx+sx*62,72+b*1.6
        s.forme(capsule((cx+sx*58,104),(x,y+8),11,7),'mort',8,amb=1.9)
        s.forme(capsule((x,y+8),(x-sx*2,y-1),8,8),'mort',6,amb=2)
        for i in range(4): u=(i-1.5);s.meche((x+u*4.4,y-3),(x+u*6,y-13),(x+u*5-sx*4,y-20+abs(u)*2),5,2.6,'mort',2.7,1,False);s.meche((x+u*5-sx*4,y-19+abs(u)*2),(x+u*5-sx*5,y-23+abs(u)*2),(x+u*4-sx*7,y-26+abs(u)*2),2.8,.8,'noir',3)
    return s
# ---- SURT
def surt_f(f):
    s=ciel('braise',4.4,1.3,92);crete(s,64,30,'suie',2,41,9,5);flammes(s,-6,60,96,64,f,7,3);flammes(s,132,198,96,64,f,7,4);return s
def surt(f,h=0):
    s=Toile(W,H);b=1.2*S(f);cx=92;ch=.6+.4*S(f,1)
    # epee de feu, derriere le bras
    X0,Y0,X1,Y1=150,84,176,-6
    for k in range(15): u=k/14;x=X0+(X1-X0)*u;y=Y0+(Y1-Y0)*u;ph=f*math.pi/4+k*1.9;s.meche((x-5,y+4),(x-9+3*math.sin(ph),y-5),(x-5+4*math.sin(ph+1),y-15),8,1,'braise',2.4,0);s.meche((x+5,y+4),(x+10+3*math.sin(ph),y-4),(x+6+4*math.sin(ph),y-14),8,1,'braise',2.8,0)
    s.forme([(144,80),(156,83),(181,4),(178,-6),(170,2)],'braise',6,lisse=False,amb=3.8,force=3)
    s.ligne([(151,78),(175,4)],R['lin'][6])
    epaules(s,cx,58+b,66,'suie',-.1)
    for q in([(40,66),(50,72),(48,82),(58,90)],[(58,62),(66,70),(76,72)],[(140,64),(132,72),(136,84),(126,92)],[(120,62),(112,72)],[(50,72),(60,70)],[(92,80),(88,90),(94,99)],[(70,84),(78,90)]):
        s.ligne([(x,y+b) for x,y in q],R['braise'][3 if ch>.5 else 2]);s.ligne([(x,y+b+1) for x,y in q],R['braise'][5 if ch>.5 else 4])
    for sx in(-1,1): 
        s.meche((cx+sx*17,20+b),(cx+sx*42,20+b),(cx+sx*36,-6+b),11,1.4,'noir',3);
        for i in range(4): s.px([cx+sx*(26+3*i)]*2,[17-i*1.4+b,18-i*1.4+b],R['noir'][1])
    for k in range(11): u=k/10*2-1;ph=f*math.pi/4+k*1.7;s.meche((cx+u*19,17+4*abs(u)+b),(cx+u*25+3*math.sin(ph),4+b),(cx+u*22+3*math.sin(ph+1),-8+13*abs(u)+b+2*math.sin(ph)),9,1,'braise',3+1.2*(k%2),0)
    visage(s,cx,37+b,1.34,'suie','braise',h,.2 if h else .8+.15*S(f,1),ton=.3,sourcil='braise')
    if not h: m=((xx-cx)/9)**2+((yy-(58+b))/4)**2<1;s.pose(m&(np.abs(s.c.astype(int).sum(2))<130),'braise',3.6+BB*2,0)
    for k in range(13): u=k/12*2-1;ph=f*math.pi/4+k*2.1;s.meche((cx+u*16,60-abs(u)*9+b),(cx+u*24+2*math.sin(ph),74+b),(cx+u*17+3*math.sin(ph+1),94-14*abs(u)+b),9,1.2,'braise',2.7+1.3*(k%2),0)
    for q in([(74,22),(80,29),(77,35)],[(112,24),(106,30)],[(72,44),(78,50)]): s.ligne([(x,y+b) for x,y in q],R['braise'][4])
    # poing et garde
    s.forme([(134,83),(166,89),(165,95),(133,89)],'noir',3,lisse=False,amb=2.6);poing(s,149,93,1.05,-1,'suie',.6);poing(s,34,92+b*.5,1.2,1,'suie',.5)
    s.ligne([(28,86),(33,92),(40,90)],R['braise'][4]);return s
def feu_d(s,f): flammes(s,-6,198,101,16,f,22,12);braises(s,44,f)
# ---- KRONOS
def kron_f(f):
    s=ciel('bleu',2.8,1.,90,(96,34),110,2.6);etoiles(s,70,80,'or')
    for k in range(16): u=k*math.pi/8+.1;s.ligne([(96+50*math.cos(u),38+46*math.sin(u)),(96+(66+8*(k%2))*math.cos(u),38+(60+8*(k%2))*math.sin(u))],R['or'][3 if k%2 else 4])
    for x in(14,178): s.forme([(x-11,14),(x+11,14),(x+11,104),(x-11,104)],'marbre',9,lisse=False,amb=1.7);[s.ligne([(x-7+4*i,18),(x-7+4*i,100)],R['marbre'][2]) for i in range(5)];s.forme([(x-16,4),(x+16,4),(x+12,14),(x-12,14)],'marbre',4,lisse=False,amb=2.2)
    return s
def kron(f,h=0):
    s=Toile(W,H);b=1.1*S(f);cx=96
    epaules(s,cx,60+b,62,'hale',0)
    s.ligne([(96,72+b),(95,100)],R['hale'][2]);s.ligne([(60,84+b),(76,92+b),(92,88+b)],R['hale'][2]);s.ligne([(100,88+b),(116,92+b),(132,84+b)],R['hale'][2])
    for i in range(7): s.meche((128+4*i,56+b+2*i),(106-2*i,74+b+3*i),(70-6*i,96+b+3*i),8,6,'violet',3.2-.25*i)
    m=np.hypot(xx-133,yy-(62+b))<6;s.pose(m,'or',s.vol(m,5,amb=2.4),1)
    for sx in(-1,1):
        for i in range(7): s.meche((cx+sx*(6+3*i),9+2*i+b),(cx+sx*(26+1.6*i),24+4*i+b),(cx+sx*(27+.5*i),54+5*i+b),8,1.8,'argent',2.5 if sx<0 else 2)
    visage(s,cx,36+b,1.24,'hale','or',h,.2 if h else .9+.1*S(f,1),sourcil='argent')
    meches(s,cx,58+b,11,23,42,'argent',7,6.6)
    s.forme([(cx-23,20+b),(cx-25,4+b),(cx-17,11+b),(cx-13,-1+b),(cx-6,9+b),(cx,-4+b),(cx+6,9+b),(cx+13,-1+b),(cx+17,11+b),(cx+25,4+b),(cx+23,20+b),(cx,15+b)],'or',3,lisse=False,amb=2.4)
    for x in(-14,0,14): s.px([cx+x,cx+x],[13+b,14+b],R['rouge'][4])
    # faucille d'adamant
    y=b*1.4;s.forme([(33,56+y),(38,56+y),(41,104),(36,104)],'brun',3,lisse=False,amb=2.4)
    P=arc(56,34+y,28,30,95,285,1);n=len(P)//2;O=P[:n];I=[(56+(28-1.5-11*math.sin(math.pi*k/(n-1)))*math.cos(math.radians(95+190*k/(n-1))),34+y+(30-1.5-11*math.sin(math.pi*k/(n-1)))*math.sin(math.radians(95+190*k/(n-1)))) for k in range(n)]
    s.forme([(x-3,v) for x,v in O+I[::-1]],'fer',5,lisse=False,amb=2.3,force=4.6)
    s.forme([(30,58+y),(56,60+y),(56,65+y),(30,64+y)],'or',2,lisse=False,amb=2.4);poing(s,38,80+y,1.1,1,'hale',.4)
    # pierre emmaillotee
    x,y=158,80-b;s.forme(capsule((x,y+4),(x+2,y-12),14,11),'lin',9,amb=1.8,force=3.6)
    for i in range(5): s.ligne([(x-12,y+10-7*i),(x,y+6-7*i),(x+13,y+10-7*i)],R['lin'][2]);s.ligne([(x-12,y+11-7*i),(x,y+7-7*i)],R['lin'][6])
    s.forme([(x-4,y-17),(x+7,y-17),(x+8,y-9),(x+2,y-6),(x-5,y-9)],'pierre',5,amb=2.6);poing(s,x-2,96,1.1,-1,'hale',.1);return s
# ---- POLYPHEME
def poly_f(f):
    s=ciel('suie',2.4,1.,90,(150,40),80,2.);m=((xx-152)/38)**2+((yy-40)/42)**2<1;s.pose(m,'bleu',3.2+yy/34+BB,1);q=m&(yy>56);s.pose(q,'mer',3+1.2*(np.sin(yy*1.8+f*math.pi/4)>.5),0);disque(s,166,26,6,'or')
    s.forme([(140,55),(162,55),(158,60),(144,60)],'brun',2,lisse=False);s.ligne([(151,55),(151,40)],R['brun'][3]);s.forme([(145,42),(157,42),(158,52),(144,52)],'lin',4,lisse=False)
    for k in range(10): x=k*21;pics(s,[(x,-3,1,12+12*rr(k+3).random(),8)],'suie',-.6)
    sol(s,82,'suie',3);flammes(s,2,24,84,24,f,4,5);halo(s,13,72,54,46,(255,120,40),.5);return s
def poly(f,h=0):
    s=Toile(W,H);b=1.3*S(f);cx=88
    epaules(s,cx,58+b,68,'terre',.1)
    for i in range(9): s.meche((36+3*i,58+b+3*i),(60+4*i,76+b+3*i),(100+6*i,98+b+3*i),11,8,'fourrure',2.9-.12*i)
    for sx in(-1,1): s.forme([(cx+sx*21,30+b),(cx+sx*29,25+b),(cx+sx*30,36+b),(cx+sx*22,44+b)],'terre',4,amb=2)
    visage(s,cx,38+b,1.42,'terre','verre',h,.25 if h else .85+.15*S(f,1),cyclope=True,nez=1.25)
    g=rr(2)
    for k in range(13): u=k/12*2-1;s.meche((cx+u*13,8+5*abs(u)+b),(cx+u*26,2+9*abs(u)+b),(cx+u*30+g.normal(0,2),12+24*abs(u)+b),7,1.4,'noir',2.6)
    meches(s,cx,66+b,11,23,32,'noir',4,6.4,.5)
    # massue
    s.forme([(158,100),(166,100),(180,30+b),(174,14+b),(160,16+b),(153,30+b)],'brun',9,amb=2,grain=.4)
    for x,y in((160,28),(172,26),(166,40),(158,46),(171,50)): m=(xx-x)**2+(yy-y-b)**2<7;s.pose(m,'brun',s.vol(m,3,amb=1.2),1)
    poing(s,163,82+b,1.3,-1,'terre',.2);poing(s,30,88+b*.5,1.3,1,'terre',.4);return s
def moutons(s,f):
    for x,y in((62,92),(120,94)):
        for a,c in((-7,0),(0,-2),(7,0),(-4,3),(4,3)): m=(xx-x-a)**2+(yy-y-c)**2<20;s.pose(m,'lin',s.vol(m,4,amb=2.4),1)
        s.forme([(x-14,y-2),(x-9,y-4),(x-8,y+3),(x-12,y+4)],'noir',2,amb=2.4);s.px([x-11],[y-1],R['or'][6])
# ---- SPHINX
def sphinx_f(f):
    s=ciel('or',5,1.6,74);disque(s,152,46,16,'lin',5);halo(s,152,46,60,50,(255,220,140),.4);crete(s,72,16,'terre',3,51,10);crete(s,82,8,'terre',2,52);
    for x in range(118,186,9): s.forme([(x,64),(x+7,64),(x+7,74),(x,74)],'terre',3,lisse=False,amb=2.2)
    return s
def sphinx(f,h=0):
    s=Toile(W,H);b=S(f);cx=82;v=3*S(f,.7);L='lionne'
    # ailes d'aigle
    for sx in(-1,1):
        for rg_ in range(3):
            for k in range(8-rg_): u=math.radians(-78+13*k+v);l=(64-15*rg_)*(1-.055*k);x0,y0=cx+sx*(16+rg_*2),58+b;dx,dy=math.cos(u)*sx,math.sin(u);s.meche((x0,y0),(x0+dx*l*.5+sx*2,y0+dy*l*.55-5),(x0+dx*l,y0+dy*l),9-rg_,2,('bleu','or','lin')[rg_],3.1-.18*k-(sx>0)*.4)
    # arriere-train et queue
    corps(s,[(140,92),(160,88),(166,70),(156,58+b),(166,46+b)],3.4,2,L,None,ecail=False);[s.meche((166,47+b),(166+3*i,41+b),(165+5*i,33+b),5,1,'brun',2.8) for i in(-1,0,1)]
    s.forme([(96,66),(130,68),(150,80),(150,98),(100,98)],L,14,amb=1.7);s.forme([(124,78),(144,76),(152,88),(148,98),(122,98)],L,10,amb=2.1);s.forme([(118,92),(146,92),(148,99),(112,99)],L,5,amb=2.3)
    s.forme([(60,60+b),(104,60+b),(110,78),(104,99),(60,99),(55,78)],L,15,amb=2.2);s.ligne([(82,70+b),(82,96)],R[L][2])
    for sx in(-1,1):
        x=cx+sx*15;s.forme([(x-8,72),(x+8,72),(x+7,94),(x+9,99),(x-9,99),(x-7,94)],L,7,amb=2.3 if sx<0 else 1.8);[s.meche((x-6+4*i,95),(x-7+4*i,98),(x-7+4*i,102),4.4,2,L,3) for i in range(4)]
    # collier
    for rg_ in range(1,5):
        n=9-rg_%2
        for i in range(n): u=(i+.5)/n*2-1;x=cx+u*(21-1.8*(4-rg_)*0-rg_*1.2);y=83-6.4*rg_-3*abs(u)+b;s.meche((x,y-5),(x+u*2,y),(x+u*1.5,y+6-3*abs(u)),6,1.6,('lin','bleu','lin','rouge','or')[rg_],2.8-(u>.3)*.5)
    # chevelure, visage de femme
    for sx in(-1,1):
        for i in range(7): s.meche((cx+sx*(5+2.6*i),9+2.*i+b),(cx+sx*(20+1.4*i),24+4*i+b),(cx+sx*(19+1.*i),50+3*i+b),7,3,'noir',2.7 if sx<0 else 2.2)
    s.forme([(cx-7,44+b),(cx+7,44+b),(cx+8,56+b),(cx-8,56+b)],'chair',5,amb=1.2)
    s.forme([(cx-14,20+b),(cx-10,11+b),(cx,8+b),(cx+10,11+b),(cx+14,20+b),(cx+13.4,34+b),(cx+8,44+b),(cx+2.6,48+b),(cx-2.6,48+b),(cx-8,44+b),(cx-13.4,34+b)],'chair',12,amb=2.7,force=3.4)
    P=R['chair'];n=R['noir'][0]
    for sx in(-1,1):
        x,y=cx+sx*6.4,28+b
        s.ligne([(cx+sx*2.6,23.4+b),(cx+sx*7,21.4+b),(cx+sx*11.4,23.4+b)],R['noir'][1]);s.ligne([(cx+sx*2.6,24.4+b),(cx+sx*5,22.8+b)],R['noir'][2])
        if h: s.ligne([(x-3,y),(x+3,y)],n)
        else: m=((xx-x)/3.8)**2+((yy-y)/1.9)**2<1;s.pose(m,'lin',np.full((H,W),5.),1);m=((xx-x)/1.7)**2+((yy-y)/1.9)**2<1;s.pose(m,'or',np.full((H,W),4.),0);s.px([x-.5,x-.5],[y-1,y],n)
        s.ligne([(cx+sx*2.6,26.6+b),(cx+sx*7,25.2+b),(cx+sx*12.6,26+b)],n);s.px([cx+sx*13.4],[25+b],n)
        s.forme([(cx+sx*8,34+b),(cx+sx*12,33+b),(cx+sx*10,39+b)],'chair',3,cont=0,amb=2.6 if sx<0 else 1.9)
    s.ligne([(cx+1.4,28+b),(cx+2,35+b)],P[3]);s.ligne([(cx-.6,26+b),(cx-.6,35+b)],P[6]);s.ligne([(cx-2,36.6+b),(cx+2,36.6+b)],P[2])
    s.texte(int(cx)-4,int(40+b),'..rr.rr..\n.rRRRRRr.\nkkkkkkkkk\n.rRWRRRr.\n...rrr...',{'r':R['rouge'][3],'R':R['rouge'][4],'k':R['rouge'][1],'W':R['rouge'][6]})
    s.forme([(cx-16,16+b),(cx-10,8+b),(cx,5+b),(cx+10,8+b),(cx+16,16+b),(cx+10,12.6+b),(cx,10+b),(cx-10,12.6+b)],'or',2.4,amb=2.6);s.forme([(cx-3,8+b),(cx,2+b),(cx+3,8+b),(cx,12+b)],'rouge',2,lisse=False,amb=2.8);return s
def rocher(s,f):
    sol(s,95,'pierre',4)
    for x in(18,28,172): m=((xx-x)/5)**2+((yy-94)/4.4)**2<1;s.pose(m,'lin',s.vol(m,4,amb=2),1);s.px([x-2,x+1],[94,94],R['noir'][0])
# ---- CHIMERE
def chim_f(f):
    s=ciel('suie',3.4,1.2,80);crete(s,64,34,'suie',2.6,61,6,4);m=(np.abs(xx-150)<7+(yy-34)*.2)&(yy>32)&(yy<80);flammes(s,140,160,42,30,f,4,6);halo(s,150,30,60,50,(255,110,40),.6);sol(s,84,'terre',2.4);return s
def chim(f,h=0):
    s=Toile(W,H);b=1.2*S(f);cx=70;L='lionne'
    # corps
    s.forme([(80,50),(140,54),(164,66),(166,96),(90,98)],L,18,amb=1.8);s.forme([(136,64),(162,64),(170,82),(162,99),(134,99)],L,12,amb=2)
    # queue-serpent
    d=2*S(f,1);corps(s,[(162,76),(182,66),(184,44),(168,30+d),(160,24+d)],6,5,'verre','peste',1,ton=.2);tete(s,156,24+d,1.,-1,'verre',.1,.2 if h else .8,None,'braise','lin','mousse',h)
    # chevre
    x,y=118,30+b*.7;s.forme([(108,62),(110,40),(124,36),(132,62)],'lin',9,amb=1.9)
    for i in range(3): s.meche((x-9,y-9),(x+4+4*i,y-24+3*i),(x+20+3*i,y-15+5*i),5,1.2,'cuir',2.2+.3*i)
    s.forme([(x-20,y+7),(x-14,y-3),(x-6,y-10),(x+5,y-9),(x+9,y),(x+2,y+9),(x-8,y+8),(x-15,y+13)],'lin',8,amb=2.3,force=4.4);s.forme([(x+5,y-6),(x+17,y-3),(x+15,y+2),(x+6,y)],'lin',3,amb=1.9)
    oeil(s,x-6,y-3,'or',1,h);s.px([x-18],[y+7],R['noir'][0]);s.ligne([(x-17,y+11),(x-9,y+7)],R['rouge'][2]);[s.meche((x-13+2*i,y+10),(x-13+2*i,y+16),(x-15+2*i,y+22),3,1,'lin',3) for i in range(3)]
    # criniere de feu sombre
    g=rr(8)
    for rg_ in range(4):
        for i in range(20):
            u=2*math.pi*(i+.5*(rg_%2))/20;r0=28-6*rg_;r1=47-6.5*rg_+g.normal(0,2.5)+1.5*S(f,i);s.meche((cx+r0*math.cos(u)*.8,48+b+r0*math.sin(u)*.8),(cx+(r0+9)*math.cos(u+.12),48+b+(r0+9)*math.sin(u+.12)),(cx+r1*math.cos(u+.05),48+b+r1*math.sin(u+.05)*.98),9,1.4,('suie','suie','terre','terre')[rg_],2.2+.35*rg_)
    for sx in(-1,1): s.forme([(cx+sx*15,26+b),(cx+sx*24,16+b),(cx+sx*28,24+b),(cx+sx*22,33+b)],L,4,amb=2.4)
    s.forme([(cx-19,32+b),(cx-8,24+b),(cx+8,24+b),(cx+19,32+b),(cx+20,46+b),(cx+13,60+b),(cx-13,60+b),(cx-20,46+b)],L,15,amb=2.3,force=4.4)
    G=2 if h else 12+2*S(f,1);s.forme([(cx-12,58+b),(cx+12,58+b),(cx+9,70+G+b),(cx,74+G+b),(cx-9,70+G+b)],L,5,amb=1.8);s.forme([(cx-10,56+b),(cx+10,56+b),(cx+7,68+G+b),(cx,71+G+b),(cx-7,68+G+b)],'noir',4,amb=.8,force=1)
    if not h: s.pose(((xx-cx)/6)**2+((yy-(66+G+b))/7)**2<1,'braise',4.2+(yy-66-G)*.2+BB,0)
    for x in(-7.6,7.6): s.meche((cx+x,69+G+b),(cx+x,65+G+b),(cx+x*.95,60+G+b),3,.8,'lin',4.4)
    for sx in(-1,1): s.forme([(cx,51+b),(cx+sx*9,49+b),(cx+sx*14,56+b),(cx+sx*9,63+b),(cx+sx*1,60+b)],L,6,amb=3 if sx<0 else 2.5);s.meche((cx+sx*8,60+b),(cx+sx*8,65+b),(cx+sx*7.6,72+b),4,.8,'lin',4.7);[s.px([cx+sx*(6+3*i)],[56+b+i%2],R[L][1]) for i in range(3)]
    s.forme([(cx-5,26+b),(cx+5,26+b),(cx+6.4,46+b),(cx-6.4,46+b)],L,6,cont=0,amb=3.1);s.forme([(cx-6.4,45+b),(cx+6.4,45+b),(cx+4,51+b),(cx,53+b),(cx-4,51+b)],'suie',4,amb=2)
    for sx in(-1,1):
        s.forme([(cx+sx*4,38+b),(cx+sx*15,32+b),(cx+sx*15,38+b),(cx+sx*8,42+b)],'noir',3,cont=0,amb=.8,force=1)
        if not h: m=((xx-cx-sx*10.4)/3.6)**2+((yy-37-b)/1.8)**2<1;s.pose(m,'braise',np.full((H,W),5.),0);s.px([cx+sx*10.4],[37+b],R['noir'][0])
        s.meche((cx+sx*3,37+b),(cx+sx*9,31+b),(cx+sx*18,29+b),4.6,2,L,3.5)
    for x0 in(48,92): s.forme([(x0-10,80),(x0+10,80),(x0+11,98),(x0-11,98)],L,8,amb=2);[s.meche((x0-7+5*i,94),(x0-8+5*i,97),(x0-8+5*i,101),4.6,1.4,'lin',4) for i in range(4)]
    return s
def chim_d(s,f): flammes(s,0,44,101,18,f,7,9);braises(s,26,f)
# ---- TYPHON
def typh_f(f):
    s=ciel('nuit',3.6,1.1,80)
    for k,(x,y,l) in enumerate(((20,12,50),(96,6,60),(170,14,46),(60,22,40),(140,24,44))): m=((xx-x-2*S(f,k))/l)**2+((yy-y)/9)**2<1;s.pose(m,'nuit',1.8+1.6*(yy<y-2)+BB,0)
    for X,F_ in((14,(0,1)),(180,(4,5)),(66,(6,))):
        if f in F_:
            P=[(X,0),(X-6,18),(X+2,22),(X-7,42),(X+1,45),(X-5,66)]
            for d,c in((1,R['ecume'][3]),(-1,R['ecume'][3]),(0,R['lin'][6])): s.ligne([(x+d,y) for x,y in P],c)
    s.forme([(40,100),(84,58),(92,56),(104,58),(150,100)],'suie',14,amb=1.8);halo(s,96,56,90,60,(255,110,40),.5);return s
def typh(f,h=0):
    s=Toile(W,H);b=1.2*S(f);cx=96;v=3*S(f,.8)
    for sx in(1,-1): F=lambda P:[(cx+sx*(x-cx),y) for x,y in P];voile_aile(s,F([(122,60+b),(146,14+v),(190,-2+v),(196,26+v),(186,52+v*.6),(164,72),(134,78)]),'aile',.2 if sx<0 else -.3,'nuit')
    N=[((30,-1.),(66,54),(46,40)),((60,-1.),(74,40),(66,18)),((20,-1.),(60,70),(34,68))]
    for i,(_,a,e) in enumerate(N):
        for sx in(-1,1):
            d=2*S(f,i*1.7+sx);A=(cx-sx*-1*(cx-a[0]),a[1]) if 0 else (cx+sx*(cx-a[0]),a[1]);Ee=(cx+sx*(cx-e[0]),e[1]+d)
            corps(s,[(cx+sx*24,74+b),A,(Ee[0]-sx*3,Ee[1]+6),Ee],6.4,5,'verre','peste',sx,ton=.2 if sx<0 else -.4);tete(s,Ee[0]+sx*4,Ee[1],.95,sx,'verre',-.1,.2 if h else .6+.25*S(f,i*2),None,'braise','lin','mousse',h,ton=0 if sx<0 else -.3)
    epaules(s,cx,64+b,46,'suie',.4,40)
    for q in([(74,72),(82,78),(80,88)],[(118,72),(110,80),(114,90)],[(96,76),(94,88),(98,98)]): s.ligne([(x,y+b) for x,y in q],R['braise'][4]);s.ligne([(x+1,y+b) for x,y in q],R['braise'][3])
    for i in range(13): u=i/12*2-1;ph=f*math.pi/4+i*1.8;s.meche((cx+u*19,20+8*abs(u)+b),(cx+u*29+3*math.sin(ph),8+10*abs(u)+b),(cx+u*30+4*math.sin(ph+1),-6+26*abs(u)+b),9,1.2,'noir',3)
    visage(s,cx,42+b,1.24,'suie','braise',h,.2 if h else 1.+.1*S(f,1),ton=.6,sourcil='suie')
    if not h: m=((xx-cx)/7.5)**2+((yy-(63+b))/4)**2<1;s.pose(m&(s.c.astype(int).sum(2)<120),'braise',4+BB*2,0)
    for sx in(-1,1): s.meche((cx+sx*14,24+b),(cx+sx*26,18+b),(cx+sx*24,0+b),8,1.2,'lin',3)
    meches(s,cx,68+b,9,18,28,'noir',11,6,.4);return s
def typh_d(s,f): flammes(s,10,182,101,13,f,18,15);braises(s,34,f)
# ---- GEANTS
def gig_f(f):
    s=ciel('terre',4.8,1.4,76);crete(s,66,24,'terre',2.6,71,8)
    for x in range(132,186,10): s.forme([(x-2.4,40),(x+2.4,40),(x+2.4,68),(x-2.4,68)],'marbre',2.4,lisse=False,amb=2)
    s.forme([(126,68),(188,68),(188,72),(126,72)],'marbre',2,lisse=False);s.forme([(126,40),(157,27),(188,40)],'marbre',4,lisse=False,amb=2.2);halo(s,30,60,80,60,(255,130,70),.4);sol(s,86,'terre',3);return s
def casque(s,cx,cy,k,r,pan='rouge'):
    for i in range(12): u=math.radians(196+13.5*i);s.meche((cx+16*k*math.cos(u),cy+15*k*math.sin(u)),(cx+22*k*math.cos(u),cy+22*k*math.sin(u)),(cx+28*k*math.cos(u+.1),cy+26*k*math.sin(u+.1)),7*k,3,pan,3-.07*abs(i-4))
    s.forme([(cx-19*k,cy+4*k),(cx-17*k,cy-9*k),(cx-9*k,cy-18*k),(cx,cy-20*k),(cx+9*k,cy-18*k),(cx+17*k,cy-9*k),(cx+19*k,cy+4*k),(cx+16*k,cy+22*k),(cx+10*k,cy+20*k),(cx+12.5*k,cy+2*k),(cx+13.6*k,cy-4.5*k),(cx+3*k,cy-5.6*k),(cx+2.6*k,cy+9*k),(cx,cy+12*k),(cx-2.6*k,cy+9*k),(cx-3*k,cy-5.6*k),(cx-13.6*k,cy-4.5*k),(cx-12.5*k,cy+2*k),(cx-10*k,cy+20*k),(cx-16*k,cy+22*k)],r,9*k,lisse=False,amb=2.,force=4.7)
    s.ligne([(cx-15*k,cy-8*k),(cx-3*k,cy-9*k)],R['or'][6]);s.ligne([(cx+3*k,cy-9*k),(cx+15*k,cy-8*k)],R['or'][3]);s.ligne([(cx,cy-18*k),(cx,cy-9*k)],R[r][2])
def geantun(s,cx,y,k,peau,arm,pan,f,h,ton=0,ph=0):
    b=1.2*S(f,ph);epaules(s,cx,y+22*k+b,46*k,peau,ton,60)
    s.forme([(cx-26*k,y+24*k+b),(cx+26*k,y+24*k+b),(cx+30*k,y+44*k),(cx+24*k,104),(cx-24*k,104),(cx-30*k,y+44*k)],arm,16*k,amb=1.6+ton,force=4.6)
    for sx in(-1,1): s.ligne([(cx+sx*22*k,y+40*k+b),(cx+sx*12*k,y+45*k+b),(cx+sx*2*k,y+42*k+b)],R[arm][1]);s.forme(arc(cx+sx*35*k,y+30*k+b,15*k,14*k,185,355,12*k),arm,6*k,lisse=False,amb=1.9+ton+(.4 if sx<0 else 0))
    s.ligne([(cx,y+30*k+b),(cx,102)],R[arm][1])
    visage(s,cx,y+b,k*1.0,peau,'braise',h,.2 if h else .7,ton=ton);meches(s,cx,y+17*k+b,9,15*k,20*k,'noir',5,5*k,.4+ton);casque(s,cx,y+b,k,arm,pan)
def gig(f,h=0):
    s=Toile(W,H);geantun(s,36,46,.82,'hale','bronze','bleu',f,h,-.7,2);geantun(s,158,48,.82,'terre','fer','violet',f,h,-.8,4)
    b=1.2*S(f);geantun(s,96,40,1.24,'chair','bronze','rouge',f,h)
    # rocher leve et lance
    s.forme(capsule((150,76+b),(164,46+b),9,7),'chair',8,amb=2);s.forme([(146,30+b),(152,14+b),(168,8+b),(184,16+b),(186,32+b),(174,42+b),(156,42+b)],'pierre',12,lisse=False,amb=2.2,grain=.6);[s.ligne([(x,y+b) for x,y in q],R['pierre'][1]) for q in([(156,18),(164,26),(160,36)],[(164,26),(176,22)])];poing(s,164,44+b,.9,-1,'chair',.2)
    s.ligne([(24,0),(40,100)],R['brun'][0]);
    for e,c in((1,5),(2,4),(3,2)): s.ligne([(24+e,0),(40+e,100)],R['brun'][c])
    s.forme([(20,14),(22,0),(25,-12),(31,0),(31,13),(27,18)],'fer',3,lisse=False,amb=2.4);poing(s,38,78+b,1.05,1,'chair',.4);return s
G={'ymir':(ymir_f,ymir,neige),'utgarda-loki':(utg_f,utg,brume),'glam':(glam_f,glam,neige),'surt':(surt_f,surt,feu_d),'kronos':(kron_f,kron,rien),'polyphemus':(poly_f,poly,moutons),'sphinx':(sphinx_f,sphinx,rocher),'chimera':(chim_f,chim,chim_d),'typhon':(typh_f,typh,typh_d),'gigantes':(gig_f,gig,rien)}
if __name__=='__main__':
    from betes import compose
    S_=Image.new('RGB',(3*(W*3+6),4*(H*3+6)))
    for i,k in enumerate(G): S_.paste(Image.fromarray(compose(G,k,1)).resize((W*3,H*3),0),(i%3*(W*3+6),i//3*(H*3+6)))
    S_.save('geants.png')
