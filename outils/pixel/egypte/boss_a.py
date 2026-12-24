"""Sekhmet, Seth, Maga"""
from boss_base import *
# ---- SEKHMET : l'Oeil en colere, champs inondes de biere rouge
def sek_f(f):
    s=ciel('carn',5.6,1.2,74,None);halo(s,C,40,110,70,(255,120,40),.5)
    for x0,x1,h in((-6,30,30),(162,198,30)):
        s.forme([(x0,78),(x0+4,h),(x1-4,h),(x1,78)],'sang',14,lisse=False,amb=1.9,force=2.6);s.forme([(x0+1,h-4),(x1-1,h-4),(x1-3,h),(x0+3,h)],'sang',3,lisse=False,amb=2.6)
        for q in(0,1): x=x0+10+q*16;s.ligne([(x,h),(x,h-20)],R['sang'][1]);s.forme([(x,h-20),(x+7+S(f,x),h-18),(x+6+S(f,x),h-14),(x,h-13)],'carn',2,lisse=False,amb=2.4)
        signes(s,(x0+x1)/2-6,h+7,72,('ra','oeil','vip','roseau'),R['sang'][5]);signes(s,(x0+x1)/2+6,h+7,72,('ankh','plume','eau','djed'),R['sang'][5])
    m=rampe_eau(s,76,f,'sang',2.6);q=m&(np.abs(xx-C)<30+(yy-76)*1.2)&(np.sin(yy*2.1+np.sin(xx*.3+f*math.pi/4))>.2);s.pose(q,'carn',4.4+BB,0);return s
