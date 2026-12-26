import pathlib
"""Liste les fichiers pour le mode hors ligne (data/hors-ligne.json).
À relancer après tout ajout de données ou d'images : python3 outils/hors-ligne.py"""
import json, os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
coeur = ['./', 'index.html', 'css/style.css', *sorted(str(x) for x in pathlib.Path('css').glob('*.woff2')), 'css/tex/ecorce.jpg', 'css/tex/bois.jpg', 'css/tex/argile.jpg', 'css/tex/vernis.jpg', *sorted(str(x) for d in ('shop', 'boss', 'calques', 'clins', 'cartes-px', 'avatars', 'kami') for x in pathlib.Path('img', d).glob('*.webp')), 'js/mythos.js', *sorted(str(x) for x in pathlib.Path('js/mythos').glob('*.js')), 'js/app.js', 'js/progression.js', 'js/boutique.js', 'js/voix.js', 'js/plus.js', 'js/duel.js', 'js/audio.js', 'js/carte.js', 'js/galerie.js', 'js/tour.js', 'js/traque.js', 'js/collection.js', 'js/confort.js', 'js/exercices.js', 'js/sync.js', 'js/profil.js', 'js/anim.js', 'js/hud.js', 'js/semaine.js', 'js/cartes.js', 'css/carte.css', 'son/sons.json', 'manifest.webmanifest', 'img/mythbound-192.png', 'img/mythbound-512.png', 'img/mythbound-masque-512.png', 'img/mythbound-ios-180.png']
for d, _, fs in sorted(os.walk('data')):
    for f in sorted(fs):
        # Les fichiers partiels (-a, -b, -c, -d) servent seulement à fabriquer les fichiers fusionnés.
        if f.endswith('.json') and f != 'hors-ligne.json' and not f[:-5].endswith(('-a', '-b', '-c', '-d')):
            coeur.append(os.path.join(d, f))
petites, grandes = [], []
for d, _, fs in sorted(os.walk('img')):
    for f in sorted(fs):
        p = os.path.join(d, f)
        if not f.endswith('.jpg'): continue
        (petites if f.endswith('-800.jpg') else grandes).append([p, os.path.getsize(p)])
for f in sorted(os.listdir('son')):
    if f.endswith('.mp3'): petites.append(['son/' + f, os.path.getsize('son/' + f)])
json.dump({'coeur': coeur, 'petites': petites, 'grandes': grandes}, open('data/hors-ligne.json', 'w'), separators=(',', ':'))
mo = lambda l: sum(s for _, s in l) / 1e6
print(f'{len(coeur)} fichiers de base, {len(petites)} miniatures ({mo(petites):.0f} Mo), {len(grandes)} grandes images ({mo(grandes):.0f} Mo)')
