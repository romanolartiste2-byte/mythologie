"""gardien du chapitre 8 : Tete-de-Boeuf et Tete-de-Cheval (Gozu et Mezu) devant la porte de fer des enfers bouddhiques
PXZ=2 python3 enfer_jp.py <apercu.png>"""
from chasse_jp import *
R['boeuf']=hx('140406 420c10 741a18 a83224 d05838 ee9060 ffd4a4');R['chev']=hx('060a14 14223a 243c5e 3c5e86 6088ae 98b8d0 e4f2fa')
px.matiere=(lambda f:(lambda r,b,s:f({'boeuf':'peau','chev':'peau'}.get(r,r),b,s)))(px.matiere)
# ---- decor
def lames(s,q):
    """la montagne d'epees : des lames plantees jusqu'en haut"""
    g=rr(12+q);s.forme([(C+q*100,104),(C+q*100,20),(C+q*88,30),(C+q*74,50),(C+q*62,70),(C+q*52,104)],'encre',18,lisse=False,amb=2.4,grain=.5)
    L=sorted([(a,b,c) for a,b,c in g.random((30,3))],key=lambda t:t[1])
    for a,b,c in L:
        y=24+74*b;x=C+q*(100-(6+40*b)*a);h=13+8*c;t=q*(a-.6)*7;s.forme([(x-1.5,y),(x+1.5,y),(x+1.3+t*.8,y-h*.8),(x+t,y-h),(x-1.1+t*.8,y-h*.8)],'acier' if 'acier' in R else 'fer',1.8,lisse=False,amb=2.6+c);s.ligne([(x,y-1),(x+t*.9,y-h+2)],R['fer'][6]);s.meche((x-2.8,y),(x,y+.6),(x+2.8,y),1.6,1.6,'or',3,1,False)
def goz_f(f):
    s=ciel('encre',2.8,1.,100,(C,40),80,1.5);v=.08*S(f)
    halo(s,C,60,70,64,(255,90,30),.6+v)
    # le feu derriere la porte
    m=(np.abs(xx-C)<17)&(yy>17)&(yy<98);s.pose(m,'braise',5.6-2.6*np.abs(xx-C)/17-1.2*np.clip((52-yy)/36,0,1)+BB*.7,0);flammes(s,C-17,C+17,99,46,f,7,3,'braise')
    # une ombre qui attend son tour
    for x,k in((C-7,.62),(C+8,.54)): s.forme([(x-4*k,97),(x-5*k,82),(x-3*k,76),(x+3*k,76),(x+5*k,82),(x+4*k,97)],'encre',4*k,amb=1.);s.forme(capsule((x,71.6),(x,72.4),3.4*k,3.2*k),'encre',3*k,amb=1.)
    # deux battants de fer clous, ouverts vers nous
    for q in(-1,1):
        P=[(C+q*16,20),(C+q*47,10),(C+q*47,104),(C+q*16,96)];s.forme(P,'fer',12,lisse=False,amb=1.7 if q<0 else 1.5,grain=.4)
        for y in(30,54,78): d=lambda x:(x-16)/31;s.forme([(C+q*16,y-2),(C+q*47,y-3.4-6*(54-y)/54*0),(C+q*47,y+3.4),(C+q*16,y+2)],'bronze',2.4,lisse=False,amb=2.2);[s.forme(capsule((C+q*x,y),(C+q*x,y+.1),1.7,1.7),'or',1.6,amb=3.) for x in(20,27,34,41)]
        for y in(42,66,89): [s.forme(capsule((C+q*x,y),(C+q*x,y+.1),1.2,1.2),'fer',1.2,amb=3.2) for x in(20,27,34,41)]
        s.ligne([(C+q*16,20),(C+q*16,96)],R['braise'][5],2)
    # montants et linteau, plaque a tete de demon
    for q in(-1,1): s.forme([(C+q*47,-4),(C+q*57,-4),(C+q*57,104),(C+q*47,104)],'schiste',6,lisse=False,amb=2.2,grain=.5);[s.ligne([(C+q*47,y),(C+q*57,y)],R['schiste'][1]) for y in(22,44,66,86)]
    s.forme([(C-66,-4),(C+66,-4),(C+63,11),(C-63,11)],'schiste',6,lisse=False,amb=2.4,grain=.5);s.ligne([(C-63,11),(C+63,11)],R['braise'][3],2)
    s.forme([(C-13,1),(C+13,1),(C+11,14),(C,18),(C-11,14)],'bronze',7,amb=2.6)
    for y,l in((3.6,4.6),(8,3.6),(12.4,4.8)): s.ligne([(C-l,y),(C+l,y)],R['or'][5],3)
    s.ligne([(C,3.6),(C,12.4)],R['or'][5],3) # le signe du roi, que porte Enma
    lames(s,-1);lames(s,1);sol(s,95,'schiste',1.6,l=9);return s