def lionne(s,cx,cy,k,h=0,g=1.,r='fauve',f=1):
    """tete de lionne de face : oreilles rondes, pas de criniere, larmiers noirs, menton blanc"""
    F=lambda P:[(cx+a*k,cy+b*k) for a,b in P];M=lambda q,P:F([(q*a,b) for a,b in P]);G=13*g;h=fermes(h)
    for q in(-1,1): # oreilles rondes, revers noir
        s.forme(M(q,[(10,-17),(12,-25),(18,-29),(24,-26),(25.4,-19),(22,-13),(15,-11)]),r,5*k,amb=2.5+(q<0)*.3);s.forme(M(q,[(13.4,-17),(15,-23),(18.6,-25.4),(22,-23),(22.6,-18.6),(19.6,-14.6)]),'aile',4*k,cont=0,amb=1.5);[s.meche(*M(q,[(13+i*1.4,-14+i*.4),(15+i*1.7,-19+i),(15.4+i*2.1,-23.4+i*1.7)]),2.4*k,.7,r,4.4,0) for i in range(3)]
    for q in(-1,1): # collerette courte des joues
        for j in range(2):
            for i in range(8): u=math.radians(-26+15*i);a=18.4-2.4*j;s.meche((cx+q*a*math.cos(u)*k,cy+(1+a*math.sin(u))*k),(cx+q*(a+5)*math.cos(u+.16)*k,cy+(2+(a+5)*math.sin(u+.16))*k),(cx+q*(a+6.6)*math.cos(u+.36)*k,cy+(3+(a+7.6)*math.sin(u+.36))*k),6*k,1,r,2.3+.5*j+(q<0)*.3)
    # machoire ouverte
    if g>.05:
        s.forme(F([(-12,12),(12,12),(10.6,19+G),(6,24+G),(0,25.4+G),(-6,24+G),(-10.6,19+G)]),r,7*k,amb=2.);s.forme(F([(-6.6,20+G),(0,18.6+G),(6.6,20+G),(4,24+G),(-4,24+G)]),'lin',4*k,cont=0,amb=2.4)
        s.forme(F([(-9.4,12),(9.4,12),(8.6,17+G),(4.4,20.4+G),(-4.4,20.4+G),(-8.6,17+G)]),'noir',4*k,amb=.8,force=1);s.forme(F([(-8,14),(8,14),(7,19),(-7,19)]),'sang',4*k,cont=0,amb=2)
        s.forme(F([(-4.8,19+G*.2),(0,17.6+G*.2),(4.8,19+G*.2),(4.4,18+G),(0,20+G),(-4.4,18+G)]),'babou',4*k,cont=0,amb=2.3);s.ligne(F([(0,19+G*.3),(0,17.6+G)]),R['babou'][2])
        for q in(-1,1): s.meche(*M(q,[(6.4,18+G),(6.7,13+G),(6.1,9+G)]),3.2*k,.8,'lin',4.4)
        for a in(-3.3,-1.1,1.1,3.3): s.meche(*F([(a,19+G),(a,17+G),(a,16+G)]),1.9*k,1,'lin',4.6,0)
        for q in(-1,1): s.meche(*M(q,[(6.6,13),(7.2,20),(6.4,27)]),4.*k,.8,'lin',4.8)
        for a in(-3.3,-1.1,1.1,3.3): s.meche(*F([(a,14),(a,16.4),(a,18)]),1.9*k,1,'lin',4.8,0)
    s.forme(F([(-13,-18),(-6,-21.6),(0,-22.4),(6,-21.6),(13,-18),(18,-9),(19,1),(15.4,9),(9,14),(-9,14),(-15.4,9),(-19,1),(-18,-9)]),r,13*k,amb=2.3,force=4.4)
    for i in range(6): s.meche(*F([(-6.2+2.5*i,-16),(-7.5+3*i,-20),(-8+3.2*i,-23+abs(i-2.5)*.6)]),3.6*k,1,r,3.1,0)
    for q in(-1,1):
        s.forme(M(q,[(8,2),(15.4,-1),(16.6,3),(12,9),(8,8)]),r,4*k,cont=0,amb=3+(q<0)*.4) # pommette
        s.forme(M(q,[(3.6,-7),(9,-10.4),(16,-10),(14.6,-4),(9.4,-1),(5.4,-1)]),'lin',3*k,cont=0,amb=2.6+(q<0)*.6)
        x,y=cx+q*9.4*k,cy-5.2*k;E_=M(q,[(4.2,-1.6),(5.4,-6.2),(9.4,-9.2),(14.6,-8.8),(16.4,-9.8),(14.2,-4.6),(9.6,-2.2),(6,-1.4)])
        if h: s.ligne(M(q,[(4.4,-2),(9,-3.4),(15.6,-8)]),R['noir'][0],3)
        else:
            s.forme(E_,'noir',3,cont=0,amb=.8,force=1);m=s.masque(M(q,[(5.8,-3.4),(6.8,-6.4),(9.8,-8),(13.6,-7.4),(12.4,-4.4),(9.4,-3)]));s.pose(m,'or',4.2+1.6*(yy>y)+BB*.6,0);s.pose(m&(np.hypot((xx-x),(yy-y))<1.25*k),'noir',1.,0);s.px([x-1.6*k],[y-1.6*k],R['lin'][6])
        s.meche(*M(q,[(5.4,-2.4),(6.6,3),(9.4,9)]),2.*k,1.2,'noir',1.3,0) # larmier
        s.meche(*M(q,[(2.4,-7.6),(8,-12.8),(16.4,-12.6)]),4.6*k,1.6,r,3.9+(q<0)*.4)
    s.forme(F([(-4.4,-16),(4.4,-16),(5.4,-6),(6.6,4),(-6.6,4),(-5.4,-6)]),r,6*k,cont=0,amb=3.1,force=3.4)
    for q in(-1,1): s.ligne(M(q,[(3.8,-7),(4.6,-1),(5.6,3)]),R[r][2]);[s.ligne(M(q,[(2+i*1.5,-13.4+i*1.4),(5+i*1.6,-14.6+i*1.6)]),R[r][2]) for i in range(2)]
    for q in(-1,1):
        s.forme(M(q,[(0,7),(5,5),(10.6,7),(12.4,12),(9.6,17),(4,17.6),(.4,14.6)]),'fauve',5*k,amb=3.4+(q<0)*.3,force=3.4);s.forme(M(q,[(1.6,12.4),(8,12),(11,13),(8.4,16.6),(3.6,16.8)]),'lin',4*k,cont=0,amb=2.5)
        for j in range(3): s.px([cx+q*(4.6+2*i)*k for i in range(3)],[cy+(8.6+2*j+.3*i)*k for i in range(3)],R[r][1])
        for j in range(3): s.ligne(M(q,[(10,9+2*j),(17,8+3*j),(25,9+4.4*j)]),R['lin'][5 if q<0 else 4],1)
    s.forme(F([(-6.4,2.6),(-3,1.4),(3,1.4),(6.4,2.6),(4.4,6.4),(1,9),(-1,9),(-4.4,6.4)]),'babou',3*k,amb=1.9);s.px(*zip(*F([(-3.4,5.2),(2.8,5.2)])),R['noir'][0]);s.ligne(F([(0,9),(0,14)]),R['noir'][0]);s.ligne(F([(-3,3),(1,2.6)]),R['babou'][6])
