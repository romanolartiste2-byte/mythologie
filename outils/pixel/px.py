import numpy as np, math
from PIL import Image, ImageDraw
from scipy import ndimage as nd
hx=lambda s:[tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in s.split()]
R={ # rampes : contour, puis sombre -> clair
'peau':hx('0d0a12 3a2c3a 5e4a56 877078 b39c9a d8c6bc f4e8da'),
'chair':hx('120a0c 4a2226 7a3e34 a8603f cf8a58 ecb680 ffe0b0'),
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
class Toile:
    def __init__(s,W,H): s.W,s.H=W,H;s.c=np.zeros((H,W,3),np.uint8);s.a=np.zeros((H,W),bool);s.g=np.zeros((H,W),bool);s.rng=np.random.default_rng(7)
    def masque(s,pts,lisse=True):
        k=8;P=np.array(pts,float)
        if lisse and len(P)>2:
            n=len(P);o=[]
            for i in range(n):
                a,b,c,d=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]
                for t in np.linspace(0,1,8,False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
            P=np.array(o)
        im=Image.new('L',(s.W*k,s.H*k));ImageDraw.Draw(im).polygon([tuple(p*k) for p in P],fill=255)
        return np.asarray(im).reshape(s.H,k,s.W,k).mean((1,3))>127
    def pose(s,m,r,ton,cont=1,sel=0):
        """ton : indice 1..6 par pixel"""
        r=R[r] if isinstance(r,str) else r
        if cont:
            e=nd.binary_dilation(m,structure=np.ones((3,3)) if cont==2 else None)&~m;s.c[e]=r[0] if cont!=3 else r[1];s.a|=e
        t=np.broadcast_to(np.clip(np.rint(ton),1,6).astype(int),m.shape);s.c[m]=np.array(r,np.uint8)[t[m]];s.a|=m
    def vol(s,m,ray=6,lum=(-.55,-.7,.55),amb=2.,force=4.2,grain=0,rebond=.8):
        d=nd.distance_transform_edt(np.pad(m,1))[1:-1,1:-1];u=np.clip(d/ray,0,1);h=np.sqrt(np.clip(1-(1-u)**2,0,1))*ray;h=nd.gaussian_filter(np.where(m,h,0),.8)
        gy,gx=np.gradient(h);n=np.dstack([-gx,-gy,np.ones_like(h)*.8]);n/=np.linalg.norm(n,axis=2,keepdims=True);l=np.array(lum)/np.linalg.norm(lum)
        k=(n@l);t=amb-1+force*np.clip(k,0,1)+rebond*np.clip(n@np.array([.8,.35,.1]),0,1)*(k<.25)
        if grain: t=t+grain*(nd.gaussian_filter(s.rng.random(m.shape),.7)-.5)*4
        return t
    def forme(s,pts,r,ray=6,lisse=True,cont=1,**k):
        m=s.masque(pts,lisse);s.pose(m,r,s.vol(m,ray,**k),cont);return m
    def meche(s,a,b,c,w0,w1,r,base=2.2,cont=1,pointe=True):
        """meche courbe effilee : cote gauche clair, cote droit sombre"""
        a,b,c=map(np.array,(a,b,c));T=np.linspace(0,1,14);P=[(1-t)**2*a+2*t*(1-t)*b+t*t*c for t in T];L=[];Q=[]
        for i,t in enumerate(T):
            d=P[min(i+1,13)]-P[max(i-1,0)];n=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-6);w=w0+(w1-w0)*t+.35*w0*math.sin(math.pi*t);L.append(P[i]+n*w/2);Q.append(P[i]-n*w/2)
        m=s.masque(L+Q[::-1],False);lb,nb=nd.label(m,np.ones((3,3)))
        if nb>1: m=lb==1+np.argmax(nd.sum(m,lb,range(1,nb+1)))
        if not m.any(): return m
        yy,xx=np.nonzero(m);t=np.zeros(m.shape);PP=np.array(P)
        for y,x in zip(yy,xx):
            j=np.argmin(((PP-(x+.5,y+.5))**2).sum(1));d=PP[min(j+1,13)]-PP[max(j-1,0)];n=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-6);u=np.dot(np.array((x+.5,y+.5))-PP[j],n)/(max(w0,1)/2);lx=-.6*n[0]-.75*n[1];t[y,x]=base+1.5*u*lx+1.3*math.sin(math.pi*min(1,T[j]*1.25))-1.0*T[j]
        s.pose(m,r,t,cont);return m
    def px(s,x,y,col):
        for (i,j) in ([(x,y)] if np.isscalar(x) else zip(x,y)):
            if 0<=j<s.H and 0<=i<s.W: s.c[int(j),int(i)]=col;s.a[int(j),int(i)]=True
    def ligne(s,pts,col):
        im=Image.new('L',(s.W,s.H));ImageDraw.Draw(im).line([tuple(p) for p in pts],fill=255);m=np.asarray(im)>0;s.c[m]=col;s.a|=m
    def texte(s,x,y,art,pal):
        """pixels poses a la main ; '.' transparent"""
        for j,l in enumerate(art.strip('\n').split('\n')):
            for i,ch in enumerate(l):
                if ch not in ' .': s.px(x+i,y+j,pal[ch])
    def vue(s,k=6,fond=(74,72,68)):
        o=np.where(s.a[...,None],s.c,np.array(fond,np.uint8)).astype(np.uint8);return Image.fromarray(o).resize((s.W*k,s.H*k),0)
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