# ---- corps commun
def garde(s,cx,b,r,arm,cord):
    F=lambda P:[(cx+x,y+b) for x,y in P];M=lambda q,P:F([(q*x,y) for x,y in P])
    # jambes et peau de tigre
    s.forme(F([(-14,72),(14,72),(18,90),(17,106),(-17,106),(-18,90)]),'tigre',11,amb=2.5,force=4.4)
    for x,y,l in((-11,80,5),(-3,84,6),(7,79,5),(12,88,4),(-13,92,5),(0,95,6),(9,98,5)): s.meche(*F([(x-l*.6,y),(x,y+1.6),(x+l*.6,y-.6)]),2.2,.6,'jais',1.8,0)
    # torse
    s.forme(F([(-9,38),(9,38),(20,43),(21,54),(15,66),(14,76),(-14,76),(-15,66),(-21,54),(-20,43)]),r,13,amb=2.5,force=4.8)
    for q in(-1,1):
        s.forme(M(q,[(1,46),(9,43),(16,47),(15,54),(8,58),(1,56)]),r,6,cont=0,amb=2.9-(q>0)*.4,force=4);s.ligne(M(q,[(1.4,56.6),(8,59),(15,55)]),R[r][1],3);s.px(*zip(M(q,[(10,54)])[0]),R[r][1],2)
        [s.forme(M(q,[(1,y),(7,y-.6),(6.6,y+4),(1,y+4)]),r,2.6,cont=0,amb=2.8-(q>0)*.3) for y in(60,65)]
    s.ligne(F([(0,45),(0,72)]),R[r][1])
    # sangles, disque d'or
    for q in(-1,1): s.meche(*M(q,[(17,42),(9,51),(0,57)]),3.4,3.,'cuir',2.8,1,False)
    s.forme(F([(4.6*math.cos(t),57+4.6*math.sin(t)) for t in np.linspace(0,6.1,14)]),'or',4,amb=2.9);s.forme(F([(2.2*math.cos(t),57+2.2*math.sin(t)) for t in np.linspace(0,6.1,10)]),arm,2,amb=3)
    # ceinture de corde tressee
    s.meche(*F([(-15,73),(0,77),(15,73)]),5.4,5.4,cord,2.8,1,False);[s.ligne(F([(x-1,71.6+.02*(196-x*x)*.7),(x+1.4,76+.02*(196-x*x)*.6)]),R[cord][1],2) for x in range(-13,14,4)]
    for q in(-1,1): s.meche(*M(q,[(1,76),(4,84),(3,92)]),4,2,cord,2.8)
def epauliere(s,cx,b,q,arm):
    F=lambda P:[(cx+q*x,y+b) for x,y in P]
    for i in range(3): s.forme(F([(13-i,38+5*i),(25+i,40+5*i),(28+i,47+5*i),(14,46+5*i)]),arm,3.4,lisse=False,amb=2.7-.2*i-(q>0)*.3);s.ligne(F([(14,45.4+5*i),(27.4+i,46.4+5*i)]),R['or'][4],3)
def bras_g(s,cx,b,q,r,co,ma):
    """epaule, coude, main fermee : co et ma en coordonnees de l'image"""
    e=(cx+q*20,46+b);s.forme(capsule(e,co,6.6,5.4),r,6,amb=2.5-(q>0)*.2,force=4.6);s.forme(capsule(co,ma,5.4,4.),r,5,amb=2.7-(q>0)*.2,force=4.6)
    u=np.array(ma,float)-np.array(co,float);u/=np.hypot(*u);n=np.array([-u[1],u[0]]);p=np.array(ma)-u*5
    s.forme([tuple(p+n*5),tuple(p+u*4+n*4.8),tuple(p+u*4-n*4.8),tuple(p-n*5)],'or',3,lisse=False,amb=3)
def main_g(s,x,y,r): 
    s.forme(capsule((x-1.6,y),(x+1.6,y),4.8,4.8),r,4.4,amb=2.8);[s.forme(capsule((x-3.2,y-3.6+2.5*i),(x+2.6,y-3.4+2.5*i),1.5,1.4),r,1.5,amb=3.1-.15*i) for i in range(4)]
