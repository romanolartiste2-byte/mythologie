"""monstres caches du Japon : <id>-f.webp, <id>-h.webp et feuille de calques, avec la meme methode que les boss egyptiens
PXZ=2 python3 export_chasse_jp.py <dossier boss> <dossier calques> [ids]"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','egypte'));import export_boss # avant ../fin, qui a un fichier du meme nom
from concurrent.futures import ProcessPoolExecutor
from chasse_jp_a import A1
from chasse_jp_b import A2
from chasse_jp_c import A3
from chasse_jp_d import A4
export_boss.A={**A1,**A2,**A3,**A4};export_boss.EAU.update({k:0 for k in export_boss.A})
if __name__=='__main__':
    with ProcessPoolExecutor(4) as E:
        for r in E.map(export_boss.un,sys.argv[3:] or list(export_boss.A)): print(*r,flush=True)
