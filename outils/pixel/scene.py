import sys
from decor import *
import brokk,hermes,njord as nj
def compo(nom,f):
    """12 images"""
    t=2*math.pi*f/12;b=1 if 3<=f<9 else 0;cl=int(f)==10
    s={'brokk':nordique,'njord':noatun}.get(nom,grecque)(f%4)
    c=s.c
    if nom=='brokk': c=halo(c,38,96,120,100,(255,120,40),.62+.08*math.sin(t*3));c=ombre(c,(xx>150)&(yy<118),.8)
    if nom=='njord': c=ombre(c,(xx>161)&(yy<118),.88)
    s.c=c
    # ombre portee du personnage
    p=brokk.brokk(b,cl,.5+.5*math.sin(t)) if nom=='brokk' else nj.njord(b,cl,.5+.5*math.sin(t)) if nom=='njord' else hermes.hermes(b,cl,1+(int(f)//3)%2,max(0,math.sin(t)),f,math.sin(t))
    ox=4 if nom=='hermes' else 2
    m=np.zeros((H,W),bool);h=min(H,p.H);m[:h,ox+5:ox+5+p.W]=p.a[:h];s.c=ombre(s.c,m,.55)
    rg=np.random.default_rng(5);av=p.a.copy()
    bas=np.mgrid[0:p.H,0:p.W];Y,X=bas
    devant=(Y>=117)&~(((X<44) if nom=='brokk' else (X<30))|((X>119)&(X<150) if nom!='hermes' else False))
    q=p.a&~((Y>=117)&~devant);s.c[:,ox:ox+p.W][q]=p.c[q]
    (etal_n if nom!='hermes' else etal_g)(s,rg)
    q=p.a&(Y>=112)&~devant&(((X<(44 if nom=='brokk' else 30))|((X>119)&(X<150))) if nom!='hermes' else (X<30))
    e=np.zeros((H,W),bool);e[:,ox:ox+p.W]=q;s.c=ombre(s.c,(np.roll(e,(2,2),(0,1))&~e)&(yy>117),.5);s.c[:,ox:ox+p.W][q]=p.c[q]
    if nom=='brokk':
        s.c=halo(s.c,22,118,110,40,(255,130,50),.35+.06*math.sin(t*3))
        r=np.random.default_rng(9)
        for k in range(12):
            a,v,z=r.random(3);y=110-((f/12+v)%1)*95;x=30+a*46+4*math.sin(t+k);
            if y>12 and not e[int(y),int(x)]: s.px([x],[y],R['braise'][3+int(z*3)])
    elif nom=='njord':
        s.c=halo(s.c,47,84,120,50,(255,150,90),.22);q=np.zeros((H,W),bool)
        s.c=halo(s.c,23,28,26,34,(60,200,200),.22+.16*math.sin(t))
    else: g=halo(s.c,205,62,60,50,(110,150,220),.3);q=((xx-205)**2+(yy-62)**2<12**2)|((yy>117));s.c=np.where(q[...,None],s.c,g)
    return s.c
def vignette(c):
    return c
if __name__=='__main__':
    for n in(sys.argv[1:] or('njord','hermes')): Image.fromarray(compo(n,1)).resize((W*5,H*5),0).save(f's-{n}.png')