# ---- les deux gardes
def oeil(s,p,q,clos,k=1.,r='jaune',peau='boeuf'):
    x,y=p
    if clos: s.ligne([(x-3.2*k,y+1),(x,y-.4),(x+3.2*k,y+.6)],R['noir'][0],3);return
    s.pose(((xx-x)/(3.7*k))**2+((yy-y)/(2.9*k))**2<1,'noir',.8,1);s.pose(((xx-x)/(3.*k))**2+((yy-y)/(2.2*k))**2<1,r,5+BB*.4,0);s.pose(np.hypot(xx-x+q*.4,yy-y)<1.1*k,'noir',0,0);s.px([x-1.2],[y+.2],R['lin'][6],2)
    s.forme([(x-q*5*k,y-.2*k),(x-q*4*k,y-4.4*k),(x+q*5*k,y-5*k),(x+q*5*k,y-2.2*k)],peau,2,lisse=False,amb=2.9)
def gozu(s,f,e):
    cx,b=47,14+1.*S(f);r='boeuf';F=lambda P:[(cx+x,y+b) for x,y in P];M=lambda q,P:F([(q*x,y) for x,y in P])
    # massue de fer a clous, levee
    X,Y=13,14+b;s.meche((X+1,Y+52),(X,Y+30),(X-1,Y+6),4.2,4.2,'bois',2.6,1,False);s.forme([(X-3.6,Y+20),(X+3.8,Y+20),(X+6.4,Y-10),(X+3.6,Y-16),(X-4.4,Y-16),(X-7.4,Y-10)],'fer',6,lisse=False,amb=2.6,force=4.6)
    for j in range(5):
        for i in(-1,0,1): u=X+i*(3+.32*(4-j))-.4;v=Y+16-6.8*j;s.forme([(u-1.3,v+1.2),(u+1.3,v+1.2),(u+(i*1.6),v-1.8)],'os',1.4,lisse=False,amb=3.2)
    s.meche((X-4,Y+21),(X,Y+22.4),(X+4.4,Y+21),3,3,'or',3,1,False)
    # criniere noire
    for i in range(9): q=(i-4)/4;s.meche(*F([(q*12,12),(q*21,24+3*abs(q)),(q*22+2*S(f,i),42-4*abs(q))]),8,1,'jais',2.6)
    garde(s,cx,b,r,'indigo','lin')
    bras_g(s,cx,b,-1,r,(cx-29,62+b),(X+1.6,Y+34));main_g(s,X+.4,Y+33,r)
    bras_g(s,cx,b,1,r,(cx+31,60+b),(cx+17,70+b));main_g(s,cx+16,71+b,r)
    epauliere(s,cx,b,-1,'indigo');epauliere(s,cx,b,1,'indigo')
    # chaine tenue dans l'autre main
    for i in range(6): p=(cx+17+i*1.6,77+b+4.4*i);s.forme([(p[0]+2.2*math.cos(t),p[1]+2.9*math.sin(t)) for t in np.linspace(0,6.2,10)],'fer',1.6,amb=3.4 if i%2 else 2.6);s.pose(((xx-p[0])/.9)**2+((yy-p[1])/1.4)**2<1,'noir',.6,0)
    # cou, oreilles, cornes
    s.forme(F([(-12,30),(12,30),(15,44),(-15,44)]),r,8,amb=2.)
    for q in(-1,1):
        s.meche(*M(q,[(8,8),(25,8),(24,-14)]),9.4,1.4,'os',3.2-(q>0)*.3);[s.meche(*M(q,[(x,y-3.4),(x+1.2,y),(x+.6,y+3.6)]),1.2,.8,'os',1.4,0,False) for x,y in((13,7.6),(17,6.4),(20.4,3.2))];s.meche(*M(q,[(22.6,-3),(23.8,-8),(23.6,-14)]),3.4,.8,'jais',2.6,0)
        s.meche(*M(q,[(10,14),(19,14),(25,19+S(f,q))]),7,1.4,r,2.6);s.meche(*M(q,[(12,14.6),(18,15),(22,18)]),3,.8,'fleur',2.4,0);s.meche(*M(q,[(23,18),(23.4,20),(23,22)]),2,2,'or',3.4,1,False)
    # tete large, front bombe, mufle
    s.forme(F([(-7,2),(7,2),(12,8),(12.4,17),(8.6,26),(9,33),(5,38),(-5,38),(-9,33),(-8.6,26),(-12.4,17),(-12,8)]),r,11,amb=2.6,force=4.8)
    for i in range(7): x=-6+2*i;s.meche(*F([(x,-1),(x*1.2,5),(x*.9,11+2*(i%2))]),4,1,'jais',2.8)
    s.meche(*F([(-1.8,13),(-2.4,20),(-3.6,27)]),2.2,1.2,r,4,0)
    s.forme(F([(-8,27),(-4,25),(4,25),(8,27),(9,32),(5,36),(-5,36),(-9,32)]),'fleur',6,amb=2.3,force=4.4)
    for q in(-1,1): s.forme(M(q,[(2.6,28.4),(6.4,27.4),(6.6,30.6),(3.6,31)]),'noir',1.6,cont=0,amb=.6);oeil(s,M(q,[(7.4,17.4)])[0],q,e,1.);s.meche(*M(q,[(2.4,15.6),(7,11.4),(13,12)]),4,1.2,r,3.9)
    # anneau de nez, gueule, crocs
    s.forme(F([(-6.4,35),(6.4,35),(5,41),(-5,41)]),r,3,amb=2.2);s.forme(F([(-5.6,35.6),(5.6,35.6),(4.2,39),(-4.2,39)]),'noir',2,cont=0,amb=.8);[s.meche(*M(q,[(4.6,39.4),(5,36.4),(4.4,33.4)]),2.4,.7,'os',4.8) for q in(-1,1)];[s.px(*zip(F([(a,36.4)])[0]),R['os'][5],2) for a in(-2,0,2)]
    s.meche(*F([(-3.4,31),(0,37.6),(3.4,31)]),1.9,1.9,'or',3.8,1,False)
    if not e: [halo(s,*M(q,[(9,31)])[0],5,3,(255,220,180),.35+.2*S(f)) for q in(-1,1)]
