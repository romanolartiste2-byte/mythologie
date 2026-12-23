import numpy as np, math, os
Z=float(os.environ.get('PXZ',2)) # finesse : pixels par unite de dessin
QZ=max(1,int(round(Z)))
from PIL import Image, ImageDraw
from scipy import ndimage as nd
hx=lambda s:[tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in s.split()]
R={ # rampes : contour, puis sombre -> clair
'peau':hx('0d0a12 3a2c3a 5e4a56 877078 b39c9a d8c6bc f4e8da'),
'chair':hx('1a0c0e 5a2c2c 98594c c98b72 e8b596 f8d6ba fff0e0'),
'roux':hx('120707 3c0f0e 6a1e12 9a3816 c85c1e ea8c34 ffc868'),
'brun':hx('0c0708 24120f 3e2016 5f3320 85502e b0774a d8a878'),
'cuir':hx('0c0708 2a1414 47201c 6c3426 965034 c07a4e e4ae7c'),
'rouge':hx('10060a 3a0c18 641424 921f2c c03a38 e4684c ffa67c'),
'fer':hx('0a0b10 242a36 414c5c 687888 98a8b4 ccd8dc ffffff'),
'or':hx('120a06 4a2410 804614 b87420 e4a830 ffd860 fff6b8'),
'fourrure':hx('0a0708 1c1216 30201f 49322b 684a3c 8e6c56 b89a80'),
'braise':hx('3a0606 8a1408 d03a0c ff7418 ffae30 ffe070 fffbd8'),
'glace':hx('06222e 0c5468 1690a4 36c8d4 7cecec c4fcf8 ffffff'),
'bleu':hx('080a18 121c40 1c2f66 2c4a90 4870bc 789edc b8d4f8'),
'lin':hx('120e18 4a4458 746c80 a29aa4 ccc4c0 ece6da ffffff'),
'plume':hx('14121e 5a5c78 868ca6 b0b8c8 d6dce2 f2f4f2 ffffff'),
'bronze':hx('0e0806 3c200e 66380f 965a1a c88a30 f0c05a fff0a8'),
'bois':hx('0c0808 1a1110 281a16 38251c 4a3224 5e412c 785638'),
'pierre':hx('0c0b10 1a1a22 282932 383a44 4c4e58 646670 82848c'),
'marbre':hx('10122a 2a3052 434b72 636c92 8a92b2 b4bacc dfe2ea'),
'nuit':hx('070914 0a1022 101a34 18274a 243862 34507e 4c6c9a'),
'mer':hx('060a18 0a1830 0e2442 143458 1e4a70 346c8c 78a8b8'),
'terre':hx('100806 3a170e 662a16 94421e be6430 dc8c4c f4bc80'),
'verre':hx('06120e 0e3426 165a3c 24885a 4cb884 90e0b0 e8fff0'),
'noir':hx('07060a 121018 1e1b26 2e2a38 443e4e 645c6c 8c8494'),
}
def boite(m,p,sh):
    a=np.flatnonzero(m.any(1));b=np.flatnonzero(m.any(0))
    return None if not len(a) else (slice(max(0,a[0]-p),min(sh[0],a[-1]+p+1)),slice(max(0,b[0]-p),min(sh[1],b[-1]+p+1)))
