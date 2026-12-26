"""monstres caches du Japon : couleurs et decors communs (nuages d'or, pins, petales, toits). S'appuie sur les outils des monstres egyptiens"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','egypte'))
from chasse_base import *
R['jais']=hx('04040a 0a0b16 12152a 1e2440 32406a 5a70a0 a0b4d8');R['laque']=hx('140408 420a14 741422 a42630 cc423c ec6e54 ffb08c')
R['porc']=hx('1a0c12 6a3840 a06a68 d09c90 ecc6b2 fae4d2 fffaf0');R['soie']=hx('1a1420 685c78 9a8ea6 c8bec8 e8e0da faf6ec ffffff')
R['prune']=hx('0c0614 2a1440 44225e 623480 8650a2 ae7cc4 dcb4e8');R['jade']=hx('04140e 0c3c2c 166248 249070 50c09a 9ce8c8 ecfff4')
R['fleur']=hx('24080e 6a2438 a44460 d87490 f4a4b4 fcd0d4 fff4f0');R['indigo']=hx('04061a 0a1030 121c4c 1e2e70 30489a 5474c4 9cb8ec')
R['macaque']=hx('140608 4c1418 86262a bc4640 e0705c f4a488 ffdcc4');R['tanuki']=hx('0a0708 241a1a 40302c 60483c 846850 ae9474 dcc8a4')
R['tigre']=hx('120604 4c200a 8c420e c8701a ec9c34 fccc6c fff2c4');R['encre']=hx('030308 07070f 0d0d1a 161728 22253c 383e5c 6a7494')
R['platre']=hx('16120e 4c4238 746656 9c8c76 c0b096 dccfb4 f8f0dc');R['os']=hx('120c0c 4a3c34 7c6a56 aa9678 d2c09a eee2c0 fffcea')
R['silure']=hx('06080a 1a201c 30382e 4a5440 6c7656 98a07a d0d2ac');R['orage']=hx('030e10 0a2428 123c40 1c5a5a 2e8078 5cb0a0 b0e8d4')
R['wani']=hx('040c10 0c2830 16464c 24686a 3c918a 74bca8 c8ecd4');R['pourp']=hx('0a0410 200c30 38184e 562870 7c4298 a86cc0 dcb0e8')
px.matiere=(lambda f:(lambda r,b,s:f({'jais':'x','laque':'x','porc':'peau','soie':'lin','prune':'x','jade':'x','fleur':'x','indigo':'bleu','macaque':'peau','tanuki':'loup','tigre':'lionne','encre':'x','platre':'terre','os':'terre','silure':'x','orage':'bleu','wani':'cuir','pourp':'x'}.get(r,r),b,s)))(px.matiere)
def nuage_or(s,x,y,l,h=3.2,ton=0):
    """nuage de paravent : bandes a bouts ronds, bord clair, points d'or"""
    for a,b,c in((0,0,1.),(l*.3,-h*1.7,.62),(-l*.26,h*1.6,.66)):
        m=s.masque(capsule((x+a-l*c*.5,y+b),(x+a+l*c*.5,y+b),h,h),False);s.pose(m,'or',3.3+ton+BB*.5+1.2*(yy<y+b-h*.45)-1.1*(yy>y+b+h*.45)+.8*(bruit(5,.6,.6,SH)>1.5),1)
def pin(s,x,y,h,k=1.,q=1,ton=0,seed=1):
    """pin du Japon : tronc tordu, coussins d'aiguilles"""
    P=[(x,y),(x+q*5*k,y-h*.3),(x-q*2*k,y-h*.6),(x+q*6*k,y-h)]
    for i in range(3): s.forme(capsule(P[i],P[i+1],(4.2-1.1*i)*k,(3.1-1.*i)*k),'brun',3*k,amb=1.8+ton,force=4)
    g=rr(seed)
    for a,b,l in((q*8,-h*.36,13),(-q*13,-h*.62,14),(q*14,-h*.72,13),(q*3,-h*1.02,17)):
        X,Y=x+a*k,y+b;n=int(l*1.6);s.pose(((xx-X)/(l*k))**2+((yy-Y)/(4.6*k))**2<1,'mousse',2.+ton,1)
        for i in range(n): u=(i+.5)/n*2-1;w=math.sqrt(1-u*u);s.meche((X+u*l*k,Y+2.4*k*w),(X+u*l*1.03*k,Y-2*k*w),(X+u*l*1.1*k,Y-(4.6*w+1.4*g.random())*k),2.6*k,.7,'mousse',2.6+ton+.7*g.random()-.4*u,0)
