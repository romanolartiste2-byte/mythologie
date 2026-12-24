"""monstres caches egyptiens : <id>-f.webp, <id>-h.webp et feuille de calques, avec la meme methode que export_boss.py
PXZ=2 python3 export_chasse.py <dossier boss> <dossier calques> [ids]"""
import sys
from concurrent.futures import ProcessPoolExecutor
import export_boss
from chasse_a import A1
from chasse_b import A2
from chasse_c import A3
from chasse_d import A4
export_boss.A={**A1,**A2,**A3,**A4}
export_boss.EAU.update({'serpent-of-the-ka':0,'gengen-wer':0,'winged-snakes':0,'many-faced-serpent':0,'long-necked-beasts':0,'sag-of-beni-hasan':0,'great-cat-of-heliopolis':0,'tutu-of-kellis':0,'demons-with-knives':0})
if __name__=='__main__':
    with ProcessPoolExecutor(3) as E:
        for r in E.map(export_boss.un,sys.argv[3:] or list(export_boss.A)): print(*r,flush=True)