def main(s,x,y,k,q,r,ton=0): poing(s,x,y,k,q,r,ton)
def sek(f,h=0):
    s=Toile(W,H);b=1.1*S(f)
    # les fleches de Sekhmet, en eventail
    for i in range(7):
        u=math.radians(-90+(i-3)*24);dx,dy=math.cos(u),math.sin(u);r0,r1=24,82-(abs(i-3)%2)*6
        if i==3: continue
        P=lambda r,t:(C+dx*r-dy*t,52+b+dy*r+dx*t);s.forme([P(r0,-.9),P(r1-8,-.9),P(r1-8,.9),P(r0,.9)],'pap',1.5,lisse=False,amb=2.8);s.forme([P(r1-9,-3.4),P(r1-6,-1.2),P(r1,0),P(r1-6,1.2),P(r1-9,3.4),P(r1-8,0)],'silex',2,lisse=False,amb=3.4);[s.meche(P(r1-14,q*.6),P(r1-18,q*3),P(r1-24,q*3.4),3,1,'carn',3.2) for q in(-1,1)]
    # perruque arriere
    for q in(-1,1): mi(s,q,C,[(8,14+b),(22,18+b),(29,34+b),(31,60+b),(30,82+b),(12,82+b)],'lapis',8,amb=1.7+(q<0)*.4)
    # epaules et robe
    s.forme([(40,103),(44,86+b),(54,76+b),(76,70+b),(116,70+b),(138,76+b),(148,86+b),(152,103)],'cuivre',14,amb=2,force=4.2)
    s.forme([(66,103),(70,90+b),(122,90+b),(126,103)],'carn',12,lisse=False,amb=2.);[s.forme([(C+q*14,72+b),(C+q*24,73+b),(C+q*25,92+b),(C+q*16,92+b)],'carn',5,lisse=False,amb=2.3) for q in(-1,1)]
    for q in(-1,1): m=np.hypot(xx-C-q*20,yy-93-b)<5;s.pose(m,'or',3+1.4*(np.cos(np.arctan2(yy-93-b,xx-C-q*20)*8)>.1),1);rond(s,C+q*20,93+b,1.8,1.8,'lapis')
    collier(s,C,66+b,40,25,('or','carn','lapis','turq','carn','or'))
    for q in(-1,1):
        bandes_perruque(s,q,C,[(17,30+b),(25,32+b),(29,50+b),(29,84+b),(17,86+b),(17,62+b)],'lapis','or',ray=6);mi(s,q,C,[(16.4,84+b),(29.4,82+b),(29.4,86.4+b),(16.4,88.4+b)],'or',3,lisse=False,amb=2.6)
    s.forme([(70,30+b),(74,16+b),(86,9+b),(C,8+b),(106,9+b),(118,16+b),(122,30+b),(108,24+b),(C,22+b),(84,24+b)],'lapis',7,amb=2.2)
    soleil(s,C,3+b,18);lionne(s,C,44+b,1.06,h,.12 if h else .8+.12*S(f,1),f=f);uraeus(s,C,19+b,1.05)
    # sceptre de papyrus et bras
    for q in(-1,1): s.forme(capsule((C+q*50,84+b),(C+q*62,98),8,7),'cuivre',7,amb=2.3+(q<0)*.3)
    y=b*1.3;s.forme([(28.6,38+y),(31.4,38+y),(31.4,104),(28.6,104)],'turq',2,lisse=False,amb=2.6);s.forme([(27,40+y),(24,33+y),(20,26+y),(30,22+y),(40,26+y),(36,33+y),(33,40+y)],'turq',6,amb=2.3);[s.meche((30,39+y),(30+i*2.4,33+y),(30+i*3.6,26.4+y+abs(i)*.2),2.2,1,'or' if i%2 else 'turq',3.6,0) for i in range(-2,3)];s.forme([(27,40+y),(33,40+y),(33,43+y),(27,43+y)],'or',2,lisse=False)
    poing(s,30,82+y,.92,1,'cuivre',.4);s.forme([(20.6,88+y),(39,88+y),(38,94+y),(21.6,94+y)],'or',4,lisse=False,amb=2.4)
    # ankh a l'autre main
    s.forme(arc(162,45-y,8.6,11,96,444,3.6,30),'or',2,lisse=False,amb=2.6);s.forme([(159.8,55-y),(164.2,55-y),(165,103),(159,103)],'or',2,lisse=False,amb=2.6);s.forme([(149,57-y),(175,57-y),(176,62-y),(148,62-y)],'or',2.4,lisse=False,amb=2.7);poing(s,162,82-y,.92,-1,'cuivre',.2);s.forme([(153,88-y),(171,88-y),(170,94-y),(154,94-y)],'or',4,lisse=False,amb=2.2);return s
