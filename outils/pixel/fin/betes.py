from bb import *
S=lambda f,k=0:math.sin(f*math.pi/4+k)
# chaque boss : fond(f) -> Toile, corps(f,h) -> Toile (h : vient d'etre touche), devant(s,f)
def jormungand_f(f):
    s=ciel('mer',4.6,1.3,60);crete(s,60,10,'nuit',2,3)
    for k,(x,y,l) in enumerate(((30,14,40),(110,9,50),(168,20,36),(70,24,30))): m=(((xx-x-2*S(f,k))/l)**2+((yy-y)/6)**2<1);s.pose(m,'nuit',2.6+(yy<y)*1.2+BB,0)
    if 2<=f<4: 
        for d,c in((1,R['givre'][3]),(0,R['givre'][6])): s.ligne([(150+d,0),(143+d,16),(149+d,20),(138+d,40),(144+d,43),(136+d,60)],c)
    s.pose(yy>58,'mer',2.4+.02*(yy-58)+1.5*(np.sin(yy*1.5+np.sin(xx*.17+f*math.pi/4)*2)>.7),0);return s
def jormungand(f,h=0):
    s=Toile(W,H);d=1.5*S(f)
    corps(s,[(4,110),(8,62+d),(24,40),(40,60),(38,110)],8,10,'ecume','mousse',1,crete_='verre')
    corps(s,[(188,110),(184,66-d),(170,52),(158,70),(160,110)],7,8,'ecume','mousse',-1,crete_='verre',ton=-.4)
    corps(s,[(104,112),(118,86),(122,58),(108,34+d),(84,30+d)],15,12,'ecume','mousse',-1,crete_='verre')
    tete(s,82,34+d,1.75,-1,'ecume',.12+.03*S(f,1),.3 if h else .85+.1*S(f),None,'peste','lin','verre',h);return s
def ecume(s,f,r='ecume',y=84,seed=4):
    m=yy>y+2.5*np.sin(xx*.13+f*math.pi/4)+1.5*np.sin(xx*.31);s.pose(m,'mer',2.6+1.5*(np.sin(yy*1.3+np.sin(xx*.15-f*math.pi/4)*2)>.6),1);e=m&(yy<y+2.5*np.sin(xx*.13+f*math.pi/4)+1.5*np.sin(xx*.31)+1.7);s.c[e]=R[r][5]
    for a,b in rr(seed).random((34,2)): s.px([a*W],[y-2-b*9*(1+.5*S(f,a*9))],R[r][5 if b<.5 else 6])
def fenrir_f(f):
    s=ciel('nuit',4.6,1.2,70);etoiles(s,50,50);disque(s,150,24,15,'lin');halo(s,150,24,46,40,(120,150,210),.45);crete(s,70,18,'nuit',2.6,5);crete(s,82,9,'nuit',1.5,6);sol(s,86,'pierre',2.6);return s