def petales(n=16,seed=3,ym=104,vx=26):
    def d(s,f):
        for k,(a,b,c) in enumerate(rr(seed).random((n,3))):
            u=(b+f/8)%1;x=(a*W-vx*u+4*math.sin(u*8+k))%W;y=u*ym;m=((xx-x)/(1.7 if c>.5 else 1.2))**2+((yy-y)/(.9 if (k+f)%3 else 1.5))**2<1;s.pose(m,'fleur',4.4+(yy<y)*1.2-(c<.3),0)
    return d
def toit(s,cx,y,l,h,r='jais',ton=0,faite='or',tuiles=5.):
    """toit courbe, avant-toits releves, rangs de tuiles, faitage dore"""
    P=[(cx-l*.44,y),(cx+l*.44,y),(cx+l*.62,y+h*.55),(cx+l*1.02,y+h*.86),(cx+l*1.08,y+h*.8),(cx+l*1.02,y+h*1.08),(cx,y+h),(cx-l*1.02,y+h*1.08),(cx-l*1.08,y+h*.8),(cx-l*1.02,y+h*.86),(cx-l*.62,y+h*.55)]
    m=s.masque(P,False);v=np.clip((yy-y)/h,0,1);u=(xx-cx)/(.44+.6*v**1.6);s.pose(m,r,2.4+ton+BB*.4+1.3*(np.abs((u/tuiles)%1-.5)<.2)-.9*(np.abs((u/tuiles)%1-.5)>.42)-.7*((yy-y)%4<.8),1)
    s.forme([(cx-l*1.04,y+h*1.05),(cx,y+h*.97),(cx+l*1.04,y+h*1.05),(cx+l*1.02,y+h*1.05+2.4),(cx,y+h+2),(cx-l*1.02,y+h*1.05+2.4)],'laque',2,lisse=False,amb=2.6+ton)
    s.forme([(cx-l*.47,y-2.6),(cx+l*.47,y-2.6),(cx+l*.46,y+1),(cx-l*.46,y+1)],r,2,lisse=False,amb=2.8+ton)
    for q in(-1,1): s.meche((cx+q*l*.46,y+1),(cx+q*l*.55,y-2),(cx+q*l*.5,y-6.5),3.4,1,faite,3.2+ton)
def torii(s,cx,y,l,h,r='laque',ton=0):
    for q in(-1,1): s.forme([(cx+q*l*.36-2,y-h),(cx+q*l*.36+2,y-h),(cx+q*l*.4+2.4,y),(cx+q*l*.4-2.4,y)],r,2.4,lisse=False,amb=2.2+ton)
    s.forme([(cx-l*.44,y-h*.72),(cx+l*.44,y-h*.72),(cx+l*.44,y-h*.6),(cx-l*.44,y-h*.6)],r,2,lisse=False,amb=2.4+ton);s.forme([(cx-l*.62,y-h*1.16),(cx,y-h*1.04),(cx+l*.62,y-h*1.16),(cx+l*.56,y-h*.92),(cx,y-h*.88),(cx-l*.56,y-h*.92)],r,2.6,lisse=False,amb=2.8+ton);s.forme([(cx-l*.64,y-h*1.22),(cx,y-h*1.09),(cx+l*.64,y-h*1.22),(cx+l*.62,y-h*1.12),(cx,y-h*1.02),(cx-l*.62,y-h*1.12)],'jais',1.6,lisse=False,amb=2.4+ton)