def sek_d(s,f):
    braises(s,30,f,'braise');rampe_eau(s,95,f,'sang',3)
# ---- SETH : tempete sur les dunes rouges
def nuage(s,x,y,l,h,r,t,f,n=7,seed=1):
    g=rr(seed)
    for i in range(n):
        u=i/(n-1)*2-1;X=x+u*l+1.4*S(f,i);ry=h*(1.1-.6*abs(u))*(.8+.4*g.random());rx=l/n*2.1;m=((xx-X)/rx)**2+((yy-y+ry*.3)/ry)**2<1;s.pose(m,r,t+1.9*np.clip(-(yy-y+ry*.3)/ry-.35*(xx-X)/rx,-.6,1)+BB*.9,0)
def set_f(f):
    s=ciel('violet',3.6,1.,84);halo(s,150,70,90,50,(255,90,50),.5)
    if 1: eclair(s,[(150,16),(143,28),(151,33),(139,48),(147,52),(136,72)]);eclair(s,[(143,28),(132,36),(130,46)]);eclair(s,[(22,14),(30,28),(22,34),(31,50),(26,70)])
    nuage(s,40,14,64,16,'nuit',2.4,f,9,3);nuage(s,150,12,60,17,'nuit',2.6,f,8,4);nuage(s,96,4,100,12,'nuit',1.6,f,11,5)
    for y,t,sd,a in((76,3,5,14),(86,2.2,8,10)): crete(s,y,a,'carn',t,sd,7,1)
    for i in range(26): # sable emporte
        a,b,c=rr(40+i).random(3);x=(a*W+f*W/8*(1 if c>.5 else 2))%W;y=60+b*38;s.ligne([(x,y),(x+5+6*c,y-1)],R['sable'][4 if c>.5 else 3])
    return s
