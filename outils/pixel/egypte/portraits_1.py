"""24 premiers portraits egyptiens. python3 portraits_1.py [ids] : exporte ; python3 portraits_1.py --vue fichier.png [ids] : planche"""
import sys
from tetes import *
def pret(s): return s,s.c.copy()
def fin(s,a,**k): lisere(s,a,**k);return s
@portrait('ra')
def _():
    s=fond_soleil(42,22,'lapis');halo(s,42,18,34,30,(255,200,90),.5);s,a=pret(s)
    buste_animal(s,faucon,x=41,y=52,k=.88,dx=3,kt=1.06,lp=17,sx=1,bec='argent',peau='cuivre',cou='creme',perr='lapis',r='brunf');c_disque(s,42,33.6,.9,13.4,'cornaline');return fin(s,a)
@portrait('osiris')
def _():
    s,a=pret(fond_douat(42,42));buste_humain(s,y=46,k=.8,peau='verdure',v='royal',perr=None,tenue='momie',homme=1,barbe=('jais',1),fard='or',couronne=lambda s:c_atef(s,42,39,.84,.98));crosse_fleau(s,42,77,.8,'verdure');return fin(s,a)
@portrait('isis')
def _():
    s=fond_etoiles(pas=14);s,a=pret(s);ailes_e(s,42,58,1,('lapis','turquoise','or'),44,46);buste_humain(s,y=51,k=.86,peau='miel',v='fin',tenue='cornaline',fard='turquoise',boucle='or',couronne=lambda s:(bandeau(s,42,42.4,.86),e_trone(s,42,33.6,1.12)));return fin(s,a)
@portrait('set')
def _():
    s,a=pret(fond_desert());ouas(s,9,24,1);buste_animal(s,animal_seth,x=44,y=53,k=.88,dx=0,peau='cuivre',cou='sethien',perr='jais',rangs=('or','cornaline','or','noir','cornaline','or','cornaline'),perles='cornaline');return fin(s,a)
@portrait('nephthys')
def _():
    s,a=pret(fond_douat(42,40,'lotus',1));buste_humain(s,y=52,k=.86,peau='ambre',v='losange',perr=('tressee','jais'),tenue='lin',fard='lotus',levres='rouge',boucle='turquoise',rangs=('or','turquoise','lapis','turquoise','or','lapis','turquoise'),mc=.25,mf=1.05,couronne=lambda s:(bandeau(s,42,43.2,.86,'turquoise',None),e_maison(s,42,34.6,.98)));return fin(s,a)
@portrait('horus')
def _():
    s,a=pret(fond_mur());buste_animal(s,faucon,y=55,k=.86,dx=-3,kt=1.04,lp=17,bec='argent',peau='cuivre',perr='jais',r='chacal',clair='lin',iris='or',mous='chacal');c_double(s,41,42.6,.86);return fin(s,a)
@portrait('anubis')
def _():
    s,a=pret(fond_douat(40,36));buste_animal(s,chacal,x=43,y=50,k=.9,dx=1,peau='acajou',cou='chacal',perr='jais',tenue=None,rangs=('or','or','lapis','or','cornaline','or','lapis'),perles='or');return fin(s,a)
@portrait('thoth')
def _():
    s,a=pret(fond_etoiles());palette(s,75,62,1,.1);buste_animal(s,ibis,x=46,y=51,k=.9,dx=0,peau='cuivre',cou='ibis',perr='turquoise');c_lune(s,46,41,1.08);return fin(s,a)
@portrait('maat')
def _():
    s,a=pret(fond_mur(42,38,'crue','cornaline'));plume_autruche(s,43,42,37,1,1,'lin',.03,5.6);buste_humain(s,y=52,k=.9,peau='ambre',v='serein',raie=1,tenue='cornaline',fard='lapis',boucle='or',couronne=lambda s:ruban(s,42,42.6,.9,'cornaline'));return fin(s,a)
@portrait('hathor')
def _():
    s,a=pret(fond_papyrus());buste_humain(s,y=51,k=.88,peau='cuivre',v='rond',perr=('enveloppante','lapis'),tenue='turquoise',oreilles=0,fard='verre',couronne=lambda s:(oreilles_vache(s,42,48,.86),bandeau(s,42,42,.88),c_disque(s,42,35.6,.9,10,'cornaline','corne')));return fin(s,a)
@portrait('sekhmet')
def _():
    s,a=pret(fond_soleil(42,30));buste_animal(s,lionne,y=52,k=.88,dx=0,dy=1,kt=.95,peau='cuivre',cou='creme',perr='lapis',tenue='rouge',gueule=1);c_disque(s,42,36,.9,13,'cornaline');return fin(s,a)
@portrait('bastet')
def _():
    s,a=pret(fond_nil());sistre(s,74,42,1.1);buste_animal(s,chatte,x=39,y=48,k=.92,dx=0,kt=1.08,peau='sable',cou='mau',perr=None,tenue='verre',l=27);return fin(s,a)
@portrait('ptah')
def _():
    s,a=pret(fond_mur(42,40,'paroi','turquoise'));buste_humain(s,y=43,k=.98,peau='verdure',v='long',perr=None,tenue='momie',homme=1,barbe=('jais',0),fard='lapis',l=27,couronne=lambda s:calotte(s,42,43,.98));ouas(s,60,54,.92,djed=1,sx=-1);[poing_e(s,60-q*1.5,80-q*2.4,.86,'verdure',q) for q in(-1,1)];return fin(s,a)
