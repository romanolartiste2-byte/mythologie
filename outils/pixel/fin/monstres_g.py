"""monstres caches grecs"""
from monstres_n import *
def serpents(s,cx,cy,n,r0,l,f,k=.5,ra=('verre','mousse'),a0=-178,a1=-2):
    for i in range(n):
        u=math.radians(a0+(a1-a0)*i/(n-1));L=l+7*(i%3);d=.16*S(f,i*1.7);sx=-1 if i<n/2 else 1
        p=[(cx+r0*math.cos(u),cy+r0*math.sin(u)),(cx+(r0+L*.35)*math.cos(u+.25+d),cy+(r0+L*.35)*math.sin(u+.25+d)),(cx+(r0+L*.75)*math.cos(u-.12-d),cy+(r0+L*.75)*.92*math.sin(u-.12-d))];corps(s,p,4.8*k*2,3.6*k*2,ra[i%len(ra)],'peste',sx,n=60);tete(s,p[2][0]+sx*2,p[2][1],k,sx,ra[i%len(ra)],0,.6,None,'braise','lin',dents=k>.6)
def torche(s,x,y,f,h=30,k=1): s.forme([(x-2.4*k,y),(x+2.4*k,y),(x+1.6*k,y+h),(x-1.6*k,y+h)],'brun',2,lisse=False,amb=2.6);s.forme([(x-4*k,y-3*k),(x+4*k,y-3*k),(x+3*k,y+2*k),(x-3*k,y+2*k)],'bronze',2,lisse=False);flammes(s,x-5*k,x+5*k,y-2*k,18*k,f,4,int(x))
def lad_f(f): s=ciel('braise',4.2,1.1,70);disque(s,24,60,14,'braise',6);mer(s,64,f);sol(s,80,'mousse',2.6);return s
def lad(f,h=0):
    s=Toile(W,H);b=1.2*S(f)
    s.meche((C+2,101),(C-6,60),(C+2,20),24,15,'bois',3.6,1,False);[s.meche((C,40),(C+q*24,30),(C+q*46,34),9,3,'bois',3.4) for q in(-1,1)];g=rr(12)
    for x,y,r in((C-44,18,19),(C+44,18,19),(C-20,8,20),(C+20,8,20),(C,16,21)): m=(((xx-x)/(r*1.25))**2+((yy-y)/(r*.8))**2<1);s.pose(m,'mousse',s.vol(m,12,amb=1.8,grain=.6),1);[s.meche((x+(a-.5)*r*2,y+(c-.5)*r*1.1),(x+(a-.5)*r*2+2,y+(c-.5)*r+2),(x+(a-.5)*r*2+4,y+(c-.5)*r+5),5,1.4,'mousse',2.6+c*1.4,0) for a,c in g.random((12,2))]
    for x,y in((46,28),(62,14),(78,24),(112,26),(130,12),(146,28),(96,10),(150,14),(40,14)): m=np.hypot(xx-x,yy-y)<4;s.pose(m,'or',s.vol(m,4,amb=2.4),1);s.px([x-1.5],[y-1.5],R['or'][6])
    corps(s,[(30,98),(80,96),(118,88),(104,76),(76,72),(82,60),(112,56),(116,46+b)],8,6,'ecume','peste',1,crete_='bleu',n=220)
    H_=((36,62,-1,.86),(50,42,-1,.7),(24,84,-1,.72),(156,60,1,.86),(144,42,1,.7),(166,84,1,.72))
    for i,(x,y,sx,k) in enumerate(H_): d=2*S(f,i*1.3);corps(s,[(C+sx*8,80-2*i),(C+sx*26,y+20),(x-sx*20,y+8+d),(x-sx*4,y+d)],6*k+1,5*k,'ecume','peste',sx,n=90);tete(s,x+sx*2,y+d,k,sx,'ecume',0,.1 if h else .5+.3*S(f,i),None,'braise','lin','bleu',ferme=h)
    tete(s,108,44+b,1.35,-1,'ecume',.05,.2 if h else .75+.2*S(f,1),'bronze','braise','lin','bleu',ferme=h);return s
def tit_f(f): s=ciel('suie',2.8,1.,70,(C,60),100,2.4);crete(s,62,22,'noir',2.4,71,9);sol(s,82,'noir',2.8);return s
def vautour(s,x,y,sx,f,h,k=1.):
    d=1.6*S(f,sx);v=6*S(f,x)
    for j in range(6): u=math.radians(-100+16*j+v);s.meche((x-sx*4,y+12),(x-sx*4-sx*math.cos(u)*18*k,y+12+math.sin(u)*18*k-4),(x-sx*4-sx*math.cos(u)*38*k,y+12+math.sin(u)*36*k),9,1.6,'noir',3.4-.15*j)
    s.forme([(x-12*k,y+14),(x+2*k,y+6),(x+12*k,y+14),(x+9*k,y+30),(x-8*k,y+32)],'noir',9,amb=2.6);[s.meche((x-9*k+4*i,y+14),(x-9*k+4.2*i,y+20),(x-8*k+4*i,y+28),6,1.4,'noir',3.6) for i in range(5)];serre(s,x,y+29,.7,sx)
    aigle(s,x+sx*13*k,y-4+d,.86*k,sx,'noir','peste',.5,.4,'braise',nu='chair')