def tete_seth(s,x,y,k,sx,h=0,r='noir2',a=0,f=1):
    """animal de Seth : museau long et courbe, oreilles droites a bout carre"""
    F=tourne(x,y,k,sx,a);e=fermes(h)
    for i,(d,t) in enumerate(((5.6,-.7),(0,0))): # oreilles
        s.forme(F([(-9+d,-8),(-13+d,-20),(-17+d*1.2,-36),(-15.6+d*1.2,-38),(-6.6+d*1.2,-39),(-5.4+d*1.2,-37),(-5.6+d,-20),(-3+d,-9)]),r,4*k,lisse=False,amb=2.2+t,force=4.2)
        if i: s.forme(F([(-8.4+d,-11),(-11.4+d,-20),(-14.4+d*1.2,-35),(-8.6+d*1.2,-36),(-7.6+d,-20),(-5+d,-11)]),'carn',3*k,lisse=False,cont=0,amb=1.7,force=3);[s.ligne(F([(-9.6-.8*j,-14-3*j),(-7.4-1.2*j,-20-4*j)]),R['carn'][5]) for j in range(3)]
    G=0 if h else 2.4 # museau etroit et arque, levre retroussee
    s.forme(F([(-8,6),(2,7.4),(9,7.4+G*.4),(16,9.6+G*.8),(22,13.4+G),(27,19+G),(29,23+G*.8),(27,25+G*.8),(23,22.4+G),(17,16.6+G),(9,13+G*.6),(0,12.4),(-7,12)]),r,3.6*k,amb=1.7)
    if G: s.forme(F([(8,6.4),(16,8),(23,12.6),(28.4,19),(28,21.6+G*.5),(22,14.6+G),(15,10.6+G*.7)]),'sang',2*k,cont=0,amb=1.6);[s.meche(*F([(u,v+G+1.4),(u,v+G*.7),(u+.4,v-.6)]),1.7*k,.6,'lin',4.2,0) for u,v in((15,9.8),(18.4,11.8),(21.6,14.4),(24.6,17.6))]
    s.forme(F([(-13,9),(-14,0),(-11,-8),(-4,-12.4),(3,-11.4),(8,-8),(14,-5.6),(21,-2),(27,3.6),(32,11),(34.6,18),(34,21.6),(31,22),(28,17.6),(23,11.6),(17,7.6),(10,6),(4,7),(-1,10),(-7,12)]),r,6*k,amb=2.1,force=4.6)
    [s.meche(*F([(u,v-1),(u+.2,v+1.4),(u-.2,v+w)]),1.8*k,.6,'lin',4.7,0) for u,v,w in((31,21,4.4),(27.4,17.2,2.6),(24,13,2.4),(20.4,9.8,2.4),(16.6,7.6,2.2))]
    s.ligne(F([(29,16.6),(24,10.4),(18,6.2),(11,4.4)]),R[r][5]);s.forme(F([(32,12.6),(34.8,18),(34,21),(31.4,17)]),'noir',2*k,cont=0,amb=2)
    for i in range(4): pli(s,F([(11+4*i,-5.6+i*2.),(10.6+4.2*i,-2+i*2.2),(9.4+4.4*i,1+i*2.4)]),r,.5*k,1)
    # oeil farde
    s.forme(F([(-1.6,-4.6),(3,-7.6),(8.6,-5),(13,-.8),(8,-1),(3,-1.4),(-5,.4),(-9,.4)]),'noir',2,cont=0,amb=.8,force=1)
    if e: s.ligne(F([(-1,-3.4),(4,-3),(9,-3)]),R['or'][4])
    else:
        m=s.masque(F([(0,-4),(3.4,-6.4),(7.8,-4.2),(4,-2.2)]));s.pose(m,'carn',5,0);q=F([(3.8,-4.4)])[0];s.pose(m&(np.hypot(xx-q[0],yy-q[1])<1*k),'or',6,0)
    s.meche(*F([(-4,-7.4),(3,-10.6),(11,-5.6)]),3*k,1,r,4)
    s.ligne(F([(1,-1),(2,3),(5,5)]),R['or'][4]);s.ligne(F([(-9,1),(-5,.8),(0,-1.2)]),R['or'][4])
    for i in range(4): pli(s,F([(-9+1.4*i,8-1*i),(-11+1.2*i,3-1*i),(-10+1.4*i,-3)]),r,.5*k,.8)
R['noir2']=hx('06050a 16121e 28202e 3e3040 5e4654 8e6a70 dcb0a0')
R['peauset']=hx('10060a 42121a 702420 9c4030 c46844 e69a68 ffd4a4')
def bras(s,P,r,w,ton=0):
    s.forme(capsule(P[0],P[1],w[0],w[1]),r,w[0]*.95,amb=2.1+ton,force=4.3);s.forme(capsule(P[1],P[2],w[1]*1.02,w[2]),r,w[1]*.95,amb=2.4+ton,force=4.3)
def torse(s,cx,y,l,r,ton=0,h=50):
    """buste hieratique : epaules larges, taille fine, pectoraux"""
    s.forme([(cx-l*.52,y+h),(cx-l*.62,y+26),(cx-l*.96,y+14),(cx-l*1.02,y+4),(cx-l*.8,y-2),(cx-l*.3,y-5),(cx+l*.3,y-5),(cx+l*.8,y-2),(cx+l*1.02,y+4),(cx+l*.96,y+14),(cx+l*.62,y+26),(cx+l*.52,y+h)],r,15,amb=1.9+ton,force=4.3)
    for q in(-1,1): s.forme([(cx+q*1,y+8),(cx+q*l*.4,y+4),(cx+q*l*.7,y+9),(cx+q*l*.64,y+20),(cx+q*l*.34,y+25),(cx+q*2,y+22)],r,9,cont=0,amb=2.4+ton+(q<0)*.3,force=3.8);pli(s,[(cx+q*3,y+23),(cx+q*l*.34,y+26),(cx+q*l*.66,y+20)],r,.9,1.6)
    pli(s,[(cx,y+8),(cx,y+44)],r,.8,1.4)
    for j in range(2): [pli(s,[(cx+q*3,y+32+7*j),(cx+q*l*.22,y+33+7*j),(cx+q*l*.4,y+30+7*j)],r,.7,1.1) for q in(-1,1)]