def fenrir(f,h=0,lien=True):
    s=Toile(W,H);cx=88;b=1.2*S(f);g=rr(4);r='loup'
    for rg_ in range(4):
        for i in range(19):
            u=(i+.5*(rg_%2))/18.5*2-1
            if abs(u)<=1: x=cx+u*(52-6*rg_);y=52+rg_*10-20*(1-u*u)**.5+b;s.meche((x,y),(x+u*8,y+10),(x+u*17+g.normal(0,2),y+24+g.random()*9),10,1.4,r,1.7+.3*rg_)
    for sx in(-1,1):
        s.forme([(cx+sx*13,26+b),(cx+sx*27,1+b),(cx+sx*36,20+b),(cx+sx*33,38+b)],r,7,lisse=False,amb=2.4 if sx<0 else 1.7);s.forme([(cx+sx*19,25+b),(cx+sx*27,8+b),(cx+sx*31,20+b),(cx+sx*28,33+b)],'aile',4,lisse=False,cont=0,amb=1.6)
        for i in range(8): s.meche((cx+sx*(26-i*.5),28+4*i+b),(cx+sx*(38-i),32+5.2*i+b),(cx+sx*(43-2.6*i),45+5*i+b),8,1.4,r,2.7 if sx<0 else 2.1)
    s.forme([(cx-26,30+b),(cx-13,19+b),(cx,17+b),(cx+13,19+b),(cx+26,30+b),(cx+28,44+b),(cx+17,60+b),(cx+12,72+b),(cx-12,72+b),(cx-17,60+b),(cx-28,44+b)],r,18,amb=2.,force=4.5)
    G=(3 if h else 11+1.5*S(f,1))
    s.forme([(cx-13,66+b),(cx+13,66+b),(cx+11,78+G+b),(cx+4,84+G+b),(cx-4,84+G+b),(cx-11,78+G+b)],r,6,amb=1.7)
    s.forme([(cx-11,64+b),(cx+11,64+b),(cx+8.5,77+G+b),(cx,80+G+b),(cx-8.5,77+G+b)],'noir',5,amb=.8,force=1.2)
    if not h: s.forme([(cx-5,72+b),(cx+5,72+b),(cx+4.6,77+G+b),(cx,79+G+b),(cx-4.6,77+G+b)],'rouge',4,amb=2)
    for x in(-9,-5.4,5.4,9): s.meche((cx+x,77+G+b),(cx+x,74+G+b),(cx+x*.95,(68 if abs(x)>8 else 72)+G+b),3,.8,'lin',4.4)
    s.forme([(cx-9,36+b),(cx+9,36+b),(cx+13,55+b),(cx+15,65+b),(cx+7,70+b),(cx,67+b),(cx-7,70+b),(cx-15,65+b),(cx-13,55+b)],r,10,amb=2.9,force=4.3)
    for x in(-11.5,-7,7,11.5): s.meche((cx+x,67+b),(cx+x,71+b),(cx+x*.96,(82 if abs(x)>9 else 74)+b),4 if abs(x)>9 else 2.6,.8,'lin',4.6)
    s.forme([(cx-7,56+b),(cx+7,56+b),(cx+5,62+b),(cx,65+b),(cx-5,62+b)],'noir',4,amb=1.6,force=4);s.px([cx-4,cx-3],[58+b,57+b],R['noir'][6])
    s.ligne([(cx,65+b),(cx,68+b)],R[r][0])
    for i in range(3):
        for sx in(-1,1): s.ligne([(cx+sx*(5+i),46+3*i+b),(cx+sx*(9+i),44+3.4*i+b)],R[r][2])
    for sx in(-1,1):
        s.forme([(cx+sx*7,42+b),(cx+sx*21,34+b),(cx+sx*22,40+b),(cx+sx*13,45+b)],'noir',3,cont=0,amb=.8,force=1)
        if not h: m=((xx-cx-sx*15)/5.4)**2+((yy-(40+b)+sx*(xx-cx-sx*15)*.42)/2.3)**2<1;s.pose(m,'braise',4.8+(yy<40+b),0);s.ligne([(cx+sx*15,38+b),(cx+sx*15,41.6+b)],R['noir'][0])
        s.meche((cx+sx*4,41+b),(cx+sx*13,35+b),(cx+sx*25,29+b),6,2,r,3.6 if sx<0 else 2.8)
        for i in range(4): s.meche((cx+sx*(3+4*i),27-abs(i)*.5+b),(cx+sx*(5+5*i),22+b),(cx+sx*(7+6.5*i),17+i+b),4.4,1,r,3.2)
    s.meche((cx,44+b),(cx,30+b),(cx,20+b),6,2,r,3.9,0)
    # Gleipnir : ruban de soie
    for a in(0,1) if lien else (): 
        P=spl([(20,70+a*14+b),(50,82+a*8+b),(cx,90+a*4+b),(126,82+a*8+b),(158,68+a*14)],150);
        for q in P: 
            for e in(-1,0,1): s.px([q[0]],[q[1]+e],R['violet'][[6,4,3][e+1]] if int(q[0])%9 else R['lin'][6])
    return s
def fafnir_f(f):
    s=ciel('suie',2,1.2,60,(60,46),110,2.6);g=rr(5)
    for k in range(9): x=k*24+4;s.forme([(x-12,-2),(x+12,-2),(x+3,18+16*g.random()),(x-2,22+10*g.random())],'suie',6,lisse=False,amb=1.2)
    return s
def fafnir(f,h=0):
    s=Toile(W,H);d=S(f)
    voile_aile(s,[(120,58),(150,8+d),(190,14),(190,46),(176,70),(150,74)],'rouge',-.6)
    corps(s,[(196,92),(176,70),(150,66),(128,84),(104,88),(112,60),(100,38+d),(78,34+d)],12,13,'rouge','lionne',-1,crete_='or')
    # patte griffue
    s.forme([(114,74),(130,72),(132,88),(118,94),(108,90)],'rouge',7,amb=2);[s.meche((108+5*i,88),(104+5*i,92),(103+5*i,97),4,1,'lin',3.8) for i in range(4)]
    tete(s,76,38+d,1.9,-1,'rouge',.1,.25 if h else .75+.12*S(f,1),'lin','peste','lin','or',h)
    # heaume de terreur : cercle d'or sur le crane
    q=tr(76,38+d,1.9,-1,.1)([(-9,-6.6),(-4,-11),(2,-10.4),(6.6,-6),(3,-7),(-3,-8)]);s.forme(q,'or',3,amb=2.6);s.px([q[1][0],q[2][0]],[q[1][1]+2,q[2][1]+2],R['glace'][5])
    if not h:
        for i in range(8): u=(i/8+f/8)%1;x=44-40*u;y=52+d+8*u+3*math.sin(i*2+f*math.pi/4);m=(xx-x)**2+(yy-y)**2<(2+6*u)**2;s.pose(m&~s.a&(BB>-.25+.5*u),'mousse',4.5-2*u,0)
    return s