def tit(f,h=0):
    s=Toile(W,H);b=1.2*S(f)
    s.forme([(48,101),(52,72),(70,62+b),(100,62+b),(124,72),(150,78),(170,72),(182,78),(188,101)],'terre',16,amb=2.);s.ligne([(74,72+b),(86,78+b),(100,72+b)],R['terre'][1]);s.ligne([(86,78+b),(88,96)],R['terre'][1])
    s.forme([(100,84),(110,79+b),(119,85),(114,93),(103,92)],'rouge',5,amb=2.);s.forme(capsule((60,74),(66,92),10,8),'terre',8,amb=2.3)
    visage(s,33,62+b,1.24,'terre','lin',h,.15 if h else .5+.15*S(f,2),sourcil='brun',cle='tityos');meches(s,33,86+b,7,15,18,'brun',4,6);[s.meche((33+u*13,36+4*abs(u)+b),(33+u*25,32+8*abs(u)+b),(33+u*28,46+20*abs(u)+b),8,1.6,'brun',2.5) for u in np.linspace(-1,1,10)]
    vautour(s,84,34,1,f,h,1.1);vautour(s,146,40,-1,f,h,1.1)
    for x in(66,170): s.forme(arc(x,86,8,9,0,359,3),'fer',2,lisse=False,amb=2.6)
    return s
def eri_f(f): s=ciel('rouge',2.8,1.,100,(C,40),100,2.4);[s.forme([(x-8,-2),(x+8,-2),(x+8,102),(x-8,102)],'noir',8,lisse=False,amb=1.8) for x in(8,66,126,184)];return s
def eri(f,h=0):
    s=Toile(W,H)
    T_=((40,46,.98,'violet',1),(152,46,.98,'bleu',2),(C,42,1.16,'noir',0))
    for x,y,k,r,i in T_: serpents(s,x,y-6+1.3*S(f,i*2),7,14*k,24*k,f+i,.4*k)
    for x,y,k,r,i in T_:
        b=1.3*S(f,i*2);ailes(s,x,y+20+b,('aile','noir','aile'),34*k,.2,-50+4*S(f,i),17,n=6);0
        buste(s,x,y+b,r,28*k,.3);minois(s,x,y+b,k,v=fiche(f'erinye{i}'),p='chair',iris='braise',lev='rouge',dur=1.3,ferme=h);frange(s,x,y+b+1,'noir') if k>1 else frange(s,x,y+b+2,'noir');[s.meche((x+q*(3+3*j),y-20*k+b),(x+q*(13+2*j),y-14*k+3*j+b),(x+q*(15+j),y+2+5*j+b),6*k,1.6,'noir',2.4) for q in(-1,1) for j in range(4)]
        [s.ligne([(x+q*7*k,y+3+b),(x+q*8*k,y+11+b)],R['rouge'][3]) for q in(-1,1)];s.forme([(x-20*k,y+42+b),(x+20*k,y+42+b),(x+21*k,y+46+b),(x-21*k,y+46+b)],'or',2,lisse=False,amb=2.2)
    return s
def eri_d(s,f):
    for x in(70,122): torche(s,x,64,f,40);halo(s,x,54,36,36,(255,140,50),.5);poing(s,x,86,.66,1 if x<C else -1,'chair')
def oto_f(f): s=ciel('bleu',5.4,2.,80);[s.pose(((xx-x-2*S(f,x))/l)**2+((yy-y)/5)**2<1,'lin',4.4+(yy<y)+BB,0) for x,y,l in((20,56,26),(172,50,24),(C,64,30))];crete(s,86,8,'mousse',2.6,73);return s
def oto(f,h=0):
    s=Toile(W,H)
    for x,sx,r,ch in((50,-1,'rouge','brun'),(142,1,'verre','or')):
        b=1.4*S(f,sx);cx=x
        s.forme([(x-46,30+b),(x-26,16+b),(x-12,4+b),(x-2,-6+b),(x+10,8+b),(x+24,14+b),(x+45,30+b),(x+30,36+b),(x-30,36+b)],'pierre',14,lisse=False,amb=2.5,grain=.5);s.forme([(x-14,7+b),(x-2,-7+b),(x+11,10+b),(x+4,8+b),(x,13+b),(x-6,8+b)],'lin',5,lisse=False,cont=0,amb=3.2);[s.meche((x+q,32+b),(x+q,28+b),(x+q+.5,23+b),6,1,'mousse',2.8) for q in range(-34,36,9)]
        for q in(-1,1): s.forme(capsule((x+q*24,86),(x+q*32,62+b),8,6.6),'chair',6,amb=2.3);s.forme(capsule((x+q*32,62+b),(x+q*28,40+b),6.6,5.4),'chair',6,amb=2.5);poing(s,x+q*27,36+b,.74,-q,'chair')
        cheveux(s,x,60+b*.6,ch,20,6,12,6);buste(s,x,58+b*.6,r,27,.2);minois(s,x,60+b*.6,1.,v=fiche('otus' if sx<0 else 'ephialtes'),p='chair',iris='bleu' if sx<0 else 'verre',so=ch,ferme=h,dur=.8,masc=1,lev='terre');frange(s,x,61+b*.6,ch)
        s.meche((x-19,48+b*.6),(x-22,54+b*.6),(x-19,60+b*.6),3,1.6,'glace',5) if (f+sx)%4<2 else 0
    return s
