"""gardiens du Japon : <id>-f.webp, <id>-h.webp et feuille de calques, comme export_chasse_jp.py
python3 sprites_kami.py <sprites> ; SPR=<sprites> PXZ=2 python3 export_boss_jp.py <dossier boss> <dossier calques> [ids]"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','egypte'));import export_boss
from concurrent.futures import ProcessPoolExecutor
from boss_jp import B_JP
export_boss.A=B_JP;export_boss.EAU.update({k:0 for k in B_JP});export_boss.EAU.update(tenjin=86,izanami=100)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as E:
        for r in E.map(export_boss.un,sys.argv[3:] or list(B_JP)): print(*r,flush=True)