class Toile:
    """coordonnees en unites de dessin ; tableaux en pixels (Z fois plus fins)"""
    def __init__(s,W,H): s.W,s.H=W,H;s.PW,s.PH=int(round(W*Z)),int(round(H*Z));z=(s.PH,s.PW);s.c=np.zeros(z+(3,),np.uint8);s.a=np.zeros(z,bool);s.g=np.zeros(z,bool);s.rng=np.random.default_rng(7);s.om=1
    def masque(s,pts,lisse=True):
        k=6;P=np.array(pts,float)
        if lisse and len(P)>2:
            A,B,C,D=np.roll(P,1,0),P,np.roll(P,-1,0),np.roll(P,-2,0);t=np.linspace(0,1,10,False)[None,:,None];A,B,C,D=[q[:,None] for q in(A,B,C,D)]
            P=(.5*(2*B+(C-A)*t+(2*A-5*B+4*C-D)*t*t+(3*B-A-3*C+D)*t**3)).reshape(-1,2)
        o=np.zeros((s.PH,s.PW),bool);Q=P*Z;x0,y0=np.maximum(np.floor(Q.min(0)).astype(int)-1,0);x1,y1=np.minimum(np.ceil(Q.max(0)).astype(int)+1,(s.PW,s.PH))
        if x1<=x0 or y1<=y0: return o
        im=Image.new('L',(int(x1-x0)*k,int(y1-y0)*k));ImageDraw.Draw(im).polygon([((p[0]-x0)*k,(p[1]-y0)*k) for p in Q],fill=255)
        o[y0:y1,x0:x1]=np.asarray(im).reshape(y1-y0,k,x1-x0,k).mean((1,3))>127;return o
    def pose(s,m,r,ton,cont=1,sel=0):
        """ton : indice 1..6 par pixel ; ombre portee sous les formes a contour"""
        rn=r if isinstance(r,str) else '';r=R[r] if isinstance(r,str) else r;b=boite(m,int(4*Z),m.shape)
        if b is None: return
        mb=m[b];cb,ab=s.c[b],s.a[b];ton=np.broadcast_to(ton,m.shape)[b]
        if cont and Z>1 and s.om:
            for d,f in((3,.86),(2,.8),(1,.74)): e=np.zeros_like(mb);q=int(round(d*Z*.55));e[q:,q//2+1:]=mb[:-q,:-(q//2+1)] if q else mb;e&=~mb&ab;cb[e]=(cb[e]*f).astype(np.uint8)
        if cont:
            e=nd.binary_dilation(mb,structure=np.ones((3,3)) if cont==2 else None)&~mb;cb[e]=r[0] if cont!=3 else r[1];ab|=e
        t=np.clip(np.rint(ton),1,6).astype(int);cb[mb]=np.array(r,np.uint8)[t[mb]];ab|=mb;s.c[b]=cb;s.a[b]=ab
    def vol(s,m,ray=6,lum=(-.55,-.7,.55),amb=2.,force=4.2,grain=0,rebond=.8,mat=None):
        o=np.full(m.shape,2.);b=boite(m,2,m.shape)
        if b is None: return o
        q=m[b];d=nd.distance_transform_edt(np.pad(q,1))[1:-1,1:-1]/Z;u=np.clip(d/ray,0,1);h=np.sqrt(np.clip(1-(1-u)**2,0,1))*ray;h=nd.gaussian_filter(np.where(q,h,0),.62*Z)
        gy,gx=np.gradient(h);n=np.dstack([-gx*Z,-gy*Z,np.ones_like(h)*.8]);n/=np.linalg.norm(n,axis=2,keepdims=True);l=np.array(lum)/np.linalg.norm(lum)
        k=(n@l);t=amb-1+force*np.clip(k,0,1)+rebond*np.clip(n@np.array([.8,.35,.1]),0,1)*(k<.25)
        if grain: t=t+grain*(nd.gaussian_filter(s.rng.random(q.shape),.7)-.5)*4
        if mat and Z>1: t=t+matiere(mat,b,s)
        o[b]=t;return o
    def forme(s,pts,r,ray=6,lisse=True,cont=1,**k):
        m=s.masque(pts,lisse);s.pose(m,r,s.vol(m,ray,mat=r if isinstance(r,str) else None,**k),cont);return m
    def meche(s,a,b,c,w0,w1,r,base=2.2,cont=1,pointe=True):
        """meche courbe effilee : cote gauche clair, cote droit sombre, brins visibles"""
        a,b,c=[np.array(q,float) for q in(a,b,c)];N=20;T=np.linspace(0,1,N);P=((1-T)**2)[:,None]*a+(2*T*(1-T))[:,None]*b+(T*T)[:,None]*c
        D=np.empty_like(P);D[1:-1]=P[2:]-P[:-2];D[0]=P[1]-P[0];D[-1]=P[-1]-P[-2];Nn=np.stack([-D[:,1],D[:,0]],1)/(np.hypot(D[:,0],D[:,1])+1e-6)[:,None];w=(w0+(w1-w0)*T+.35*w0*np.sin(math.pi*T))[:,None]
        m=s.masque(np.concatenate([P+Nn*w/2,(P-Nn*w/2)[::-1]]),False);lb,nb=nd.label(m,np.ones((3,3)))
        if nb>1: m=lb==1+np.argmax(nd.sum(m,lb,range(1,nb+1)))
        if not m.any(): return m
        yy,xx=np.nonzero(m);X=np.stack([(xx+.5)/Z,(yy+.5)/Z],1);j=((X[:,None]-P[None])**2).sum(2).argmin(1);n=Nn[j];u=((X-P[j])*n).sum(1)/(max(w0,1)/2);lx=-.6*n[:,0]-.75*n[:,1]
        v=base+1.5*u*lx+1.3*np.sin(math.pi*np.minimum(1,T[j]*1.25))-1.*T[j]
        if Z>1 and w0>3.4: v=v+.62*np.sin(u*(2.1+.55*w0)+a[0]*1.7+a[1])*np.clip(1.25-abs(u)*.6,0,1)
        t=np.zeros(m.shape);t[yy,xx]=v;s.pose(m,r,t,cont);return m
    def px(s,x,y,col,k=None):
        k=k or QZ
        for (i,j) in ([(x,y)] if np.isscalar(x) else zip(x,y)):
            i,j=int(math.floor(i*Z+1e-6)),int(math.floor(j*Z+1e-6))
            if 0<=j<s.PH and 0<=i<s.PW: s.c[j:j+k,i:i+k]=col;s.a[j:j+k,i:i+k]=True
    def ligne(s,pts,col,l=None):
        im=Image.new('L',(s.PW,s.PH));ImageDraw.Draw(im).line([(p[0]*Z,p[1]*Z) for p in pts],fill=255,width=l or max(1,int(round(Z*.75))));m=np.asarray(im)>0;s.c[m]=col;s.a|=m
    def texte(s,x,y,art,pal):
        """pixels poses a la main ; '.' transparent"""
        for j,l in enumerate(art.strip('\n').split('\n')):
            for i,ch in enumerate(l):
                if ch not in ' .': s.px(x+i,y+j,pal[ch])
    def vue(s,k=6,fond=(74,72,68)):
        o=np.where(s.a[...,None],s.c,np.array(fond,np.uint8)).astype(np.uint8);return Image.fromarray(o).resize((int(s.W*k),int(s.H*k)),0)
_BR={}
def bruit(n,sy,sx,sh):
    """bruit fixe d'une image a l'autre, donc sans scintillement"""
    q=(n,sy,sx,sh)
    if q not in _BR: g=nd.gaussian_filter(np.random.default_rng(n).random(sh),(sy*Z,sx*Z));_BR[q]=(g-g.mean())/g.std()
    return _BR[q]
def matiere(r,b,s):
    """grain propre a chaque matiere"""
    sh=(s.PH,s.PW)
    if r in('fer','argent','or','bronze'): return .28*bruit(1,.3,2.2,sh)[b]+.9*(bruit(2,.25,.9,sh)[b]>2.3)
    if r in('pierre','marbre','givre','glace'): g=bruit(3,.5,.5,sh)[b];e=bruit(4,1.6,1.6,sh)[b];q=.55 if r in('givre','glace') else 1;return q*(.32*g-1.1*(abs(e)<.045)+.7*((e>.045)&(e<.1)))
    if r in('loup','lionne','fourrure','suie'): g=bruit(12,.95,.3,sh)[b];return .34*g-.8*(g<-1.9)+.6*(g>2)
    if r in('bois','brun'): g=bruit(5,2.6,.35,sh)[b];return .5*g-.6*(g<-1.5)
    if r in('lin','rouge','bleu','violet','verre','mousse','noir','nuit','aile'): return .2*bruit(6,.3,.3,sh)[b]
    if r in('chair','claire','pale','ebene','mate'): return .07*bruit(8,1.8,1.8,sh)[b]
    if r in('peau','chair','hale','cuir','terre','mort'): return .13*bruit(7,.4,.4,sh)[b]+.13*bruit(8,1.8,1.8,sh)[b]
    return .25*bruit(9,.4,.4,sh)[b]
def capsule(a,b,ra,rb,n=10):
    a,b=np.array(a,float),np.array(b,float);d=b-a;t=math.atan2(d[1],d[0]);o=[]
    for i in range(n+1): u=t+math.pi/2+math.pi*i/n;o.append(a+ra*np.array([math.cos(u),math.sin(u)]))
    for i in range(n+1): u=t-math.pi/2+math.pi*i/n;o.append(b+rb*np.array([math.cos(u),math.sin(u)]))
    return o
def arc(cx,cy,rx,ry,a0,a1,ep,n=14):
    """bande en arc (degres), epaisseur ep vers l'interieur"""
    e=[];i=[]
    for k in range(n+1):
        u=math.radians(a0+(a1-a0)*k/n);e.append((cx+rx*math.cos(u),cy+ry*math.sin(u)));i.append((cx+(rx-ep)*math.cos(u),cy+(ry-ep)*math.sin(u)))
    return e+i[::-1]
def module(s,m,r,dt):
    """eclaircit ou assombrit d'un ou plusieurs tons ce qui est deja peint avec la rampe r"""
    r=np.array(R[r] if isinstance(r,str) else r,np.int32);b=boite(m,0,m.shape)
    if b is None: return
    c=s.c[b].astype(np.int32);cle=c@np.array([65536,256,1]);k=r@np.array([65536,256,1]);mb=m[b];d=np.broadcast_to(dt,m.shape)[b];n=np.full(cle.shape,-1)
    for i in range(1,7): n[cle==k[i]]=i
    q=mb&(n>0);n=np.clip(np.rint(n+d),1,6).astype(int);s.c[b][q]=r[n[q]].astype(np.uint8)
def trait(s,pts,ep=.5):
    """masque d'un trait fin en unites de dessin"""
    im=Image.new('L',(s.PW,s.PH));ImageDraw.Draw(im).line([(p[0]*Z,p[1]*Z) for p in pts],fill=255,width=max(1,int(round(ep*Z))));return np.asarray(im)>0
def pli(s,pts,r,ep=.5,f=1.3):
    """ride ou pli : un creux sombre borde d'un clair"""
    m=trait(s,pts,ep);module(s,m,r,-f);module(s,np.roll(m,(max(1,int(ep*Z)),0),(0,1))&~m,r,.8)
def ecailles(s,m,r,xl,yl,t=2.4,f=.9):
    """ecailles en quinconce ; xl,yl : coordonnees locales"""
    c=np.floor(xl/t);v=yl/t*1.15+.5*(c%2);fx=xl/t-c-.5;fy=v-np.floor(v)-.5;d=np.hypot(fx*1.05,fy);module(s,m,r,np.where(d>.5,-1.2*f,np.where((fx+fy<-.22)&(d<.42),.8*f,0)))