def oto_d(s,f): crete(s,97,5,'mousse',3.4,74,16);[s.forme(q,'lin',2,lisse=False,amb=3) for q in([(91,91),(101,91),(101,97),(91,97)],)];s.forme([(89,91),(96,87),(103,91)],'terre',2,lisse=False)
def med_f(f): s=ciel('nuit',2.4,1.,100,(C,40),90,2.6);halo(s,C,44,90,70,(80,220,120),.5);[s.forme([(x-9,-2),(x+9,-2),(x+9,102),(x-9,102)],'marbre',8,lisse=False,amb=1.1) for x in(12,180)];return s
def med(f,h=0):
    s=Toile(W,H);b=1.2*S(f);ailes(s,C,66+b,('or','bronze','or'),76,-.3,-40+3*S(f),15,n=7);serpents(s,C,34+b,13,17,40,f,.66)
    buste(s,C,42+b,'bronze',40,.1);[s.forme(arc(C-32+9*i+4.5*(j%2),84+6*j+b,5.4,6,5,175,4),'or',2,lisse=False,amb=2.4-.2*j) for j in range(3) for i in range(8)]
    for q in(-1,1):
        for j in range(6): s.meche((C+q*(5+3*j),15+1.6*j+b),(C+q*(22+3*j),26+5*j+b),(C+q*(22+2.4*j+S(f,j)),64+2*j+b),8,2,'noir',2.9-.1*j)
    minois(s,C,42+b,1.3,v=fiche('medusa'),p='chair',iris='or',lev='rouge',so='noir',dur=.5,ferme=h);[s.meche((C+q*.5,14+b),(C+q*(14+j),14+3*j+b),(C+q*(20-j),38+7*j+b),8-j,2,'noir',3.2-.3*j) for j in(1,0) for q in(-1,1)]
    for i,(q,P,k) in enumerate(((-1,[(-13,18),(-20,10),(-28,14),(-33,6)],.62),(1,[(13,18),(20,10),(28,14),(33,6)],.62),(-1,[(-19,32),(-27,26),(-34,32),(-41,24)],.6),(1,[(19,32),(27,26),(34,32),(41,24)],.6),(-1,[(-21,50),(-29,44),(-34,51),(-42,46)],.6),(1,[(21,50),(29,44),(34,51),(42,46)],.6),(-1,[(-5,15),(-10,6),(-16,6),(-21,-3)],.56),(1,[(5,15),(10,6),(16,6),(21,-3)],.56))): w=2*S(f,i*1.3);r=('verre','mousse')[(i//2+(q>0))%2];Q=[(C+a,d+4+b+(w if t==3 else w*.5 if t==2 else 0)) for t,(a,d) in enumerate(P)];corps(s,Q,3.9,3.1,r,'peste',q,n=70);tete(s,Q[3][0]+q*2,Q[3][1]-1,k,q,r,-.1,.3+.2*S(f,i),None,'or','lin')
    if not h: [halo(s,C+q*8.3,41+b,11,7,(255,240,130),.42+.25*S(f)) for q in(-1,1)]
    return s
def cent_f(f): s=ciel('suie',2.,1.,100,(C,90),120,2.8);[s.forme([(x-3,56),(x+3,56),(x+3,102),(x-3,102)],'bronze',3,lisse=False,amb=1.6) for x in range(4,192,14)];s.forme([(0,60),(192,60),(192,65),(0,65)],'bronze',3,lisse=False,amb=1.9);return s
def cent(f,h=0):
    s=Toile(W,H);g=rr(21)
    for c,(cx,r,ch) in enumerate(((36,'terre','noir'),(156,'cuir','brun'),(C,'hale','suie'))):
        b=1.3*S(f,c*2);y0=50 if c<2 else 46;K=.92 if c<2 else 1.1
        for i in range(9): q=-1 if i%2 else 1;u=math.radians(12+ (i//2)*21);x=cx+q*(20+31*math.cos(u))*K;y=y0+16-42*math.sin(u)*K+2.4*S(f,i+c);s.meche((cx+q*16,y0+24+b),(cx+q*30*K,y0+14),(x,y),9*K,6*K,r,2.4,1,False);roc(s,x,y-8*K,7.6*K,'pierre',.7,i+c*9) if i%3!=1 else 0;poing(s,x,y,.56*K,-q,r)
        epaules(s,cx,y0+28+b,34*K,r,0,40)
        for j,(a,d,k) in enumerate(((-20,-10,.4),(20,-10,.4),(-11,-22,.4),(11,-22,.4),(0,-29,.42),(-23,6,.44),(23,6,.44),(-14,-7,.46),(14,-7,.46),(0,-15,.5))): visage(s,cx+a*K,y0+d*K+b+.8*S(f,j),k*K,r,'braise',h,.4,ton=-.5+.05*j,sourcil=ch,cle=f'cent{(c+j)%3}')
        [s.meche((cx+u*9*K,y0-11*K+4*abs(u)+b),(cx+u*17*K,y0-13*K+7*abs(u)+b),(cx+u*18*K,y0+4+12*abs(u)+b),6*K,1.6,ch,2.6) for u in np.linspace(-1,1,8)];visage(s,cx,y0+6+b,.78*K,r,'braise',h,.2 if h else .6+.2*S(f,c),ton=.3,sourcil=ch,cle=f'cent{c}');meches(s,cx,y0+21*K+b,7,9*K,16*K,ch,3+c,4.4*K)
    return s
def tha_f(f): s=ciel('violet',3.4,1.,100,(C,40),90,2.4);etoiles(s,40,50);[s.forme([(x-10,20),(x+10,20),(x+10,102),(x-10,102)],'noir',9,lisse=False,amb=1.8) for x in(18,174)];s.forme([(0,10),(192,10),(192,22),(0,22)],'noir',5,lisse=False,amb=2);return s
def tha(f,h=0):
    s=Toile(W,H);b=1.2*S(f);ailes(s,C,60+b,('noir','aile','noir'),86,.5,-66+4*S(f,.6),13,n=8);cheveux(s,C,38+b,'noir',34,7);buste(s,C,38+b,'noir',38,.7)
    s.forme([(C-34,84+b),(C-20,68+b),(C+4,64+b),(C+24,70+b),(C+4,78+b),(C-12,102),(C-38,102)],'violet',9,amb=2.);m=np.hypot(xx-C-20,yy-69-b)<4;s.pose(m,'fer',s.vol(m,4,amb=2.4),1)
    minois(s,C,38+b,1.24,v=fiche('thanatos'),p='chair',iris='violet',lev='terre',so='noir',ferme=h,masc=1);frange(s,C,38+b,'noir');[s.forme([(C+q*(4+5*i),15+2.4*i+b),(C+q*(9+5*i),12+2*i+b),(C+q*(10+5*i),17+2.6*i+b)],'rouge',2,amb=3) for q in(-1,1) for i in range(3)]
    s.forme([(141,8+b),(145,3+b),(149,8+b),(148,74+b),(142,74+b)],'fer',3,lisse=False,amb=2.8);s.ligne([(145,8+b),(145,72+b)],R['fer'][3]);s.forme([(134,74+b),(156,74+b),(156,78+b),(134,78+b)],'or',2,lisse=False,amb=2.4);s.forme([(143,78+b),(147,78+b),(147,94+b),(143,94+b)],'cuir',2,lisse=False);poing(s,145,86+b,.92,-1,'chair');return s
def brume_v(s,f): brume(s,f,'violet',92)
def min_f(f):
    s=ciel('suie',2.4,1.,100,(C,40),100,2.4)
    for y in range(4,104,12):
        for i in range(-1,14): x=i*16+(y//12%2)*8;q=min(1,abs(x-C)/80);s.forme([(x-7,y-5),(x+7,y-5),(x+7,y+5),(x-7,y+5)],'pierre',4,lisse=False,amb=1.1+.7*q)
    s.forme([(66,102),(66,30),(80,16),(112,16),(126,30),(126,102)],'noir',8,lisse=False,amb=.8,force=1);[torche(s,x,40,f,18) for x in(24,168)];[halo(s,x,34,46,50,(255,140,50),.65) for x in(24,168)];return s
def mino(f,h=0):
    s=Toile(W,H);b=1.4*S(f);epaules(s,C,58+b,62,'cuir',.1);s.ligne([(C,66+b),(C,98)],R['cuir'][1]);[s.ligne([(C+q*4,82+b),(C+q*16,85+b),(C+q*30,80+b)],R['cuir'][1]) for q in(-1,1)]
    for i in range(12): u=i/11*2-1;s.meche((C+u*18,30+b),(C+u*34,46+6*(1-abs(u))+b),(C+u*30,62+16*(1-abs(u))+b),10,2,'suie',2.3)
    taureau(s,C,38+b,1.72,'suie','braise',.4);m=np.hypot(xx-C,(yy-80-b))<5;s.pose(m&(np.hypot(xx-C,yy-79-b)>2.6)&(yy>76+b),'or',4+BB,1)
    if not h: [s.meche((C+q*7,69+b),(C+q*(14+2*S(f)),72+b),(C+q*(22+3*S(f,1)),70+b-2),5,1,'lin',4+S(f),0) for q in(-1,1)] if f%4<2 else 0
    for q in(-1,1): poing(s,C+q*58,86+b,1.3,-q,'cuir',.2)
    return s
def talo_f(f): s=ciel('ecume',5.4,2.,60);[s.pose(((xx-x-2*S(f,x))/l)**2+((yy-y)/5)**2<1,'lin',5+BB,0) for x,y,l in((26,16,24),(160,10,30))];mer(s,56,f,ton=3);s.forme([(-4,102),(-4,60),(20,56),(34,64),(48,74),(60,102)],'peste',12,lisse=False,amb=2.);s.forme([(196,102),(196,66),(172,62),(152,76),(138,102)],'peste',12,lisse=False,amb=1.8);return s
def tal(f,h=0):
    s=Toile(W,H);b=1.*round(S(f));epaules(s,C,58+b,58,'bronze',.2);[s.forme(arc(C+q*18,76+b,18,14,0,359,14),'bronze',9,amb=2.6) for q in(-1,1)];s.forme([(C-12,46+b),(C+12,46+b),(C+14,64+b),(C-14,64+b)],'bronze',7,amb=1.6)
    visage(s,C,32+b,1.26,'bronze','ecume',h,0,larg=.96,sourcil='bronze');s.forme([(C-22,24+b),(C-20,8+b),(C,-1+b),(C+20,8+b),(C+22,24+b),(C+12,17+b),(C,15+b),(C-12,17+b)],'bronze',9,amb=2.7);s.forme([(C-3,-6+b),(C+3,-6+b),(C+3,16+b),(C-3,16+b)],'rouge',3,lisse=False,amb=2.6)
    g=[(C+7,50+b),(C+9,58+b),(C+6,66+b),(C+10,76+b),(C+8,88+b),(C+12,100)];s.ligne(g,R['rouge'][2]);s.ligne([(x+1,y) for x,y in g],R['braise'][4+(f%4>1)]);halo(s,C+9,74+b,12,34,(255,150,60),.6+.2*S(f))
    for x,y in((52,66),(60,60),(132,60),(140,66),(C-26,90),(C+26,90),(C-4,94),(C-22,14),(C+22,14)): s.px([x,x+1],[y+b,y+b],R['bronze'][6]);s.px([x,x+1],[y+1+b,y+1+b],R['bronze'][1])
    s.forme(capsule((C+52,70+b),(C+66,44+b),10,8),'bronze',8,amb=2.2);roc(s,C+64,20+b,19,'pierre',.8,5);poing(s,C+64,38+b,1.2,-1,'bronze',.3);s.forme(capsule((C-52,72+b),(C-60,92),10,8),'bronze',8,amb=2.4);poing(s,C-60,90+b,1.1,1,'bronze',.3);return s
def talo_d(s,f): navire(s,30,52,.5,'rouge',S(f,1))
def har_f(f): s=ciel('mer',5,1.6,64);[s.pose(((xx-x-3*S(f,x))/l)**2+((yy-y)/7)**2<1,'nuit',3+(yy<y)+BB,0) for x,y,l in((30,10,44),(C,16,40),(164,8,42))];mer(s,66,f);s.forme([(6,102),(18,84),(60,80),(C,86),(134,80),(174,84),(188,102)],'pierre',10,lisse=False,amb=2.2,grain=.4);return s
def har(f,h=0):
    s=Toile(W,H)
    for x,r,ch,iris,i in((50,'fourrure','noir','or',0),(142,'aile','roux','verre',2)):
        b=2.2*S(f,i);v=9*S(f,i+.7);ailes(s,x,54+b,(r,'brun' if i==0 else 'violet',r),52,.5,-62+v,14,n=7);[s.meche((x+3*q,84+b),(x+7*q,92+b),(x+10*q,100+b),7,2,r,2.6) for q in range(-2,3)]
        s.forme([(x-17,54+b),(x,48+b),(x+17,54+b),(x+15,76+b),(x+5,88+b),(x-5,88+b),(x-15,76+b)],r,11,amb=2.1);[s.meche((x-12+6*j,56+7*k+b),(x-13+6.4*j,61+7*k+b),(x-12+6*j,67+7*k+b),6.4,1.4,r,3-.1*k) for k in range(4) for j in range(5)]
        [serre(s,x+q*10,82+b,.86,q) for q in(-1,1)];cheveux(s,x,32+b,ch,38,6,13,6);minois(s,x,32+b,1.02,v=fiche('harpie'+str(i//2)),p='chair',iris='or' if i==0 else 'verre',lev='rouge',so='noir' if i==0 else 'roux',dur=.6,ferme=h);frange(s,x,32+b,ch)
    return s
def har_d(s,f):
    s.forme([(84,93),(108,93),(104,99),(88,99)],'or',4,lisse=False,amb=2.4);[s.pose(np.hypot(xx-x,yy-y)<3,r,3.6+BB,1) for x,y,r in((90,91,'rouge'),(96,89,'verre'),(102,91,'peste'))];[s.meche((x+3*S(f,x),20+(y+f*5)%60),(x+2,23+(y+f*5)%60),(x+5+3*S(f,x),27+(y+f*5)%60),4,1,'fourrure',3.6) for x,y in((96,4),(16,30),(182,12),(100,44))]
def boa_f(f): s=ciel('or',5,1.8,60);crete(s,60,18,'mousse',2.2,77,8);sol(s,76,'terre',2.8);[(s.meche((x,92),(x+q*4,80),(x+q*14,70),4,2,'brun',2.8),[s.meche((x+q*5+3*i,78-2*i),(x+q*8+5*i,78),(x+q*9+6*i,83),6,2,'mousse',3) for i in(-1,0,1)]) for x,q in((14,1),(34,-1),(162,1),(182,-1))];return s
def boa(f,h=0):
    s=Toile(W,H);b=1.3*S(f);r='suie';g=rr(6)
    for j in range(4):
        for i in range(17): u=i/8-1;x=C+u*(56-8*j);y=40+j*9-26*(1-u*u)**.5+b;s.meche((x,y+4),(x+u*5,y-4),(x+u*12+g.normal(0,2),y-13-4*g.random()+4*j),9,1.,r,1.9+.35*j)
    s.forme([(C-52,60+b),(C-40,36+b),(C,24+b),(C+40,36+b),(C+52,60+b),(C+46,102),(C-46,102)],r,20,amb=1.7)
    for i in range(24): u=(i%12)/5.5-1;s.meche((C+u*42,46+(i//12)*16+b),(C+u*47,54+(i//12)*16+b),(C+u*48,64+(i//12)*16+b),9,1.4,r,2.5)
    for q in(-1,1): s.forme([(C+q*14,30+b),(C+q*30,10+b),(C+q*36,24+b),(C+q*28,40+b)],r,5,lisse=False,amb=2.6);s.forme([(C+q*20,29+b),(C+q*29,16+b),(C+q*31,26+b),(C+q*26,34+b)],'aile',3,lisse=False,cont=0,amb=2)
    s.forme([(C-26,38+b),(C-14,22+b),(C+14,22+b),(C+26,38+b),(C+24,58+b),(C+16,80+b),(C-16,80+b),(C-24,58+b)],r,16,amb=2.3,force=4.5);s.forme([(C-15,80+b),(C+15,80+b),(C+11,94+b),(C-11,94+b)],'noir',5,amb=.8,force=1);s.forme([(C-6,86+b),(C+6,86+b),(C+4,92+b),(C-4,92+b)],'rouge',3,amb=2.4)
    s.forme([(C-17,68+b),(C,63+b),(C+17,68+b),(C+16,82+b),(C,86+b),(C-16,82+b)],'aile',7,amb=2.7,force=4.4);[s.pose(((xx-C-q*7)/3.4)**2+((yy-75-b)/4)**2<1,'noir',1.,0) for q in(-1,1)];[s.ligne([(C-9+i,60-5*i+b),(C,58-5*i+b),(C+9-i,60-5*i+b)],R[r][1]) for i in range(3)]
    for q in(-1,1): s.meche((C+q*14,84+b),(C+q*32,86+b),(C+q*31,58+b),10,1.4,'lin',3.4);s.meche((C+q*11,90+b),(C+q*19,90+b),(C+q*20,79+b),6,1,'lin',3.2);oeil(s,C+q*14,44+b,'braise',1.6,h);s.meche((C+q*5,45+b),(C+q*14,38+b),(C+q*24,35+b),6,2,r,3.2)
    if not h: [halo(s,C+q*14,44+b,12,10,(255,120,30),.8) for q in(-1,1)]
    for i in range(7): s.meche((C-9+3*i,30+b),(C-11+3.6*i,20+b),(C-14+4.6*i,10+abs(i-3)+b),6,1.2,r,3)
    return s
def boa_d(s,f): u=f/8;[s.pose(((xx-C-q*(20+16*((u+k)%1)))/(3+5*((u+k)%1)))**2+((yy-76-6*((u+k)%1))/(2+3*((u+k)%1)))**2<BB+.8-((u+k)%1),'braise',4.6,0) for q in(-1,1) for k in(0,.5)]
def ant_f(f): s=ciel('or',5.4,2.6,70);disque(s,36,24,11,'lin');halo(s,36,24,50,40,(255,250,200),.5);crete(s,72,12,'peste',4.4,81,6,1);s.forme([(128,60),(182,60),(182,66),(128,66)],'marbre',3,lisse=False,amb=2.6);s.forme([(126,60),(155,44),(184,60)],'marbre',5,lisse=False,amb=2.8);[s.forme([(x-2.6,66),(x+2.6,66),(x+2.6,84),(x-2.6,84)],'marbre',2.4,lisse=False,amb=2.6) for x in(132,144,166,178)];sol(s,82,'peste',4);return s
def ant(f,h=0):
    s=Toile(W,H);b=1.4*S(f);r='cuir';epaules(s,C-6,60+b,56,r,.2);[s.forme(arc(C-6+q*17,78+b,18,13,0,359,13),r,8,amb=2.6) for q in(-1,1)];s.ligne([(C-6,68+b),(C-6,100)],R[r][1])
    visage(s,C-6,36+b,1.24,r,'or',h,.1 if h else .35+.1*S(f,1),sourcil='noir',cle='antaeus');meches(s,C-6,58+b,9,17,22,'noir',6,5.6,.4);g=rr(3)
    for j in range(3):
        for i in range(11): u=i/5-1;m=np.hypot(xx-(C-6+u*(23-3*j)),yy-(14+j*5+10*u*u+b))<4.4;s.pose(m,'noir',s.vol(m,4,amb=2.4),1)
    for q in(-1,1): y=66+3*S(f,q);s.forme(capsule((C-6+q*50,74+b),(C-6+q*64,84),12,9),r,8,amb=2.3);s.forme(capsule((C-6+q*64,84),(C-6+q*58,y),9,8),r,7,amb=2.5);poing(s,C-6+q*56,y-8,1.36,-q,r,.3);[s.forme([(C-6+q*(50),y+1+3*k),(C-6+q*(66),y+1+3*k),(C-6+q*66,y+3+3*k),(C-6+q*50,y+3+3*k)],'lin',2,lisse=False,amb=2.2) for k in range(2)]
    return s
def ant_d(s,f): from_=rr(5).random((26,3));[s.px([(a*W+3*S(f,k))%W],[100-((c+f/8)%1)*34],R['peste'][5 if c>.5 else 6]) for k,(a,c,d) in enumerate(from_)]
def ket_f(f):
    s=ciel('bleu',5,1.6,60);s.forme([(118,64),(118,28),(196,28),(196,64)],'marbre',9,lisse=False,amb=2.4);[s.forme([(x,22),(x+7,22),(x+7,30),(x,30)],'marbre',3,lisse=False,amb=2.8) for x in range(118,196,12)];[s.ligne([(118,y),(192,y)],R['marbre'][2]) for y in(36,44,52)];s.forme([(148,62),(148,42),(156,36),(164,42),(164,62)],'noir',3,lisse=False,amb=1)
    s.forme([(124,70),(140,60),(196,58),(196,80),(120,80)],'peste',8,lisse=False,amb=2.8);mer(s,72,f);return s
def ket(f,h=0):
    s=Toile(W,H);b=1.5*S(f);r='ecume'
    corps(s,[(150,104),(140,84),(122,82),(108,104)],8,9,r,'peste',-1,crete_='violet',n=120);corps(s,[(20,108),(12,80),(24,52+b),(50,34+b),(66,38+b)],17,12,r,'peste',1,crete_='violet',n=220)
    for i in range(5): u=math.radians(150+26*i+5*S(f));s.meche((50,42+b),(50+20*math.cos(u),42+20*math.sin(u)+b),(50+36*math.cos(u),42+34*math.sin(u)+b),9,1.4,'violet',3-.15*i)
    tete(s,72,40+b,2.15,1,r,.08,.2 if h else .8+.2*S(f,1),None,'braise','lin','violet',ferme=h);s.meche((70,24+b),(74,10+b),(64,2+b),7,1.2,'violet',3.2);[s.meche((62+4*i,58+b),(60+4*i,66+b),(58+5*i,74+b),5,1.2,'violet',2.8) for i in range(4)];return s
def ket_d(s,f):
    x,y=170,58;roc(s,x,84,15,'pierre',.9,4);s.forme([(x-5,y+14),(x-4,y),(x+4,y),(x+5,y+14)],'lin',4,amb=2.6);s.forme(capsule((x,y-5),(x,y-3),3.2,2.8),'chair',3,amb=2.8);[s.meche((x+q*1.4,y-8),(x+q*5,y-5),(x+q*4,y+3),3,1.2,'brun',2.8) for q in(-1,1)];[s.ligne([(x+q*4,y+2),(x+q*12,y-4)],R['chair'][4]) for q in(-1,1)];[s.ligne([(x+q*12,y-4),(x+q*14,y-10)],R['fer'][4]) for q in(-1,1)];mer(s,88,f,ton=2.8);ecume(s,2,62,88,f,8);ecume(s,104,188,88,f,10)
def les_f(f): s=ciel('ecume',4.8,1.4,60);crete(s,54,14,'nuit',3,91);mer(s,58,f);return s
def les(f,h=0):
    s=Toile(W,H)
    for q,r,ch in((-1,'terre','roux'),(1,'hale','noir')):
        b=1.4*S(f,q);cx=C+q*56;epaules(s,cx,56+b,32,r,.1,40)
        for e in(-1,1): s.forme(capsule((cx+e*26,64+b),(cx+e*30,40+b),7,6),r,6,amb=2.3);
        roc(s,cx,6+b,24,'pierre',.8,3+q);[poing(s,cx+e*26,22+b,.86,-e,r,.2) for e in(-1,1)];[s.forme(capsule((cx+e*30,42+b),(cx+e*27,28+b),6,5),r,5,amb=2.4) for e in(-1,1)];visage(s,cx,46+b,.88,r,'braise',h,.2 if h else .6+.2*S(f,q),sourcil=ch,cle='laes'+str((q+1)//2));[s.meche((cx+u*9,29+4*abs(u)+b),(cx+u*17,28+7*abs(u)+b),(cx+u*19,42+12*abs(u)+b),6,1.6,ch,2.6) for u in np.linspace(-1,1,9)];meches(s,cx,62+b,8,12,20,ch,5,5);[s.meche((cx-22+6*i,82+b),(cx-22+6.4*i,88),(cx-22+6.6*i,96),8,1.6,'fourrure',2.8) for i in range(8)]
        s.forme([(C+q*100,102),(C+q*100,78),(C+q*70,80),(C+q*44,84),(C+q*26,92),(C+q*24,102)],'pierre',10,lisse=False,amb=2.4,grain=.5)
    y=18+5.5*(f%8);roc(s,C-10+f*2.4,y*.9,7,'pierre',1,8);return s
def les_d(s,f): mer(s,86,f,ton=2.8,r='mer') if 0 else None;navire(s,C-4,80,.86,'rouge',S(f));navire(s,C+13,93,.7,'lin',S(f,2));ecume(s,70,122,98,f,8)
def chien(s,x,y,k,r,h,f):
    """tete de molosse de face"""
    F=lambda q:[(x+a*k,y+c*k) for a,c in q];G=2 if h else 8+1.6*S(f,1)
    for j in range(3):
        for i in range(11): u=i/5-1;s.meche(*F([(u*17,-8+6*j),(u*25,2+7*j),(u*23,14+8*j)]),9*k,1.6,r,1.9+.3*j-.3*u)
    for q in(-1,1): s.forme(F([(q*9,-16),(q*19,-30),(q*22,-12),(q*17,-2)]),r,5*k,lisse=False,amb=2.6 if q<0 else 2);s.forme(F([(q*13,-15),(q*18,-24),(q*19,-11)]),'aile',3,lisse=False,cont=0,amb=1.7)
    s.forme(F([(-9,14),(9,14),(8,20+G),(3,24+G),(-3,24+G),(-8,20+G)]),r,5*k,amb=1.8);s.forme(F([(-7,12),(7,12),(6,19+G),(0,21+G),(-6,19+G)]),'noir',4,amb=.8,force=1);s.forme(F([(-3.6,15),(3.6,15),(3,19+G),(0,20+G),(-3,19+G)]),'rouge',3,amb=2.4)
    s.forme(F([(-17,-8),(-9,-17),(0,-18),(9,-17),(17,-8),(16,2),(9,8),(9,16),(-9,16),(-9,8),(-16,2)]),r,12*k,amb=2.5,force=4.5);s.forme(F([(-6,-4),(6,-4),(10,8),(9,15),(0,13),(-9,15),(-10,8)]),r,7*k,amb=3.1,force=4.2);s.forme(F([(-5,4),(5,4),(3,9),(-3,9)]),'noir',3,amb=1.8)
    for q in(-1,1):
        for u,l in((8,8),(5,4),(2,3)): s.meche(*F([(q*u,13),(q*u,15),(q*u*.96,13+l)]),2.6*k,.7,'lin',4.6);
        s.meche(*F([(q*7,19+G),(q*7,16+G),(q*6.6,12+G)]),2.4*k,.7,'lin',4.4);oeil(s,x+q*8.6*k,y-4.6*k,'braise',1.3*k,h);s.meche(*F([(q*3,-4),(q*8,-9),(q*15,-10)]),4*k,1.4,r,3.4)
def cer_f(f): s=ciel('suie',2.6,1.,100,(C,50),100,2.6);s.forme([(34,102),(34,20),(52,4),(140,4),(158,20),(158,102)],'pierre',10,lisse=False,amb=1.7,grain=.4);s.forme([(46,102),(46,26),(60,14),(132,14),(146,26),(146,102)],'noir',9,lisse=False,amb=.8,force=1);halo(s,C,70,60,60,(200,50,30),.6);[torche(s,x,44,f,20) for x in(18,174)];return s
def cer(f,h=0):
    s=Toile(W,H);b=1.4*S(f);r='suie'
    s.forme([(50,102),(52,70+b),(74,56+b),(118,56+b),(140,70+b),(142,102)],r,20,amb=1.9)
    for i,(x,y,sx,k,g_) in enumerate(((58,42,-1,1.36,.7),(134,42,1,1.36,.7))): loup(s,x,y+1.6*S(f,i*2+1),k,sx,r,.08,.15 if h else g_+.2*S(f,i),'braise',ton=-.1,ferme=h)
    for i in range(9): s.meche((C-24+6*i,58+b),(C-26+6.6*i,70+b),(C-22+5.6*i,86+4*(i%3)+b),10,1.8,r,2.6)
    chien(s,C,42+b,1.25,r,h,f)
    for i,x in enumerate((30,162)): d=2*S(f,i*2);q=1 if i else -1;corps(s,[(C+q*44,100),(x-q*2,92),(x+q*4,80+d),(x-q*2,70+d)],4,3,'verre','peste',q,n=60);tete(s,x-q*1,68+d,.7,q,'verre',-.1,.6,None,'or','lin')
    s.forme([(60,86+b),(132,86+b),(130,93+b),(62,93+b)],'bronze',3,lisse=False,amb=2.4);[s.meche((x,87+b),(x,84+b),(x,79+b),4,1,'fer',3.6) for x in range(66,130,9)];return s
def scy_f(f): s=ciel('nuit',4.8,1.3,56);mer(s,54,f);s.forme([(-4,102),(-4,-4),(44,-4),(54,20),(48,46),(62,66),(58,102)],'pierre',18,lisse=False,amb=2.3,grain=.5);s.forme([(196,102),(196,24),(178,30),(170,54),(176,102)],'pierre',12,lisse=False,amb=1.8,grain=.5);return s
def scy(f,h=0):
    s=Toile(W,H)
    for k in range(6): d=(((xx-136)/(46-7*k))**2+((yy-78)/(20-3*k))**2);a=np.arctan2((yy-78)*2.3,xx-136);s.pose(d<1,'ecume' if k%2==0 else 'mer',np.clip(4.6-.75*k+1.3*(np.sin(a*3-f*math.pi/4+k*1.2)>.3),1,6),1 if k==0 else 0)
    s.pose(((xx-136)/9)**2+((yy-79)/4)**2<1,'noir',1.,0);s.forme([(8,40),(30,30),(46,44),(44,74),(20,80),(6,64)],'noir',9,lisse=False,amb=.8,force=1)
    for i,(x,y,k) in enumerate(((58,14,.86),(78,30,1.),(92,48,1.05),(74,64,.95),(40,18,.7),(52,84,.8))): d=2.4*S(f,i*1.1);corps(s,[(22,58),(30+4*i,44+5*i),(x-24,y+4+d*.5),(x-6,y+d)],7*k,5.4*k,'violet','peste',1,n=100);loup(s,x+2,y+d,.86*k,1,'aile',.1,.1 if h else .7+.25*S(f,i),'braise',ton=.5,poil=0,ferme=h)
    cheveux(s,24,40+S(f),'noir',26,5,10,5);buste(s,24,40+S(f),'ecume',16);minois(s,24,42+S(f),.74,v=fiche('scylla'),p='chair',iris='ecume',dur=.5,ferme=h);frange(s,24,43+S(f),'noir',0,5);return s
GR={'ladon':(lad_f,lad,rien),'tityos':(tit_f,tit,rien),'erinyes':(eri_f,eri,eri_d),'otus-ephialtes':(oto_f,oto,oto_d),'medusa':(med_f,med,rien),'hundred-handers':(cent_f,cent,lambda s,f:braises(s,20,f)),'thanatos':(tha_f,tha,brume_v),'minotaur':(min_f,mino,rien),'talos':(talo_f,tal,talo_d),'harpies':(har_f,har,har_d),'calydonian-boar':(boa_f,boa,boa_d),'antaeus':(ant_f,ant,ant_d),'trojan-sea-monster':(ket_f,ket,ket_d),'laestrygonians':(les_f,les,les_d),'cerberus':(cer_f,cer,lambda s,f:braises(s,16,f)),'scylla-charybdis':(scy_f,scy,lambda s,f:navire(s,112,68,.8,'rouge',1.6*S(f)))}
if __name__=='__main__':
    import sys;A={**N,**GR};planche({k:A[k] for k in sys.argv[2:]} if len(sys.argv)>2 else A,sys.argv[1],2,4)