def seth(f,h=0):
    s=Toile(W,H);b=1.1*S(f);cx=88;r='peauset'
    for q in(-1,1): mi(s,q,cx,[(4,40+b),(18,42+b),(23,60+b),(22,76+b),(8,76+b)],'lapis',7,amb=1.8)
    # bras leve, eclair tenu en main
    bras(s,[(cx+42,64+b),(cx+63,56+b),(cx+58,33+b)],r,(10,8,6))
    torse(s,cx,62+b,46,r)
    s.forme([(cx-26,96+b),(cx+26,96+b),(cx+28,104),(cx-28,104)],'or',4,lisse=False,amb=2.4)
    bras(s,[(cx-41,68+b),(cx-58,82+b),(cx-50,99)],r,(10,8,7),.3)
    collier(s,cx,58+b,36,22,('or','lapis','carn','or','noir2','or'))
    for q in(-1,1): bandes_perruque(s,q,cx,[(8,44+b),(19,46+b),(22,58+b),(20,82+b),(9,83+b),(8,66+b)],'lapis','or',ray=5);mi(s,q,cx,[(8,80+b),(20.6,79+b),(20.4,83.6+b),(8,85+b)],'or',3,lisse=False,amb=2.6)
    s.forme([(cx-16,54+b),(cx-17,42+b),(cx-10,34+b),(cx+4,34+b),(cx+9,46+b),(cx+9,60+b),(cx-9,62+b)],'lapis',7,amb=1.9)
    for x in(cx-46,cx+45): pass
    tete_seth(s,cx+1,46+b,1.12,1,h,a=-15 if not h else 2,f=f)
    # sceptre ouas
    y=b*1.4;X=cx-54;s.forme([(X-1.7,18+y),(X+1.7,18+y),(X+1.7,104),(X-1.7,104)],'or',2,lisse=False,amb=2.5)
    s.forme([(X-3.4,20+y),(X-4,13+y),(X,8+y),(X+6,9+y),(X+13,13+y),(X+17,19+y),(X+14,20+y),(X+9,16.6+y),(X+3.4,17+y),(X+3,21+y)],'or',3,amb=2.5);s.forme([(X-3,12+y),(X-7,2+y),(X-4,1+y),(X+.6,9+y)],'or',2,lisse=False,amb=2.3);s.px([X+3],[12+y],R['carn'][4])
    poing(s,X,78+y,1.05,1,r,.4);s.forme([(X-9,86+y),(X+9,86+y),(X+8,92+y),(X-8,92+y)],'or',4,lisse=False,amb=2.4);s.forme([(X-8.6,88+y),(X+8.6,88+y),(X+8.4,90+y),(X-8.4,90+y)],'lapis',4,lisse=False,cont=0,amb=2.6)
    X,Y=cx+58,24+b
    if not h: s.forme([(X+3,30),(X+12,16),(X+7,15.4),(X+16,4),(X+11,3.4),(X+20,-6),(X+26,-6),(X+19,1),(X+24,1.4),(X+14,12.4),(X+19.6,13),(X+6,32)],'glace',3,lisse=False,amb=4.4);s.forme([(X-3,38),(X-9,50),(X-4,50),(X-14,66),(X-1,47.4),(X-6,47),(X+4,37)],'glace',3,lisse=False,amb=4.2)
    s.forme([(cx+50,41+b),(cx+66.6,39+b),(cx+67,45+b),(cx+52,47+b)],'or',4,lisse=False,amb=2.4);poing(s,X,29+b,1.0,-1,r,.2);return s
def set_d(s,f): crete(s,101,7,'carn',3.4,9,6,1.)
# ---- MAGA : crocodile du Nil, au petit matin
def maga_f(f):
    s=ciel('turq',5.6,2.2,62);s.pose(np.hypot(xx-150,yy-40)<12,'or',5.6+.9*(np.hypot(xx-150,yy-40)<10.6)+BB*.6,0);halo(s,150,40,80,50,(255,220,130),.5)
    crete(s,58,8,'turq',2.2,21,9,1);[(s.meche((x,56),(x+1.4,46),(x+3,36),2,1.4,'turq',1.8,0),[s.meche((x+3,36),(x+3+q*4,33),(x+3+q*8,37+abs(q)),2,.8,'turq',1.8,0) for q in(-1.2,-.6,.2,.7,1.2)]) for x in(98,118,176)]
    for x,h in((4,54),(12,66),(20,58),(29,70),(38,50),(170,56),(179,68),(188,60)): papyrus(s,x,78,h,1.05,f,-.7)
    rampe_eau(s,60,f,'turq',2.4);q=(yy>61)&(np.abs(xx-150)<4+(yy-60)*.5)&(np.sin(yy*2.4+np.sin(xx*.5+f*math.pi/4))>0);s.pose(q,'or',5+BB,0);return s
