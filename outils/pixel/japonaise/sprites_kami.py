"""personnages des portraits sans leur decor, pour les scenes des gardiens (boss_jp.py) : python3 sprites_kami.py <dossier>"""
import sys
from groupe1 import *
from groupe2 import *
from groupe3 import *
from groupe4 import *
from groupe5 import *
from groupe6 import *
import kami2,kami4
def moitie(cl):
    a,b=kami2.nami_vie(cl,0),kami2.nami_mort(cl,0);a.c[:,80:]=b.c[:,80:];a.a[:,80:]=b.a[:,80:];return a
F={'izanami':moitie,'orochi':lambda cl:kami4.oro(cl,0)}
for n in('tenjin','sojobo','tomomori','shuten-doji','tamamo'): F[n]=lambda cl,n=n:K[n][1](cl,0)
if __name__=='__main__':
    for n,f in F.items(): np.savez_compressed(f'{sys.argv[1]}/{n}.npz',**{q+str(i):v for i in(0,1) for q,v in zip('ca',(lambda s:(s.c,s.a))(f(i)))})
