"""Etal d'Inari : sanctuaire, torii sur la colline, rizieres. python3 scene_inari.py dossier"""
import sys
from inari import *
W,H=320,137
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
yy,xx=np.mgrid[0:H,0:W]
def torii(s,x,y,h,ton=2.6,cont=1):
    """portique : (x,y) = sol, h = hauteur"""
    e=max(1,h*.09);l=h*.36
    for sx in(-1,1): s.forme([(x+sx*l*.86-e/2,y-h*.92),(x+sx*l*.86+e/2,y-h*.92),(x+sx*l+e/2,y),(x+sx*l-e/2,y)],'laque',max(1.2,e*.6),lisse=False,amb=ton,cont=cont)
    s.forme([(x-l*1.15,y-h*.72),(x+l*1.15,y-h*.72),(x+l*1.15,y-h*.72+e),(x-l*1.15,y-h*.72+e)],'laque',max(1.2,e*.6),lisse=False,amb=ton,cont=cont)
    s.forme([(x-l*1.5,y-h*1.02),(x,y-h*.97),(x+l*1.5,y-h*1.02),(x+l*1.36,y-h*.97+e*1.1),(x,y-h*.94+e*1.1),(x-l*1.36,y-h*.97+e*1.1)],'laque',max(1.2,e*.7),lisse=False,amb=ton+.3,cont=cont)
    if h>16: s.ligne([(x-l*1.5,y-h*1.03),(x,y-h*.985),(x+l*1.5,y-h*1.03)],R['jais'][1])
