"""planche de controle : les neuf boss (attend, touche). python3 planche_boss.py <sortie.png>"""
from boss_base import *
from PIL import ImageFont
I_='sekhmet set maga babi ammit undying-serpent shezmu apophis nun'.split();D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../img/boss')
o=Image.new('RGB',(2*776+8,9*424+8),(18,16,24));d=ImageDraw.Draw(o);p=ImageFont.load_default(16)
for i,k in enumerate(I_):
    for j,z in enumerate('fh'): d.text((10+j*776,8+i*424),k+('' if z=='f' else ' (hit)'),(236,200,120),p);o.paste(Image.open(f'{D}/{k}-{z}.webp').convert('RGB'),(8+j*776,28+i*424))
o.save(sys.argv[1])