def croco(s,x,y,k,sx,g,h=0,r='croc',v='crocv',a=0,f=1,ton=0):
    """tete de crocodile du Nil de profil : museau en V, bourrelets, quatrieme dent du bas apparente. museau vers +x, charniere en (0,0)"""
    h=fermes(h);au,ab=-(4+26*g)+a,(3+11*g)+a;U=tourne(x,y,k,sx,au);L=tourne(x,y,k,sx,ab)
    # fond de gueule
    ct=[U([(4,0),(26,1.6)]),L([(26,.4),(4,1)])]
    s.forme(U([(-4,-2),(14,1),(50,1)])+U([(50,3),(30,6),(20,9+3*g)])+L([(17,-3-2*g),(24,-1),(34,1),(14,2),(-4,3)]),'sang',8*k,amb=1.5,force=3)
    for i in range(6): pli(s,U([(16+5.4*i,3.4),(17+5.4*i,7.4-.6*i)]),'sang',.6*k,-1.2)
    # machoire basse
    s.forme(L([(-13,0),(-2,1.4),(8,2),(20,1.4),(34,2),(46,1.6),(52,.4),(54.6,2),(53,5.6),(44,7.4),(30,8.6),(14,10.6),(0,11.6),(-12,10)]),v,6*k,amb=2.+ton,force=4)
    s.forme(L([(-13,0),(-2,1.4),(8,2),(20,1.4),(34,2),(46,1.6),(52,.4),(54.6,2),(53,3.4),(40,4.6),(20,5.4),(2,6),(-12,5)]),r,4*k,cont=0,amb=2.2+ton)
    s.forme(L([(6,1),(20,.4),(38,.6),(40,2),(20,3),(6,3.4)]),'babou',3*k,cont=0,amb=2.4) # langue
    for i,(u,l) in enumerate(((50.4,4.4),(46.4,3.4),(42.6,7),(37,3),(32,3.4),(27,3.8),(22,3.4),(17,3))): s.meche(*L([(u,2.4),(u+.5,2.4-l*.6),(u-.3,2-l)]),2.7*k,.6,'lin',4.6)
    # dos du crane, machoire haute
    m=s.forme(U([(-16,4),(-17,-6),(-11,-12),(-5,-13),(-2.6,-17),(3,-18),(7,-14.6),(10,-9.6),(18,-7.6),(28,-6.6),(38,-6),(44,-6.8),(48,-9),(52.6,-8),(55.4,-4),(54.4,0),(50,1.6),(46,.4),(42,-.8),(38,1),(33,2.6),(28,1.6),(23,2.2),(17,4),(11,3.2),(5,3),(-4,5)]),r,8*k,amb=2.3+ton,force=4.4)
    c_,q_=math.cos(math.radians(au)),math.sin(math.radians(au));X,Y=(xx-x)*sx/k,(yy-y)/k;xl,yl=X*c_+Y*q_,-X*q_+Y*c_
    ecailles(s,m&(xl<8),r,xl+30,yl+30,3.4/1,.9);ecailles(s,m&(xl>=8)&(xl<44),r,xl+30,yl*1.3+30,2.4,.55)
    s.ligne(U([(54,0),(50,.6),(46,-.6),(42,-1.8),(38,0),(33,1.6),(28,.6),(23,1.2),(17,3),(11,2.2),(4,2)]),R[r][5])
    for i,(u,l,d) in enumerate(((52,4,1),(48.6,4.6,1),(44,3,-.2),(38,3.8,1.4),(33,6,2.6),(27.6,3.8,1.6),(22.6,4.2,2.2),(17.6,3.8,3.6),(12.6,3.2,3))): s.meche(*U([(u,d-1),(u+.3,d+l*.5),(u-.5,d+l)]),2.9*k,.6,'lin',4.8)
    for i in range(6): pli(s,U([(14+4.6*i,-7),(15+4.6*i,-4.4),(14.4+4.6*i,-2)]),r,.5*k,1)
    s.forme(U([(45,-7.4),(47.6,-10.4),(51.6,-9.6),(52,-6.4)]),r,2.4*k,amb=3+ton);p=U([(49.4,-8.6)])[0];s.px([p[0],p[0]+sx],[p[1]]*2,R['noir'][0])
    # oeil haut place, paupiere
    s.forme(U([(-6,-11),(-4,-17.6),(2,-19.4),(7.4,-16),(9,-10.6),(3,-9)]),r,4*k,amb=3+ton)
    p=U([(2.6,-13.4)])[0]
    if h: s.ligne(U([(-1,-13),(3,-12),(7,-13)]),R['noir'][0])
    else: rond(s,p[0],p[1],3.7*k,2.9*k,'or',3*k,amb=3.2);s.pose((np.abs(xx-p[0])<.75*k)&(np.abs(yy-p[1])<2.4*k),'noir',1.,0);s.px([p[0]-1.6*k],[p[1]-1.4*k],R['lin'][6])
    s.meche(*U([(-4,-15.6),(2,-19),(9,-14)]),3*k,1.2,r,3.9);pli(s,U([(-9,-8),(-8,-2),(-10,3)]),r,.8*k,1.4)
    s.forme(U([(-10,-7),(-6,-9),(-4,-6),(-8,-4)]),r,2*k,cont=0,amb=1.4)
    return U
