# Calcule chaque décor à sa taille finale et le garde sur disque : python sprites.py part/total [noms]
import sys, os
from lieux3d import *
from taille import T
os.makedirs('sp', exist_ok=True); i, n = map(int, sys.argv[1].split('/')); N = sys.argv[2:] or list(T)
for k in N[i::n]:
    L = T[k]; e = L / 118; o = scene(k).rend(int(L * 1.12), int(L * 1.2), e, L * .53, L * .74, phi=33, ss=3); np.save(f'sp/{k}.npy', o.astype(np.float32))
print('ok', i)