def mezu(s,f,e):
    cx,b=145,14+1.*S(f,2);r='chev';F=lambda P:[(cx+x,y+b) for x,y in P];M=lambda q,P:F([(q*x,y) for x,y in P])
    # fourche de fer
    X=179;Y=30+b;s.meche((X+1,Y+78),(X,Y+36),(X-.6,Y+2),3.6,3.6,'laque',2.8,1,False);[s.meche((X-1.8,Y+a),(X,Y+a+.6),(X+1.8,Y+a),1.6,1.6,'or',3.4,0,False) for a in(8,24,50)]
    s.meche((X-7.6,Y-3),(X,Y+5),(X+7,Y-3),3.6,3.6,'fer',3.2,1,False)
    for a,h in((-7.6,20),(0,27),(7,20)): s.forme([(X+a-1.7,Y-1),(X+a+1.5,Y-1),(X+a+1.4,Y-h*.7),(X+a+3,Y-h*.68),(X+a-.2,Y-h),(X+a-3.2,Y-h*.68),(X+a-1.6,Y-h*.7)],'fer',2,lisse=False,amb=3.4);s.ligne([(X+a-.4,Y-2),(X+a-.4,Y-h+3)],R['lin'][6])
    # criniere de feu
    for i in range(9): q=(i-4)/4;d=2.4*S(f,i*1.3);s.meche(*F([(q*9,8),(q*19+d*.4,20),(q*22+d,40-5*abs(q))]),8.4,1,'braise',3.+.5*(i%2))
    garde(s,cx,b,r,'laque','lin')
    bras_g(s,cx,b,1,r,(cx+30,63+b),(X-1.4,Y+30));main_g(s,X-.2,Y+29,r)
    bras_g(s,cx,b,-1,r,(cx-30,61+b),(cx-20,50+b))
    epauliere(s,cx,b,-1,'laque');epauliere(s,cx,b,1,'laque')
    # main ouverte : arretez
    x,y=cx-21,46+b;s.forme(capsule((x,y+2),(x,y-2),5,5),r,4.6,amb=2.9);[s.meche((x+a,y-3),(x+a*1.25,y-8),(x+a*1.35,y-12.6+abs(a)*.5),3.1,1.7,r,3.2) for a in(-4,-1.4,1.3,3.8)];[s.px([x+a*1.35],[y-12+abs(a)*.5],R['jais'][1],2) for a in(-4,-1.4,1.3,3.8)];s.meche((x+4,y+1),(x+8,y-1),(x+9,y-5),3.2,1.6,r,3);s.pose(np.hypot(xx-x,yy-y)<2.2,r,4.6,0)
    s.forme(F([(-10,28),(10,28),(14,44),(-14,44)]),r,8,amb=2.)
    for q in(-1,1): s.forme(M(q,[(3,2),(5,-9),(9.4,-15+.8*S(f,q)),(11.6,-5),(10,6)]),r,4,amb=2.7-(q>0)*.3,lisse=False,force=4.4);s.forme(M(q,[(5.6,1),(7,-7),(9,-11),(9.8,-4),(8.6,3)]),'fleur',2.4,cont=0,amb=1.8,lisse=False)
    for i in range(5): d=1.6*S(f,i);s.meche(*F([(-4+2*i,3),(-5+2.5*i+d*.4,-6),(-3+1.6*i+d,-15-3*(i%2))]),4.6,.8,'braise',3.4+.3*(i%2))
    # longue tete
    s.forme(F([(-6,1),(6,1),(10.6,7),(10.4,16),(6.8,25),(7.4,34),(4.4,40),(-4.4,40),(-7.4,34),(-6.8,25),(-10.4,16),(-10.6,7)]),r,10,amb=2.6,force=4.8)
    s.forme(F([(-2,4),(2,4),(2.6,14),(1.6,26),(-1.6,26),(-2.6,14)]),'lin',3,cont=0,amb=3.);[s.meche(*F([(a,2),(a*1.5+.6,7),(a*.8,12)]),3.4,.8,'braise',3.2) for a in(-2.6,0,2.6)]
    s.forme(F([(-6.6,29),(0,27),(6.6,29),(7,35),(4,39.4),(-4,39.4),(-7,35)]),r,5,cont=0,amb=3.1,force=4)
    for q in(-1,1): s.forme(M(q,[(2.6,30.6),(5.4,29.6),(5.6,33),(3.4,33.6)]),'noir',1.6,cont=0,amb=.6);oeil(s,M(q,[(6.9,14.6)])[0],q,e,.96,'jaune','chev');s.meche(*M(q,[(2,12.6),(6,8.6),(11.4,9.6)]),3.4,1.,r,4)
    # machoire ouverte, dents plates, mors d'or
    s.forme(F([(-5.6,38),(5.6,38),(4.6,45),(-4.6,45)]),r,3,amb=2.3);s.forme(F([(-4.8,38),(4.8,38),(3.8,42.6),(-3.8,42.6)]),'noir',2,cont=0,amb=.8);[s.forme(F([(a-.9,37.8),(a+.9,37.8),(a+.8,40),(a-.8,40)]),'os',1,lisse=False,cont=0,amb=4.2) for a in(-3,-1,1,3)];[s.px(*zip(F([(a,42)])[0]),R['os'][4],2) for a in(-2,0,2)]
    for q in(-1,1): s.meche(*M(q,[(7,27),(9,30),(8.4,35)]),1.9,1.6,'or',3.6);s.forme(capsule(*M(q,[(8,36),(8,36.2)]),1.9,1.9),'or',1.8,amb=3.2)
    s.meche(*F([(-7,27),(0,29),(7,27)]),1.8,1.8,'or',3.4,1,False)
