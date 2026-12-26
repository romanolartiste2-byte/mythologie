"""Repère les images à fond presque blanc et écrit data/blancs.json.
L'appli les assombrit un peu pour ne pas éblouir le soir. À relancer quand des images sont ajoutées."""
import glob, json, os, re
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def clair(f):
    try:
        im = Image.open(f).convert('RGBA')
    except Exception:
        return None
    im.thumbnail((64, 64))
    p = [im.getpixel((x, y)) for y in range(im.height) for x in range(im.width)]
    return f, sum(a > 200 and min(r, g, b) > 225 for r, g, b, a in p) / len(p)


if __name__ == '__main__':
    fs = [f for f in glob.glob('img/**/*.webp', recursive=True) + glob.glob('img/**/*.jpg', recursive=True) if not f.endswith(('-m.webp', '-t.webp'))]
    with ProcessPoolExecutor() as ex:
        r = [x for x in ex.map(clair, fs, chunksize=20) if x]
    l = sorted({re.sub(r'(-800|-c)?\.\w+$', '', f[4:]) for f, c in r if c > .22})
    json.dump(l, open('data/blancs.json', 'w'), indent=0)
    print(len(l), 'sur', len(fs))