@portrait('khnum')
def _():
    s,a=pret(fond_nil(42,38,'nuitee'));buste_animal(s,belier,y=47,k=.94,dx=0,peau='acajou',cou='belier',perr='lapis',l=32,cornes='torses');return fin(s,a)
@portrait('neith')
def _():
    s,a=pret(fond_etoiles(42,40,'crue'));e_bouclier(s,14,36,.9);buste_humain(s,x=45,y=53,k=.86,peau='sable',v='coeur',se=1.25,eh=.95,ma=.92,me=.85,perr=('ronde','jais'),tenue='verre',fard='verre',boucle='or',couronne=lambda s:c_rouge(s,45,45,.9));return fin(s,a)
@portrait('sobek')
def _():
    s,a=pret(fond_nil(42,40,'crue'));buste_animal(s,crocodile,x=48,y=55,k=.88,dx=2,kt=.92,peau='cuivre',cou='croco',perr='lapis',iris='or');c_plumes(s,49.6,46,.74,31,'or');return fin(s,a)
@portrait('amun')
def _():
    s,a=pret(fond_mur(42,40,'paroi','lapis'));buste_humain(s,y=54,k=.84,peau='azur',v='royal',perr=('ronde','jais'),homme=1,barbe=('jais',1),fard='or',iris='or',couronne=lambda s:c_plumes(s,42,46.4,.9,38,'cornaline'));return fin(s,a)
@portrait('khonsu')
def _():
    s,a=pret(fond_etoiles(42,40,'nuitee'));buste_humain(s,y=53,k=.9,peau='cuivre',v='adolescent',perr=None,tenue='momie',homme=1,fard='argent',l=26,couronne=lambda s:(calotte(s,42,53,.9,'jais'),meche_enfant(s,42,53,.9),c_lune(s,42,34.6,1.3)));return fin(s,a)
@portrait('khepri')
def _():
    s,a=pret(fond_soleil(42,20,'cornaline'));buste_animal(s,scarabee,y=52,k=.88,dx=0,dy=-6,kt=1.02,peau='cuivre',cou='scarabee',perr='jais');c_disque(s,42,22,1,9.4,'or',serpent=0);return fin(s,a)
@portrait('nut')
def _():
    s=fond_etoiles(42,40,'nuitee',14,.6);s,a=pret(s);n=s.c.copy();buste_humain(s,y=52,k=.9,peau='nuitee',v='long',L=1.04,et=.5,perr=('tripartite','lapis'),bout='or',tenue='nuit',fard='or',iris='turquoise',levres='lotus',boucle='or',rangs=('or','turquoise','or'),couronne=lambda s:(bandeau(s,42,43,.9,'or',None),e_vase(s,42,33.6,1.1)));t=s.c.copy();m=np.any(t!=n,2);X,Y,F=loc(42,52,.9);etoiles_peau(s,m&((Y>27)|((Y<-13)&(Y>-21))|(np.abs(X)>12)&(Y>0)),170);return fin(s,a)
@portrait('geb')
def _():
    s,a=pret(fond_papyrus(42,40,'verdure'));buste_humain(s,y=54,k=.9,peau='limon',v='plein',perr=('bouclee','jais'),homme=1,barbe=('jais',0),fard='verre',couronne=lambda s:e_oie(s,43,35.6,1.25));return fin(s,a)
@portrait('bes')
def _():
    s,a=pret(fond_mur(42,44,'paroi','cornaline',0));torse(s,42,50,1,'sable',33,cou=0);leopard(s,42,50,1);bes_tete(s,42,50,1.06);c_bes(s,42,38,1.02,27);return fin(s,a)
@portrait('taweret')
def _():
    s,a=pret(fond_papyrus(42,40,'lapis'));buste_animal(s,hippo,y=43,k=.94,dx=0,dy=0,kt=.98,peau='hippo',cou='hippo',perr='jais',l=31);e_naos(s,42,25,.94);[plume_droite(s,42+q*4.6,17.6,15,4,1) for q in(-1,1)];return fin(s,a)
@portrait('apophis')
def _():
    s=Toile(W,H);s.a[:]=True;s.pose(yy>-1,'nuitee',np.clip(.7+1.5*np.clip(1-np.hypot((xx-22)/44,(yy-34)/38),0,1)+BB*.8,1,3),0);halo(s,20,40,42,40,(255,50,24),.6);braises(s,40,1,ym=80);s,a=pret(s)
    corps(s,[(-8,24),(12,10),(38,5),(64,8),(84,26),(92,50)],7.5,8.5,'apophis',None,-1,amb=.9);corps(s,[(94,58),(78,82),(50,88),(20,80),(-8,70)],9,8,'apophis',None,1,amb=1.2)
    corps(s,[(56,40),(74,38),(80,54),(68,70),(42,75),(16,70),(4,86)],12,11.5,'apophis','papier',1,amb=2);serpent(s,45,39,1.42,g=1.25,iris='braise');s.meche((43,24.6),(54,24),(60,32),4,1.4,'apophis',1.6) if 0 else 0;return fin(s,a)
if __name__=='__main__':
    A=sys.argv[1:]
    if A[:1]==['--vue']: planche(A[2:] or list(PORTRAITS),A[1])
    else: print(exporter(A))