def goz(f,h=0):
    s=Toile(W,H);e=fermes(h);gozu(s,f,e);mezu(s,f,e);return s
def goz_d(s,f):
    # la marmite des enfers et le feu qui la chauffe
    x,y=C,101;flammes(s,C-20,C+20,103,15,f,8,9,'braise');s.forme([(x-15,y-13),(x+15,y-13),(x+13,y-3),(x+7,y+2),(x-7,y+2),(x-13,y-3)],'fer',9,amb=2.4,force=4.6);s.pose(((xx-x)/16)**2+((yy-y+13)/3.6)**2<1,'fer',3.6,1);s.pose(((xx-x)/13.4)**2+((yy-y+13)/2.4)**2<1,'braise',4.6+BB*.6,0)
    for i in range(4): a=(i*.27+f/8)%1;s.pose(np.hypot(xx-x+9-6*i,(yy-y+13.4+3*a)*1.1)<1.8*(1-a*.5),'braise',6,1)
    for q in(-1,1): s.forme([(x+q*(16+2.4*math.cos(t)),y-8+2.8*math.sin(t)) for t in np.linspace(0,6.2,10)],'or',1.6,amb=3)
    flammes(s,0,26,104,12,f,6,5,'braise');flammes(s,166,192,104,12,f,6,8,'braise')
E_JP={'ox-head-and-horse-face':(goz_f,goz,goz_d)}
if __name__=='__main__': monter(E_JP,sys.argv[1],4,1,1,1)