def maga(f,h=0):
    s=Toile(W,H);b=1.1*S(f);r='croc';x0,y0=108,60+b
    # queue dressee
    corps(s,[(150,80),(176,80),(190,62),(184,40+b),(168,30+b),(160,18+b)],10,1.6,r,'crocv',-1,n=160)
    for P in [spl([(176,72),(182,62),(178,46+b),(166,34+b),(156,21+b)],11)]: [s.meche((x+1,y+1),(x-3,y-3),(x-6,y-5.4),4.6,.8,r,3) for x,y in P]
    # corps
    s.forme([(96,104),(98,72+b),(108,56+b),(126,50+b),(150,56+b),(170,72),(180,92),(182,104)],r,20,amb=1.9,force=4.4);m=s.masque([(98,102),(100,72+b),(108,57+b),(126,51+b),(150,57+b),(169,72),(178,92),(180,102)]);ecailles(s,m,r,xx+.3*yy,yy+.0*xx,5.2,1.1)
    for j in range(3): # crete dorsale
        for i in range(9): u=i/8;x=114+u*56-6*j;y=50+26*u*u+b*(1-u)+7*j;s.meche((x-3,y+3),(x+.5,y-2),(x+3,y-6+j),6.4,1,r,3.1+.2*j)
    s.forme([(84,104),(84,88+b),(88,76+b),(98,66+b),(118,70+b),(126,86),(126,104)],'croc',12,amb=1.5);ecailles(s,s.masque([(84,104),(84,88+b),(88,76+b),(98,66+b),(118,70+b),(126,86),(126,104)]),'croc',xx,yy,4.4,1);[pli(s,[(85,80+5*i+b),(98,84+5*i+b),(118,80+5*i+b)],'croc',.7,1.) for i in range(5)]
    croco(s,x0-12,y0-4,1.58,-1,.14 if h else .84+.1*S(f,1),h,f=f)
    # patte avant griffue sur la berge
    s.forme([(122,78),(142,76),(146,88),(134,96),(118,97),(112,92)],r,8,amb=2.4);ecailles(s,s.masque([(122,78),(142,76),(146,88),(134,96),(118,97),(112,92)]),r,xx,yy,3.4,.9)
    for i in range(5): s.forme(capsule((122-4*i+8,92),(114-5.4*i+10,97),2.8,2.2),r,3,amb=2.8);s.meche((115-5.4*i+10,96.4),(110-5.4*i+10,97),(107-5.4*i+10,100),3,.8,'silex',2.6)
    return s
def maga_d(s,f):
    m=(yy>84);t=2.8+1.5*(np.sin(yy*1.25+np.sin(xx*.19+f*math.pi/4)*1.8)>.62)+BB*.6;s.pose(m&(yy>92-4.6/(1+np.exp((xx-80)/4))+.8*np.sin(xx*.2+f*math.pi/4)),'turq',t,1)
    for x,y in((20,90),(44,94)): rond(s,x,y,9,2.2,'mousse',3,amb=2.6)
    lotus(s,20,86,1.,'lin');lotus(s,48,91,.8,'babou')
A_={'sekhmet':(sek_f,sek,sek_d),'set':(set_f,seth,set_d),'maga':(maga_f,maga,maga_d)}
if __name__=='__main__': monter({k:A_[k] for k in sys.argv[2:]} if len(sys.argv)>2 else A_,sys.argv[1],5,cols=1)
