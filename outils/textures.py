"""Fabrique les textures de l'arbre généalogique (écorce, bois, terre cuite, vernis noir). Motifs calculés, qui se répètent sans raccord."""
import numpy as np, os
from PIL import Image
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
N = 256
def bruit(sx, sy, g, p=1.0):
    r = np.random.default_rng(g); f = np.fft.fft2(r.normal(size=(N, N))); y, x = np.meshgrid(np.fft.fftfreq(N) * N, np.fft.fftfreq(N) * N, indexing='ij')
    k = np.sqrt((x / sx) ** 2 + (y / sy) ** 2); v = np.real(np.fft.ifft2(f * np.exp(-k ** p))); return (v - v.mean()) / v.std()
def rampe(t, cs):
    t = np.clip(t, 0, 1)[..., None] * (len(cs) - 1); i = np.minimum(t.astype(int), len(cs) - 2); c = np.array(cs, float); return c[i[..., 0]] * (1 - (t - i)) + c[i[..., 0] + 1] * (t - i)
def ecrire(nom, a): Image.fromarray(np.clip(a, 0, 255).astype('uint8')).save(f'css/tex/{nom}.jpg', quality=80); print(nom, os.path.getsize(f'css/tex/{nom}.jpg') // 1024, 'Ko')
# Écorce : crêtes verticales et fentes sombres, avec un éclairage de côté
h = np.abs(bruit(13, 2.6, 1)) * .75 + np.abs(bruit(34, 7, 2)) * .3; h = np.minimum(h, 1.7) / 1.7
l = (np.roll(h, 1, 1) - np.roll(h, -1, 1)) * 95
ecrire('ecorce', rampe(h ** .8, [(24, 17, 12), (78, 58, 41), (122, 97, 72), (158, 133, 103)]) - l[..., None] + bruit(90, 60, 3)[..., None] * 7)
# Bois taillé : fibres horizontales
v = np.sin((np.arange(N)[:, None] / N * 9 * 2 * np.pi) + bruit(2, 3, 4) * 1.5) * .5 + bruit(3, 60, 5) * .35
ecrire('bois', rampe(v * .22 + .5, [(66, 43, 26), (104, 71, 43), (139, 98, 61)]) + bruit(90, 90, 6)[..., None] * 4)
# Terre cuite : grain fin, taches et petites piqûres
t = bruit(4, 4, 7) * 9 + bruit(100, 100, 8) * 6; pq = (bruit(45, 45, 9) > 2.35) * -38
ecrire('argile', np.array([196, 104, 58.]) + (t + pq)[..., None] * np.array([1, .8, .6]) + bruit(2, 30, 10)[..., None] * 3)
# Vernis noir usé
ecrire('vernis', np.array([27, 21, 19.]) + (bruit(6, 6, 11) * 3 + bruit(110, 110, 12) * 3)[..., None] + ((bruit(26, 26, 13) > 2.5) * 1.)[..., None] * np.array([85, 42, 22]))
# Papyrus (fibres croisées) et faïence (glaçure bleue), pour l'Égypte
p = .5 + .055 * bruit(.9, 40, 14) + .05 * bruit(45, 1.1, 15) + .04 * bruit(30, 30, 16)
ecrire('papyrus', rampe(p * 1.1, [(150, 112, 62), (236, 208, 150)]))
ecrire('faience', rampe(.5 + .10 * bruit(20, 2, 17) + .05 * bruit(30, 30, 18), [(14, 38, 66), (44, 120, 140)]))