def tresor(s,f):
    g=rr(6);l=84-10*np.exp(-((xx-150)/40)**2)-6*np.exp(-((xx-20)/30)**2);m=yy>l;s.pose(m,'or',2.4,1)
    P=sorted([(a*W,b) for a,b in g.random((330,2))],key=lambda p:p[1])
    for x,b in P:
        y=l[0,min(l.shape[1]-1,int(x*Z))]+b*(H-l[0,min(l.shape[1]-1,int(x*Z))])+1;q=((xx-x)/3.2)**2+((yy-y)/1.6)**2<1;s.pose(q,'or',3+1.4*(xx<x)+.9*(yy<y),1)
    for x,y,r in((30,82,'rouge'),(140,80,'glace'),(166,84,'verre'),(70,90,'violet')): s.forme([(x-4,y),(x,y-4),(x+4,y),(x,y+5)],r,3,lisse=False,amb=2.6)
    s.forme([(150,70),(164,70),(161,78),(158,80),(162,84),(152,84),(156,80),(153,78)],'or',3,lisse=False,amb=2.6)
    x,y=[(44,86),(112,92),(176,80),(90,95)][int(f)//2];s.texte(x-2,y-2,'..a..\n..b..\nabcba\n..b..\n..a..',{'a':R['or'][4],'b':R['or'][6],'c':R['lin'][6]})
def nidhogg_f(f):
    s=ciel('verre',4.8,1.2,64);disque(s,40,40,13,'or',5.5);halo(s,40,40,60,50,(230,220,120),.45);crete(s,66,26,'nuit',2.4,12,9);crete(s,80,10,'mousse',2.2,13);sol(s,86,'mousse',3.4);return s
def nidhogg(f,h=0):
    s=Toile(W,H);d=1.5*S(f);v=4*S(f,.6)
    for sx in(1,-1): F=lambda P:[(96+sx*(x-96),y) for x,y in P];voile_aile(s,F([(108,44+d),(136,10+v),(190,2+v),(188,34+v),(172,56+v*.6),(144,66),(118,62)]),'aile',.3 if sx<0 else -.3,'nuit')
    corps(s,[(150,112),(126,92),(100,86),(90,66),(96,46+d),(92,34+d)],10,13,'nuit','aile',-1,crete_='verre')
    tete(s,84,34+d,1.85,-1,'nuit',.16,.25 if h else .8+.12*S(f,1),'mort','verre','lin','verre',h,ton=.5)
    for sx in(-1,1): 
        s.forme([(96+sx*14-6,74),(96+sx*14+7,72),(96+sx*18+6,86),(96+sx*18-6,88)],'nuit',6,amb=2.4);[s.meche((96+sx*18-6+4*i,86),(96+sx*18-7+4*i,90),(96+sx*18-7+4*i,95),3.4,1,'lin',3.8) for i in range(4)]
    return s
def python_f(f):
    s=ciel('braise',4.4,1.2,70);crete(s,70,34,'terre',2.4,21,8);crete(s,82,22,'suie',2.2,22,7)
    for x in(150,158,166,174): s.forme([(x-2,40),(x+2,40),(x+2,60),(x-2,60)],'marbre',2,lisse=False,amb=2.4)
    s.forme([(146,60),(178,60),(178,63),(146,63)],'marbre',2,lisse=False);s.forme([(146,40),(162,31),(178,40)],'marbre',3,lisse=False,amb=2.4);sol(s,84,'terre',2.6);return s
def python(f,h=0):
    s=Toile(W,H);d=1.4*S(f)
    corps(s,[(176,96),(150,84),(118,80),(76,84),(42,92),(20,84)],9,3,'mousse','peste',1,ton=-.5)
    corps(s,[(60,94),(100,98),(138,90),(140,74),(112,68),(78,74),(66,84)],12,12,'mousse','peste',-1)
    corps(s,[(70,82),(100,76),(122,60),(112,36+d),(86,30+d)],13,11,'mousse','peste',-1)
    for u in np.linspace(0,1,8): pass
    tete(s,84,34+d,1.8,-1,'mousse',.1+.03*S(f),.2 if h else .7+.15*S(f,1),None,'braise','lin',None,h)
    # vapeur de l'oracle
    for i in range(9): u=(i/9+f/8)%1;x=34+7*math.sin(i*2.1+u*4);y=88-60*u;m=(xx-x)**2+(yy-y)**2<(2.5+5*u)**2;s.pose(m&~s.a&(BB>-.2+.5*u),'mousse',5-2*u,0)
    return s
def hydra_f(f):
    s=ciel('mousse',4.2,1.1,64);disque(s,150,22,10,'peste');halo(s,150,22,40,36,(180,190,90),.35)
    for x in(12,34,172,186): s.meche((x,92),(x+3,50),(x-4,2),7,3,'suie',1.8);s.meche((x,40),(x+9,30),(x+18,28),3,1,'suie',1.8)
    s.pose(yy>66,'mousse',1.8+1.2*(np.sin(yy*1.6+np.sin(xx*.14+f*math.pi/4)*2)>.75),0);return s
def hydra(f,h=0):
    s=Toile(W,H);c='verre';v='peste'
    N=[((104,40),(108,28),(110,10),1,.66,.1),((86,44),(54,50),(48,30),-1,.66,.1),((104,30),(150,40),(176,18),1,.8,.2),((90,30),(44,44),(20,20),-1,.8,.2),((98,40),(120,26),(128,6),1,.8,-.1),((92,40),(76,24),(64,8),-1,.8,-.1),((110,56),(150,66),(172,50),1,1.,.1),((84,56),(46,70),(26,50),-1,1.,.1)]
    for i,(a,b,e,sx,k,an) in enumerate(N): 
        d=2*S(f,i*1.3);e=(e[0]-sx*8*k,e[1]+d+6);corps(s,[(96,100),((96+a[0])/2,a[1]+34),b,e],8 if i>5 else 6.5,6.5 if i>5 else 5,c,v,sx,ton=-.5 if i<6 else 0);tete(s,e[0]+sx*4,e[1],k*(1.05 if i>5 else .95),sx,c,an,.2 if h else .55+.25*S(f,i),None,'braise','lin','mousse',h,ton=-.3 if i<6 else 0)
    d=1.5*S(f,.5);corps(s,[(98,112),(108,84),(114,60),(100,40+d),(86,38+d)],13,10,c,v,-1,crete_='mousse')
    tete(s,82,42+d,1.6,-1,'or',.1,.2 if h else .8+.12*S(f),None,'rouge','lin','or',h);return s
def marais(s,f): 
    ecume(s,f,'mousse',88,7)
    for x in(8,14,60,132,180): s.meche((x,100),(x+1,88),(x+3,74+4*math.sin(x)),2.4,1,'mousse',2.8);s.forme([(x+1.5,72+4*math.sin(x)),(x+4.5,72+4*math.sin(x)),(x+4,80+4*math.sin(x)),(x+1.5,80+4*math.sin(x))],'brun',2,amb=2)
def rien(s,f): pass
BETES={'jormungand':(jormungand_f,jormungand,ecume),'fenrir':(fenrir_f,fenrir,rien),'fafnir':(fafnir_f,fafnir,tresor),'nidhogg-reborn':(nidhogg_f,nidhogg,rien),'python':(python_f,python,rien),'hydra':(hydra_f,hydra,marais)}
def compose(D,k,f,h=0):
    import bb
    bb.CL.update(f=f,n=0);F,C,V=D[k];s=F(f);p=C(f,h);m=np.roll(p.a,(int(2*Z),int(4*Z)),(0,1))&~p.a;s.c[m]=(s.c[m]*.55).astype(np.uint8)
    if h: 
        e=p.a;s.c[e]=np.clip(p.c[e]*.55+np.array([255,235,215])*.45,0,255).astype(np.uint8)
    else: s.c[p.a]=p.c[p.a]
    V(s,f);return s.c
if __name__=='__main__':
    import sys
    from concurrent.futures import ProcessPoolExecutor as E
    K=list(BETES);S_=Image.new('RGB',(2*W*4+8,3*(H*4+8)))
    for i,k in enumerate(K): S_.paste(Image.fromarray(compose(BETES,k,1)).resize((W*4,H*4),0),(i%2*(W*4+8),i//2*(H*4+8)))
    S_.save('betes.png')
