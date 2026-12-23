"""outils communs aux boss : decors, serpents, tetes"""
from px import *
W,H=192,100
SH=(int(round(H*Z)),int(round(W*Z)));_iy,_ix=np.mgrid[0:SH[0],0:SH[1]];yy,xx=(_iy+.5)/Z,(_ix+.5)/Z
_B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47
BB=_B[_iy%4,_ix%4]
R['violet']=hx('0e0718 27104a 45207c 6c38b0 9c62da c89cf0 f0dcff')
R['givre']=hx('08101e 1a3050 30587e 5488ac 88b8d0 c0e2ea ffffff')
R['ecume']=hx('04121a 0a3040 125064 1c7a8a 3cacb0 84dcd2 e0fff4')
R['loup']=hx('08090f 171a26 2a3040 444c60 66708a 98a4b8 dce4ec')
R['mousse']=hx('080e08 16240e 2c4218 4a6622 748e34 a8bc58 dce69c')
R['mort']=hx('0a0c12 242c34 40505a 64787e 8ea2a0 bccac0 eaf0e0')
R['suie']=hx('060406 160c0e 2a1614 44221a 68341f 965028 d08040')
R['lionne']=hx('120806 42200e 74401a a86a2a d49a48 f2c878 fff0c0')
R['peste']=hx('0a0a06 24200a 443c10 6e621c 9c8e30 ccbe5c f4ecaa')
R['aile']=hx('08060c 1a1220 2e1e34 4a304a 6c4a64 966e84 c8a4b0')
R['argent']=hx('0d0e16 2c3344 50596c 808c9c b0bcc6 dde4e6 ffffff')
R['claire']=hx('1c1012 66403f ac776c dcab98 f3d3c1 fceadf fffcf8');R['pale']=hx('14100f 443832 7e6a60 b09a8c d2bfb0 eaddd0 fbf6ee');R['ebene']=hx('0a0608 29160f 4f2d1d 774830 9c6843 c28f60 e6bd92');R['mate']=hx('120a08 40261a 76492d a87247 cc9764 e6bc8a f9dfb6')
R['hale']=hx('160b0c 4c2a24 86493a b87d5c d8a47c efc8a2 fde8cc')
def rr(n): return np.random.default_rng(n)
def ciel(r,bas=5.,haut=1.4,hor=66,x0=None,rx=90,k=2.5):
    s=Toile(W,H);s.a[:]=True;t=haut+(bas-haut)*np.clip(yy/hor,0,1)**1.3
    if x0 is not None: t=haut+k*np.clip(1-np.hypot((xx-x0[0])/rx,(yy-x0[1])/(rx*.7)),0,1)*1.5
    s.pose(yy>0,r,np.clip(t+BB*.9,1,6),0);return s
def crete(s,y,amp,r,t,seed,n=12,fin=3):
    g=rr(seed);X=xx[0];l=y-amp*np.interp(X,np.linspace(0,W,n),g.random(n))-fin*np.interp(X,np.linspace(0,W,n*5),g.random(n*5));m=yy>l[None,:];s.pose(m,r,t+1.2*(yy-l[None,:]<1.3)+BB*.4,0);return m
def sol(s,y,r,t=3.2,seed=3,l=5):
    g=nd.gaussian_filter(rr(seed).random(SH),(.5*Z,l*Z));g=(g-g.mean())/g.std();m=yy>y;s.pose(m,r,np.where(yy<y+1.4,t+1.4,t-.03*(yy-y))+g*.5,1)
def etoiles(s,n,ym,r='lin',seed=8):
    for a,b,c in rr(seed).random((n,3)): s.px([int(a*W)],[int(b*ym)],R[r][5 if c>.6 else 3])
def halo(s,x,y,rx,ry,col,k):
    d=np.clip(1-np.hypot((xx-x)/rx,(yy-y)/ry),0,1);n=np.floor(d*5+BB*.8+.3).clip(0,5)/5*k;s.c=np.clip(s.c+n[...,None]*np.array(col)*(.35+s.c/255*1.3),0,255).astype(np.uint8)