def vagues(s,y,f,r='indigo',ton=2.2,p=9.,seuil=.8):
    """mer d'estampe : ecailles de vagues (seigaiha)"""
    m=yy>y+.7*np.sin(xx*.12+f*math.pi/4);t=np.full(SH,ton)+BB*.35
    for j in range(int((104-y)/(p*.5))+2):
        cy=y+p*.6+j*p*.5;cx=((xx+(j%2)*p/2)%p)-p/2;d=np.hypot(cx,(yy-cy)*1.15);z=(d<p*.5)&(yy<cy+.4);t=np.where(z,ton-.4+BB*.35+1.7*(np.abs(d-p*.44)<.42)+1.*(np.abs(d-p*.27)<.38),t)
    s.pose(m,r,t+1.6*(yy<y+1.6),1);return m
def lune(s,x,y,r,ra='os',h=50):
    m=np.hypot(xx-x,yy-y)<r;s.pose(m,ra,5.2-.9*((xx-x)*.5+(yy-y)*.6)/r+BB*.5,0);[s.pose(m&(((xx-x-a*r)/(c*r))**2+((yy-y-b*r)/(c*r*.8))**2<1),ra,4.2+BB*.4,0) for a,b,c in((-.3,-.2,.26),(.35,.15,.2),(-.1,.5,.17),(.3,-.45,.12))];halo(s,x,y,h,h*.8,(200,200,165),.5)
def crane(s,x,y,k,q=1,ton=0,e=1):
    """crane humain de trois quarts"""
    F=lambda P:[(x+q*a*k,y+b*k) for a,b in P]
    s.forme(F([(-9,-3),(-6,-9),(1,-11),(8,-8),(10,-1),(8,4),(7,9),(-1,9),(-3,5),(-8,3)]),'os',7*k,amb=2.4+ton,force=4.4)
    for a in(1,6.4): s.pose(((xx-x-q*a*k)/(2.3*k))**2+((yy-y+.4*k)/(2.5*k))**2<1,'noir',1,1)
    s.forme(F([(3.4,2.6),(4.8,2.6),(5,5),(3.2,5)]),'noir',1.4,cont=0,amb=.8);[s.ligne(F([(a,6.6),(a,9.6)]),R['os'][1]) for a in(0,2,4,6)]
def bonhomme(s,x,y,k,r='indigo',q=1,coiffe='chapeau',ton=0):
    """petit personnage de dos ou de profil"""
    F=lambda P:[(x+q*a*k,y+b*k) for a,b in P]
    [s.forme(F([(a-1.6,-7),(a+1.6,-7),(a+1.3,0),(a-1.3,0)]),'porc',1.6*k,lisse=False,amb=2.4+ton) for a in(-2,2)];s.forme(F([(-4,-18),(4,-18),(5.6,-5),(-5.4,-5)]),r,4*k,amb=2.6+ton);s.forme(F([(-5,-12),(5,-12),(5.2,-10),(-5.2,-10)]),'os',2*k,lisse=False,amb=2.8+ton)
    s.forme(capsule(*F([(.6,-22),(.4,-20)]),3*k,2.8*k),'porc',3*k,amb=2.8+ton)
    if coiffe=='chapeau': s.forme(F([(-7.6,-21.6),(0,-28),(8,-21.6),(0,-20.6)]),'os',4*k,lisse=False,amb=2.6+ton);[s.ligne(F([(0,-27),(a,-21.4)]),R['os'][2]) for a in(-5,-2,2,5)]
    else: s.forme(F([(-3.2,-21),(-3.4,-25),(0,-26.4),(3.4,-25),(3,-23.4),(-1,-23)]),'jais',2*k,amb=2.4+ton);s.forme(capsule(*F([(-1,-27),(-1,-28)]),1.3*k,1.2*k),'jais',1.4*k,amb=2.8+ton)