def decor():
    s=Toile(W,H);s.a[:]=True
    # ciel de nuit, lueur prune vers l'horizon
    C=np.array(hx('0a0a1c 101230 1a1c46 2a2858 443668 6a4676 94597c'));t=np.clip(yy/92*5.2-.2*np.cos((xx-270)/60),0,6)+BAY[yy%4,xx%4]*1.;s.c[:]=C[np.clip(np.rint(t),0,6).astype(int)]
    rg=np.random.default_rng(4)
    for _ in range(46): x,y=int(rg.integers(172,318)),int(rg.integers(14,62));s.c[y,x]=[(200,204,236),(255,250,230),(120,124,176)][rg.integers(3)]
    d=np.hypot(xx-272,yy-36);m=d<14.5;s.pose(m,'soie',5.2-np.clip((xx-272+yy-36)/13,0,1.6),0);
    for x,y,r in((277,40,3.4),(268,43,2.2),(279,31,1.8)): q=np.hypot(xx-x,yy-y)<r;s.c[q&m]=R['soie'][3]
    e=(d>=14.5)&(d<18.5)&((xx+yy)%2==0);s.c[e]=(96,84,130)
    # nuages d'or en bandes, comme sur les paravents
    for x0,x1,y in((180,206,33),(192,226,37),(236,252,58)):
        s.forme([(x0,y),(x0+3,y-2),(x1-3,y-2),(x1,y),(x1-3,y+2),(x0+3,y+2)],'prune',3,cont=0,amb=2.2,force=1.6)
    # montagnes, colline
    def sol(f,r,ton): m=(yy>=f)&(xx>150);s.pose(m,r,ton,0);return m
    sol(70+6*np.sin(xx/17.)+4*np.sin(xx/7.+1),'prune',1.6+.6*(BAY[yy%4,xx%4]>.1))
    f=78+.0016*(xx-222)**2*1.6-22*np.exp(-((xx-222)/30.)**2);m=sol(f,'bleute',1+.9*(BAY[yy%4,xx%4]>.25))
    # cedres
    for x in range(176,318,5):
        y=float(78+.00256*(x-222)**2-22*math.exp(-((x-222)/30)**2))+3;h=8+rg.random()*6
        for k in range(3): s.forme([(x-3.4+k*.7,y-h*.28*k),(x,y-h*(.5+.28*k)),(x+3.4-k*.7,y-h*.28*k)],'jade',2,lisse=False,amb=.9,force=1.6,cont=1 if k==0 else 0)
    # rizieres en terrasses, reflets de lune
    for i,y in enumerate((92,98,105,113)):
        m=(yy>=y+1.6*np.sin(xx/(13+i*3.)+i*2))&(xx>150);s.pose(m,'bleute',1.8+.35*i+.9*BAY[yy%4,xx%4]+1.6*np.clip(1-np.abs(xx-272)/(10+5*i),0,1),0)
        k=np.abs(yy-(y+1.6*np.sin(xx/(13+i*3.)+i*2)))<.9;s.pose(k&(xx>150),'jade',2.2+(xx%5<2),0)
        for x in range(172+i*3,318,7-i//2):
            if rg.random()<.75: s.ligne([(x,y+4+i),(x-1,y+1+i)],R['jade'][3]);s.px([x+1],[y+2+i],R['jade'][4])
    # chemin de torii qui monte
    for x,y,h in((221,58,8),(233,67,11),(211,91,25)): torii(s,x,y,h,2.4+(24-h)*-.02)
    # ---- interieur du sanctuaire : store de bambou
    m=xx<172;s.pose(m,'cuir',1.2,0)
    s.pose((xx<166)&(yy>15),'riz',np.where(yy%3==0,1,1.6+.8*(BAY[yy%4,xx%4]>.2)+.7*np.clip(1-np.hypot((xx-92)/80,(yy-60)/60),0,1)),0)
    for x in(6,48,136,160):
        q=(xx>=x-2)&(xx<=x+2)&(yy>15);s.pose(q,'laque',1.8+.6*(xx<x),1)
    s.pose((xx<168)&(yy>=15)&(yy<25),'prune',2+.6*(BAY[yy%4,xx%4]>.1),1)
    for x in range(6,166,16): fleur(s,x,20,'or','laque',.8)
    # piliers laques, bagues d'or
    for x in(172,311):
        m=s.forme([(x-7,10),(x+7,10),(x+7,130),(x-7,130)],'laque',7,lisse=False,amb=1.7,force=4.4)
        for y in(18,92): s.forme([(x-8,y),(x+8,y),(x+8,y+5),(x-8,y+5)],'or',3,lisse=False,amb=2.2)
    # poutre et corde sacree avec ses papiers blancs
    s.forme([(-2,-3),(322,-3),(322,8),(-2,8)],'laque',5,lisse=False,amb=1.8);s.forme([(-2,7),(322,7),(322,10),(-2,10)],'or',2,lisse=False,amb=2.3)
    for x in range(184,304,5): y=13+5*math.sin((x-184)/120*math.pi);s.meche((x-2,y-2),(x+2,y),(x+6,y+3),4.6,3.4,'riz',2.8)
    for x in(196,216,236,254,293):
        y=int(16+5*math.sin((x-184)/120*math.pi));s.texte(x-4,y,'kkkkkk...\nkwwwwk...\nkwwwwkk..\nkkkwwwwk.\n..kwwwwk.\n.kkwwwkk.\nkwwwwk...\nkwwwwkkk.\nkkkwwwwwk\n..kwwwwwk\n..kkkkkkk',{'k':R['soie'][0],'w':R['soie'][5]})
    return s
def lanterne(s,x,y,g=0):
    s.ligne([(x,9),(x,y-11)],R['noir'][0]);yy_,xx_=yy,xx
    h=np.hypot((xx-x)/24,(yy-y)/24);q=(h<1)&(BAY[yy%4,xx%4]>h*1.0-.55)&(xx<166);c=s.c[q].astype(float);s.c[q]=np.clip(c*1.12+np.array([26,10,2]),0,255)
    s.forme([(x-6,y-9),(x+6,y-9),(x+9,y-3),(x+9,y+4),(x+6,y+9),(x-6,y+9),(x-9,y+4),(x-9,y-3)],'laque',7,amb=3.2,force=2.6)
    for d in(-5,-1,3,7): s.ligne([(x-8+(abs(d)>4),y+d),(x+8-(abs(d)>4),y+d)],R['laque'][3])
    m=np.hypot((xx-x)/4.5,(yy-y)/5)<1;s.pose(m,'braise',5.4,0);s.texte(x-2,y-3,'..k..\nkkkkk\n.kkk.\nk.k.k\n..k..\n..k..',{'k':R['laque'][1]})
    for y0 in(-11,9): s.forme([(x-5,y+y0),(x+5,y+y0),(x+5,y+y0+2.4),(x-5,y+y0+2.4)],'or',2,lisse=False,amb=2.2)
def comptoir(s):
    s.forme([(-3,116),(323,116),(323,126),(-3,126)],'laque',5,lisse=False,amb=2.2,force=3.8)
    for i,(x,l) in enumerate(((12,40),(80,60),(170,30),(230,70))): s.ligne([(x,119+i%2*2),(x+l,119+i%2*2)],R['laque'][5]);s.ligne([(x+20,123),(x+20+l,123)],R['laque'][2])
    s.forme([(-3,126),(323,126),(323,129),(-3,129)],'or',2,lisse=False,amb=2.4);s.pose(yy>129,'jais',1.4,1)
    for x in range(4,320,14): s.texte(x,131,'..o...o..\n.oao.oao.\no..ooo..o\n....o....',{'o':R['or'][3],'a':R['or'][5]})
def marchandises(s):
    # ballots de riz
    for x,y in((190,111),(208,111)):
        m=s.forme([(x-10,y-5),(x-7,y-7),(x+7,y-7),(x+10,y-5),(x+10,y+5),(x+7,y+7),(x-7,y+7),(x-10,y+5)],'riz',6,amb=1.9,force=4,grain=.5)
        for d in(-6,0,6): s.ligne([(x+d,y-7),(x+d,y+6)],R['laque'][3]);s.ligne([(x+d+1,y-7),(x+d+1,y+6)],R['riz'][1])
    # flacon blanc de sake et coupe
    D=0
    s.forme([(x+D,y) for x,y in((224,103),(228,103),(228.6,107),(232.6,112),(232,120),(220,120),(219.4,112),(223.4,107))],'soie',5,amb=2.4);s.forme([(222,105),(230,105),(230,107.4),(222,107.4)],'laque',2,lisse=False,amb=2.8)
    disque(s,226,114,2.2,'laque',2.8,0)
def compo(v='A',b=0,cl=0,g=0):
    s=decor();lanterne(s,150,40)
    p=inari(v,b,cl,g);h0=0
    dx=4;om=np.zeros((H,W),bool);om[3:,dx+4:dx+4+178]=p.a[:-3];s.c[om]=(s.c[om]*.45).astype(np.uint8)
    q=np.zeros((H,W),bool);q[:,dx:dx+178]=p.a;c=np.zeros((H,W,3),np.uint8);c[:,dx:dx+178]=p.c;s.c[q]=c[q]
    # le comptoir passe devant la robe, la gerbe et les mains restent devant lui
    comptoir(s);z=Toile(178,H);gerbe(z,24,g);av=np.zeros((H,W),bool);av[114:,dx:dx+40]=z.a[114:,:40];s.c[av]=np.pad(z.c,((0,0),(dx,W-dx-178),(0,0)))[av]
    marchandises(s);renard(s,276,126,.92,1,'cle',cl);renard(s,248,125,.56,1,'rouleau',cl)
    return s.c
if __name__=='__main__':
    D=sys.argv[1]
    for v in 'ABC': Image.fromarray(compo(v,g=1)).resize((1280,548),0).save(f'{D}/scene-{v}.png')