def disque(s,x,y,r,ra,t=5.4): m=(xx-x)**2+(yy-y)**2<r*r;s.pose(m,ra,np.full(SH,t)-1*((xx-x-r*.3)**2+(yy-y-r*.2)**2<(r*.3)**2),0)
def flammes(s,x0,x1,y,h,f,n=9,seed=1,r='braise'):
    g=rr(seed)
    for c in range(2):
        for k in range(n):
            x=x0+(x1-x0)*(k+.5)/n;ph=f*math.pi/2+k*2.3+c;hh=h*(.55+.45*g.random())*(1-.4*c)*(1+.16*math.sin(ph));w=(x1-x0)/n*(1.3-.4*c)
            s.meche((x,y+2),(x+4*math.sin(ph+1),y-hh*.5),(x+3*math.sin(ph),y-hh),w,1,r,(2.2 if k%2 else 3) if not c else 4.8,0)
def braises(s,n,f,r='braise',seed=9,ym=96,sens=-1):
    for k,(a,b,c) in enumerate(rr(seed).random((n,3))):
        u=(f/8*(1 if c>.5 else 2)+b)%1;y=ym*(1-u) if sens<0 else ym*u;s.px([a*W+3*math.sin(u*9+k)],[y],R[r][4+int(c*3)])
def spl(P,n=160):
    P=[np.array(p,float) for p in P];N=len(P);o=[]
    for t in np.linspace(0,N-1.0001,n):
        i=int(t);u=t-i;a,b,c,d=[P[min(max(j,0),N-1)] for j in(i-1,i,i+1,i+2)];o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.array(o)
def corps(s,P,w0,w1,r,ventre=None,cote=1,ecail=True,amb=1.9,crete_=None,n=170,ton=0):
    """corps de serpent ; ventre = rampe, cote = cote du ventre"""
    Q=spl(P,n);T=np.linspace(0,1,n);d2=np.full(SH,1e9);ix=np.zeros(SH,int)
    for i,q in enumerate(Q):
        w=w0+(w1-w0)*T[i];d=np.hypot(xx-q[0],yy-q[1])/max(w,.6);m=d<d2;d2[m]=d[m];ix[m]=i
    m=d2<1;D=np.gradient(Q,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-6;Nn=np.stack([-D[:,1],D[:,0]],1)
    W_=w0+(w1-w0)*T;u=((xx-Q[ix,0])*Nn[ix,0]+(yy-Q[ix,1])*Nn[ix,1])/np.maximum(W_[ix],.6)
    L=np.cumsum(np.r_[0,np.hypot(*np.diff(Q,axis=0).T)])[ix]
    lx=-(Nn[ix,0]*.55+Nn[ix,1]*.75);t=amb+1.2+1.9*u*lx+1.5*(np.sqrt(np.clip(1-u*u,0,1))-.6)+ton
    if ecail:
        nr=4 if w0<6 else 6;q=(np.arcsin(np.clip(u,-.999,.999))/math.pi+.5)*nr;rg=np.floor(q);v=L/(1.9+.09*w0)+.5*(rg%2);fx=v-np.floor(v)-.5;fy=q-rg-.5;dd=np.hypot(fx,fy);t=t+np.where(dd>.5,-1.05,np.where((fx+fy<-.2)&(dd<.42),.7,0))*(np.abs(u)<.93)
    if crete_:
        for i in range(6,n-4,7):
            p=Q[i]-Nn[i]*W_[i]*cote*.85;e=W_[i]*.75;s.meche(p,p-Nn[i]*cote*e*.6-D[i]*e*.4,p-Nn[i]*cote*e*1.1-D[i]*e,max(2,W_[i]*.6),1,crete_,2.8)
    s.pose(m,r,t,1)
    if ventre:
        v=m&(u*cote>.3);s.pose(v,ventre,t+.6-1.3*((L%5)<1.1),0)
    return Q
def tr(x,y,k,sx,a=0):
    c,q=math.cos(a),math.sin(a);return lambda P:[(x+sx*(px_*c-py*q)*k,y+(px_*q+py*c)*k) for px_,py in P]
CL={'f':1.,'n':0} # clignement : image en cours, rang du visage
def cligne(n=0): a=2.4+(n*1.9)%4.2;return a<=CL['f']<a+.55
def oeil(s,x,y,r,k=1,ferme=False):
    ferme=ferme or cligne()
    if ferme: s.ligne([(x-2.4*k,y),(x,y+.9*k),(x+2.4*k,y+.3)],R['noir'][0]);return
    dx,dy=(xx-x)/(2.7*k),(yy-y)/(1.9*k);d=dx*dx+dy*dy;s.pose(d<1,r,3.4+1.9*(1-d)+.9*(dy>.2)+.5*np.sin(np.arctan2(dy,dx)*9)*(d>.25),1);s.pose((np.abs(xx-x)<.42*k*(1-dy*dy)+.12)&(d<1),'noir',1.,0);s.pose(d>0,'noir',1.,0) if 0 else None
    s.pose(np.hypot(xx-x+.95*k,yy-y+.75*k)<.42*k,'lin',6.,0);s.pose((d<1.5)&(d>1)&(dy<-.25),'noir',1.,0)
def tete(s,x,y,k,sx,r,a=0,g=.5,cornes=None,oe='braise',ventre='lin',cr=None,ferme=False,ton=0,dents=True,langue=True,coup='or'):
    """tete de serpent/dragon de profil, museau vers +x ; g : ouverture"""
    F=tr(x,y,k,sx,a);am=2.1+ton if sx<0 else 1.9+ton
    if cr:
        for i in range(5): b=F([(-9-i*.6,-7+i*3.4),(-17-i,-10+i*4.4),(-22+i*1.5,-9+i*5)]);s.meche(*b,4.6*k,1,cr,2.8-.2*i)
    if cornes:
        for q in((-3,-7,-12,-15,-23,-15),(-6,-5,-14,-10,-22,-7)): b=F([q[:2],q[2:4],q[4:]]);s.meche(*b,4.6*k,1,cornes,3)
    G=9*g
    # machoire basse
    s.forme(F([(-9,2),(-2,4),(6,4+G*.55),(15,4+G),(18,5+G),(16,7.5+G),(6,8.5+G*.8),(-3,9+G*.3),(-10,7)]),r,5*k,amb=am-.4)
    if g>.15:
        s.forme(F([(-4,2),(8,1.5),(17,2),(15,3.4+G),(6,3.6+G*.6),(-3,4)]),'rouge',5*k,cont=0,amb=1.0,force=2.4)
        if langue: q=F([(0,4+G*.3),(10,4+G*.55),(20,3+G*.7),(24,5+G*.5),(20.5,3.6+G*.7),(24,1.6+G*.7)]);s.ligne(q[:4],R['rouge'][4]);s.ligne([q[2],q[5]],R['rouge'][4])
    # crane + museau
    mc=s.forme(F([(-11,4),(-12,-3),(-6,-9),(1,-9),(6,-5.5),(13,-4.5),(18.5,-2.6),(19.5,1),(16,3),(7,2.6),(-3,4.4)]),r,7*k,amb=am+.2,force=4.7);_c,_q=math.cos(a),math.sin(a);_u,_v=(xx-x)*sx/k,(yy-y)/k;xl,yl=_u*_c+_v*_q,-_u*_q+_v*_c
    if k>.55: ecailles(s,mc&(xl<11+1.2*np.sin(yl*2)),r,xl+20,yl+20,max(1.5,1.3/k),.8);pli(s,F([(4,1.4),(10,1),(17.6,1.2)]),r,.5*k,1);[pli(s,F([(9+2.6*i,-4.4),(9.6+2.6*i,-2.6),(9.2+2.6*i,-1)]),r,.4,1) for i in range(3)];pli(s,F([(-9,3.4),(-10,-1),(-8,-5)]),r,.6*k,1.2)
    s.forme(F([(-5,-9.4),(2,-9),(7.5,-5),(4,-4.6),(-3,-6.6)]),r,3*k,amb=am+.9)
    if dents:
        n=5
        for i in range(n):
            u=3+i*3.1;b=F([(u,2.4),(u+.4,4),(u+.6,2.4+(4.6 if i in(3,4) else 3.)*min(1,.5+g))]);s.meche(*b,1.9*k,.6,'lin',4.6,1 if k>1 else 0)
            if g>.3: b=F([(u,5+G*(.35+.13*i)),(u+.4,3+G*(.35+.13*i)),(u+.6,2.2+G*(.35+.13*i))]);s.meche(*b,1.7*k,.6,'lin',4,0)
    q=F([(16.5,-2)])[0];s.px([q[0],q[0]+sx],[q[1],q[1]],R['noir'][0])
    q=F([(1.4,-3.4)])[0];oeil(s,q[0],q[1],oe,max(.8,k*.9),ferme);s.ligne(F([(-3,-6.6),(1,-5.6),(5.5,-3.6)]),R[r][0] if isinstance(r,str) else r[0])
def visage_roc(s,cx,cy,k,r,oe='braise',ferme=False,gueule=.4,ton=0,larg=1.,sourcil=None,dents='lin',cyclope=False,nez=1.,hum=None,cle=''):
    """grande tete de geant de face, k=1 : 34 px de large"""
    hum=r in('hale','chair','terre','cuir','peau') if hum is None else hum;ferme=ferme or cligne(CL['n']);CL['n']+=1
    from visages import fiche;v=fiche(cle);fw,fp,fm,fc,fl=v['fo_'];nez=nez*v['nw'];ew,eh,nl,bt,es=v['ew'],v['eh'],v['nl'],v['bt'],v['es'];bi=v['bi']
    P=R[r];F=lambda q:[(cx+a*k*larg,cy+b*k) for a,b in q];M=lambda q:[(-a,b) for a,b in q][::-1]
    s.forme(F([(-13*fw,-17),(0,-20),(13*fw,-17),(17*fw,-7),(16*fp,4),(12*fm,14*fl),(6*fc,20*fl),(-6*fc,20*fl),(-12*fm,14*fl),(-16*fp,4),(-17*fw,-7)]),r,13*k,amb=2.1+ton,force=4.3)
    for sx in(1,-1):
        G=(lambda q:q) if sx>0 else M;t=ton+(.35 if sx<0 else -.35)
        s.forme(F(G([(8,3),(14*fp,1),(14.5*fp,6),(10*fm,12*fl),(7,9)])),r,4*k,cont=0,amb=2.6+t,force=3.6)
        if not cyclope:
            s.forme(F(G([(2.4,-4.6),(12.5,-7),(13.4,-1),(8,2.4),(3,1)])),r if hum else 'noir',3,cont=0,amb=1.7+ton if hum else .8,force=1)
            x,y=cx+sx*(7.6+es*.6)*k*larg,cy-1.4*k
            if ferme: s.ligne([(x-3*k,y),(x+3*k,y)],P[2])
            else:
                m=(((xx-x)/(3.5*ew*k*larg))**2+((yy-y)/(1.75*eh*k))**2<1);s.pose(m,'lin',4.8,1) if hum else s.pose(m,oe,4.+1.6*((xx-x)**2+(yy-y)**2<(1.6*k)**2),0);d=np.hypot(xx-x,yy-y)/k;(s.pose(m&(d<1.7),oe,3.6,0),s.pose(m&(d<.75),'noir',1.,0)) if hum else 0;s.px([x-.5],[y-.5],R['lin'][6])
            s.forme(F(G([(1.2,-4+bi*.6),(6,-7.4-(bt-1)*2),(14.6,-10.6-bi*.6-(bt-1)*2),(15,-6.6-bi*.6),(8,-4.4),(2.6,-1.4+bi*.6)])),sourcil or r,3*k,amb=2.9+t,force=3.8)
    if cyclope:
        s.forme(F([(-9,-5),(0,-10),(9,-5),(6,0),(0,2),(-6,0)]),'noir',3,amb=1,force=1)
        if ferme: s.ligne(F([(-7,-3),(0,-1.6),(7,-3)]),P[2])
        else:
            m=((xx-cx)/(6.6*k))**2+((yy-(cy-4*k))/(5*k))**2<1;s.pose(m,'lin',s.vol(m,5,amb=3),0);m=(xx-cx)**2+(yy-(cy-4*k))**2<(3.4*k)**2;s.pose(m,oe,s.vol(m,4,amb=2.4),1);m=(xx-cx)**2+(yy-(cy-4*k))**2<(1.4*k)**2;s.pose(m,'noir',np.full(SH,1.),0);s.px([cx-1.6*k],[cy-5.4*k],R['lin'][6])
        s.forme(F([(-14,-6),(-8,-12.6),(0,-14.6),(8,-12.6),(14,-6),(8,-8.6),(0,-10.4),(-8,-8.6)]),sourcil or r,3*k,amb=2.8+ton)
    if k>.55:
        for i in range(3): pli(s,F([(-10+i*1.6,-14.6+2.1*i),(-4,-15.8+2.4*i),(0,-14.9+2.4*i),(4,-15.8+2.4*i),(10-i*1.6,-14.6+2.1*i)]),r,.55*k,1)
        for sx in(-1,1):
            G=(lambda q:q) if sx>0 else M;pli(s,F(G([(5,5),(8.4,8.6),(8.8,12.4)])),r,.6*k,1.3);pli(s,F(G([(4,2.6),(8,3.8),(12.4,1.8)])),r,.5*k,1.1);pli(s,F(G([(5,4),(8,5.2),(11,4)])),r,.4*k,.8);[pli(s,F(G([(13.6,-1+i*1.2),(16,-2.4+i*2.2)])),r,.4*k,1) for i in range(3)];pli(s,F(G([(10,10),(12,13)])),r,.4*k,.8)
        module(s,(((xx-cx)/(15*k*larg))**2+((yy-cy)/(18*k))**2<1)&(bruit(11,.5,.5,SH)>1.9),r,-1)
    s.forme(F([(-2.4*nez,-3),(2.4*nez,-3),(3.2*nez+v['nx']*1.4,4),(4.6*nez,8+nl*.5),(0,9.6+nl*.7),(-4.6*nez,8+nl*.5),(-3.2*nez+v['nx']*1.4,4)]),r,3.4*k,cont=0,amb=2.8+ton,force=4)
    s.px(*zip(*[(cx+a*k*nez,cy+8.4*k) for a in(-2.6,2.2)]),P[1]);s.ligne(F([(4.8*nez,5),(5*nez,8),(1,10)]),P[2])
    s.forme(F([(-6.6*larg,11.4),(-3,10.2),(0,10.9),(3,10.2),(6.6*larg,11.4),(4,12.6),(-4,12.6)]),r,2*k,cont=0,amb=1.9+ton) if k>.55 and gueule>0 else None
    if gueule>0:
        g=gueule*7;s.forme(F([(-7,12),(0,11),(7,12),(6.4,13+g),(0,14+g),(-6.4,13+g)]),'noir',4,amb=1,force=1)
        t=np.abs(xx-cx)<5.8*k;j=np.abs(((xx-cx)/(1.9*k))%1-.5)>.42;s.pose(t&~j&(yy>cy+11.9*k)&(yy<cy+13.6*k),dents,4.6,0);s.pose(t&~j&(yy>cy+(11.8+g)*k)&(yy<cy+(13+g)*k),dents,3.8,0) if g>3 else 0
        for sx in(): s.meche((cx+sx*5*k,cy+(13+g)*k),(cx+sx*5.4*k,cy+(11+g*.5)*k),(cx+sx*5*k,cy+10.6*k),2.2*k,.7,dents,4.6,0)
    else: s.ligne(F([(-6,13),(0,12.4),(6,13)]),P[1])
def visage(s,cx,cy,k,r,oe='braise',ferme=False,gueule=.4,ton=0,larg=1.,sourcil=None,dents='lin',cyclope=False,nez=1.,hum=None,cle=''):
    """grande tete de geant de face, k=1 : 34 px de large ; dessinee par visages.tete_px"""
    if cyclope or r not in('hale','chair','cuir','terre','peau') or cle in('mokkurkalfi','tityos'): return visage_roc(s,cx,cy,k,r,oe,ferme,gueule,ton,larg,sourcil,dents,cyclope,nez,hum,cle)
    from visages import fiche,minois
    if hum is None: hum=r in('hale','chair','terre','cuir','peau')
    so=sourcil or {'givre':'ecume','suie':'noir','pierre':'pierre','bronze':'bronze','lin':'nuit'}.get(r,'noir')
    minois(s,cx,cy,k*1.14,r,oe,lev='terre' if hum else 'rouge',so=so,ferme=ferme,dur=1.9 if k>.5 else 1,masc=1.2,v=fiche(cle or 'g'+str(int(cx))),ouverte=gueule>.45,cou=0,lueur=not hum,cyclope=cyclope)
def voile_aile(s,P,r,ton=0,os='suie'):
    """aile de chauve-souris : P[0] epaule, P[1] poignet, puis pointes"""
    o,p=P[0],P[1];B=[o,p]
    for i in range(2,len(P)):
        B.append(P[i])
        if i+1<len(P): a,b=np.array(P[i]),np.array(P[i+1]);B.append(tuple((a+b)/2*.82+np.array(p)*.18))
    s.forme(B,r,10,lisse=False,amb=1.9+ton,force=3.2,grain=.2)
    for q in P[2:]: s.meche(p,((p[0]+q[0])/2+1,(p[1]+q[1])/2-3),q,3,1,os,2.8)
    s.meche(o,((o[0]+p[0])/2,(o[1]+p[1])/2-2),p,5,3.4,os,3.2,1,False);s.meche(p,(p[0],p[1]-3),(p[0]+(2 if p[0]>o[0] else -2),p[1]-7),3,1,'lin',3.6)
