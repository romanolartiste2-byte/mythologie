# Carte réelle « nile » : le Nil de la Nubie au Delta. Altitudes : Terrain Tiles ; cours du Nil : Natural Earth (domaine public).
# python nile.py donnees  puis  python nile.py  (dans un dossier de travail à part)
import sys, json
from moteur import *
from relief import merc, mosaique
from geo import mercy, imercy
from PIL import ImageFilter
W, LO0, LO1, LA0, LA1 = 3200, 24.2, 40.2, 17.0, 35.2
K = W / np.radians(LO1 - LO0); H = int(K * (mercy(LA1) - mercy(LA0)))
def pos(lo, la): return ((np.radians(np.asarray(lo) - LO0)) * K, (mercy(LA1) - mercy(np.asarray(la, float))) * K)
class Fen:  # une fenêtre géographique (carte ou loupe)
    def __init__(s, npz, lo0, lo1, la1, w, h):
        a = np.load(npz); s.k = w / np.radians(lo1 - lo0); s.w, s.h, s.lo0, s.la1 = w, h, lo0, la1; lon = np.linspace(lo0, lo1, w, endpoint=False)[None].repeat(h, 0); lat = imercy(mercy(la1) - np.arange(h) / s.k)[:, None].repeat(w, 1); X, Y = merc(lon, lat, int(a['z'])); s.lon, s.lat = lon, lat
        s.e = nd.map_coordinates(a['M'], [Y - a['y'], X - a['x']], order=1, mode='nearest'); s.km = 111.3 * (lo1 - lo0) / w * np.cos(np.radians(lat.mean()))
    def p(s, lo, la): return np.radians(np.asarray(lo, float) - s.lo0) * s.k, (mercy(s.la1) - mercy(np.asarray(la, float))) * s.k
FL = []
def fleuves():
    for f in json.load(open('riv.geojson'))['features']:
        g = f['geometry']; n = f['properties'].get('name') or ''
        if n in ('Nile', 'Rosetta Branch', 'Damietta Branch', 'El Bahr el Azraq', 'Atbara', 'Jordan'): FL.extend((n, np.array(l)) for l in ([g['coordinates']] if g['type'] == 'LineString' else g['coordinates']))
    # anciennes branches du Delta (tracé approché : Canopique, Sébennytique, Pélusiaque par Boubastis et Avaris)
    for l in ([(30.98, 30.32), (30.75, 30.62), (30.55, 30.92), (30.32, 31.15), (30.08, 31.30)], [(31.18, 30.52), (31.22, 30.85), (31.10, 31.20), (31.08, 31.58)], [(31.14, 30.20), (31.28, 30.38), (31.51, 30.57), (31.68, 30.70), (31.82, 30.79), (32.10, 30.88), (32.40, 31.03), (32.56, 31.10)]): FL.append(('ancien', np.array(l, float)))
def lisse(P, n=8):
    from scipy.interpolate import splprep, splev
    if len(P) < 4: return P
    P = P[np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-6]]; t, _ = splprep(P.T, s=0, k=3); return np.stack(splev(np.linspace(0, 1, len(P) * n), t), 1)
def ligne(w, h, Ls, l):
    a = Image.new('L', (w, h)); D = ImageDraw.Draw(a)
    for P in Ls: D.line([tuple(p) for p in P], fill=255, width=l, joint='curve')
    return np.asarray(a) > 127
@njit(parallel=True, fastmath=True)
def ombres(e, k, dx, dy, tz):  # ombres portées d'un soleil rasant
    H, W = e.shape; o = np.ones((H, W), np.float32)
    for i in prange(H):
        for j in range(W):
            z = e[i, j]; m = 0.
            for q in range(1, 90):
                y, x = i + dy * q, j + dx * q
                if x < 0 or y < 0 or x >= W - 1 or y >= H - 1: break
                m = max(m, (e[int(y), int(x)] - z) * k - tz * q)
            o[i, j] = 1 - min(1., m * .9)
    return o
def peindre(F, seed, exag, loupe=None):
    h, w = F.h, F.w; e = F.e.copy(); n1, n2, n3 = bruit(h, w, 220, 6, seed), bruit(h, w, 18, 3, seed + 1), bruit(h, w, 3, 2, seed + 2); Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
    if loupe: mer = np.zeros((h, w), bool)
    else:
        lab, n = nd.label(e <= .3); t = nd.sum(np.ones_like(e), lab, range(n + 1)); mer = (t > 9000)[lab] & (lab > 0)
        for lo, la in ((27.5, 29.8), (30.6, 29.4), (25.6, 29.2), (35.5, 31.4)): x, y = map(int, F.p(lo, la)); mer &= lab != lab[y, x] if lab[y, x] else True
        mer &= ~((F.lon < 30.9) & (F.lat < 30.6)) & ~((F.lon > 35.2) & (F.lon < 36.2) & (F.lat > 30.3) & (F.lat < 33.2)); trou, n = nd.label(~mer); t = nd.sum(~mer, trou, range(n + 1)); mer |= (t < 14)[trou] & ~mer
    terre = ~mer; el = np.where(terre, e, 0)
    # eau du Nil et plaine inondable : hauteur au-dessus du point du fleuve le plus proche
    Ls = [(n, np.stack(F.p(*lisse(P).T), 1)) for n, P in FL]; nil = [P for n, P in Ls if n not in ('Jordan', 'ancien', 'Atbara')]; anc = [P for n, P in Ls if n in ('ancien', 'Atbara', 'Jordan')]
    axe = ligne(w, h, nil, 3); da, ix = nd.distance_transform_edt(~axe, return_indices=True); niv = nd.minimum_filter(G(e, 1), 9); hand = G(e - G(np.where(True, niv, 0), 6)[ix[0], ix[1]], 1.)
    if loupe:
        niv = grand(G(nd.percentile_filter(np.where(da < loupe['dr'], G(e, 2.5), 999)[::8, ::8], 8, 25), 4), h, w); eau = (G(e, 2.5) < (niv + loupe['rel'] if 'rel' in loupe else loupe['eau'])) & (da < loupe['dr']); lab, n = nd.label(eau); t = nd.sum(eau, lab, range(n + 1)); eau = lab == t[1:].argmax() + 1 if n else eau; eau = G(nd.binary_closing(np.pad(eau, 30, mode='edge'), iterations=16)[30:-30, 30:-30].astype(np.float32), 5) > .45
        val = ss(loupe['h1'], loupe['h0'], G(e, 3) + 1.2 * n2); bras = np.zeros_like(eau)
        if loupe.get('stretch'): el = el.copy()
    else:
        eau = da < 4.6 + .8 * n1; bras = nd.distance_transform_edt(~ligne(w, h, anc, 1)) < 2.4
        etr = np.where(F.lat < 23.95, 5 + 2 * n2, 60); val = ss(20, 9, hand + 2 * n2) * ss(etr + 3, etr - 3, da) * (F.lat < 30.2); val = np.maximum(val, ss(11, 7, da + 2 * n2))
        px = np.stack(F.p([31.2, 30.75, 30.35, 29.85, 29.75, 30.4, 31.1, 31.9, 32.35, 32.62, 32.45, 32.0, 31.75, 31.45], [30.02, 30.25, 30.55, 30.92, 31.35, 31.6, 31.75, 31.7, 31.45, 31.12, 30.98, 30.72, 30.42, 30.12]), 1)
        a = Image.new('L', (w, h)); ImageDraw.Draw(a).polygon([tuple(q) for q in px], fill=255); delta = ss(.35, .65, G(np.asarray(a) / 255., 7) + .05 * n2) * ss(34, 16, e); val = np.maximum(val, delta)
        oas = lambda lo, la, rx, ry=None: np.exp(-(((X - F.p(lo, la)[0]) / rx) ** 2 + ((Y - F.p(lo, la)[1]) / (ry or rx)) ** 2) ** 1.5); fay = oas(30.72, 29.33, 62, 48); val = np.maximum(val, ss(.3, .55, fay + .06 * n2) * ss(40, 22, e)); ap = ligne(w, h, [np.stack(F.p([30.98, 30.95, 30.88], [29.05, 29.18, 29.24]), 1)], 9); val = np.maximum(val, ap)
        for o in ((25.55, 29.2, 26, 13), (28.9, 28.32, 12, 18), (27.97, 27.06, 11, 11), (29.0, 25.55, 30, 9), (30.55, 25.35, 9, 28), (30.35, 30.4, 16, 6), (31.5, 24.55, 1, 1)): val = np.maximum(val, ss(.35, .6, oas(*o) + .10 * n2))
        lev = ss(32.2, 33.6, F.lat + .3 * n1) * ss(36.6, 35.9, F.lon) * (F.lon > 32); jor = ss(31.2, 32.4, F.lat + .2 * n1) * ss(35.9, 35.3, F.lon) * (F.lon > 34.2); hab = ss(18.6, 15.5, F.lat + .5 * n1) * ss(900, 1900, e) * (F.lon > 35); val = np.maximum(val, np.clip(.75 * lev + .55 * jor + .8 * hab, 0, .85) * ss(-.6, .5, n1 + .5 * n2))
        lac = ((oas(30.63, 29.44, 50, 24) > .45) & (e < -8)) | ((oas(25.45, 29.2, 30, 14) > .5) & (e < -15.5)) | ((F.lon > 35.3) & (F.lon < 35.65) & (F.lat > 31.02) & (F.lat < 31.8) & (e < -395)); eau |= nd.binary_opening(lac, iterations=1)
    eau &= terre; bras &= terre
    # lumière : soleil bas au nord-ouest, ombres bleu nuit
    omb = np.zeros((h, w), np.float32); S = np.array([-.60, -.52, .60]); S /= np.linalg.norm(S)
    for sig, p, z in ((.8, .42, exag), (2.6, .33, exag * 1.9), (8, .25, exag * 3.2)):
        g = G(el, sig); gy, gx = np.gradient(g); k = z / (F.km * 1000); nz = 1 / np.sqrt((gx * k) ** 2 + (gy * k) ** 2 + 1); omb += p * (-gx * k * S[0] - gy * k * S[1] + S[2]) * nz
    omb /= S[2]; po = ombres(G(el, 1.).astype(np.float32), exag / (F.km * 1000), -.76, -.65, .55); L = np.clip(omb, 0, 1.75) ** 1.25 * (.30 + .70 * G(po, .8))
    # désert : or, ocre, cornaline puis violet des hauteurs ; dunes de la mer de sable à l'ouest
    alt = G(el, 1.2) * (1 + .12 * n1) + n2 * 26
    c = ramp(alt, [(a, hx(q)) for a, q in ((-140, 'b98f4e'), (0, 'd6ad62'), (160, 'e2ba6c'), (380, 'd9a457'), (650, 'c98548'), (1000, 'ad6644'), (1500, '8c5050'), (2100, '77506a'), (2900, 'a99bb8'))]) if not loupe else ramp(alt - loupe['h0'], [(a, hx(q)) for a, q in ((0, 'd6ad62'), (60, 'e2ba6c'), (170, 'd49a53'), (300, 'b8744a'), (420, '9a5a4c'))])
    if not loupe:
        pl = 1 - ss(20, 60, nd.gaussian_gradient_magnitude(el, 3) / F.km * 3); du = ss(29.6, 27.2, F.lon + .4 * n1) * ss(29.4, 28.2, F.lat) * ss(21.4, 23, F.lat) * pl; on = np.sin((X * .92 + Y * .28) / 5.2 + 2.4 * n1 + .5 * n2); L *= 1 + .20 * on * du; c = c * (1 + .05 * on * du)[..., None]
    c *= (1 + .05 * n1 + .035 * n3)[..., None]
    # cultures : damier de champs vert et palmes
    cell = 8 if not loupe else 17; rng = np.random.default_rng(seed); u, v = (X + 9 * n1) / cell, (Y + 9 * n1) / (cell * .7); q = rng.random((400, 400)).astype(np.float32)[(v.astype(int)) % 400, (u.astype(int)) % 400]; ch = ramp(q, [(0, hx('2c7a4c')), (.5, hx('479450')), (.85, hx('6fa54c')), (1, hx('a8ab4e'))]); hai = np.minimum(np.abs(u % 1 - .5), np.abs(v % 1 - .5)) ; hai = np.maximum(np.abs(u % 1 - .5), np.abs(v % 1 - .5)) > .43; ch *= (1 - .16 * hai)[..., None]
    c = c * (1 - .93 * val[..., None]) + ch * .93 * val[..., None]; m = int(h * w / 26); ys, xs = rng.integers(2, h - 3, m), rng.integers(2, w - 3, m); ok = rng.random(m) < val[ys, xs] * .42; ys, xs = ys[ok], xs[ok]; gr = np.zeros((h, w), np.float32)
    for dy, dx, vv in ((0, 0, 1), (-1, 0, .7), (0, -1, .9), (0, 1, -.6), (1, 0, -.8), (1, 1, -1.2), (2, 1, -.6), (1, 2, -.6)): gr[np.minimum(ys + dy, h - 1), np.minimum(xs + dx, w - 1)] = vv
    c *= (1 + .24 * gr)[..., None]
    im = c * (np.array([.20, .25, .50]) * (.55 + .45 * np.clip(omb, 0, 1))[..., None] + np.array([.98, .82, .58]) * L[..., None] * (.92 + .0 * L)[..., None])
    b = np.clip(1 - np.abs(G(val, 1.2) - .5) * 3, 0, 1); im *= (1 - .20 * b)[..., None]
    # mer de lapis, avec les lignes en zigzag des peintures de tombes
    if not loupe:
        d = nd.distance_transform_edt(~terre); prof = G(np.where(terre, 0, -e), 3); s = ramp(prof + n1 * 50, [(a, hx(q)) for a, q in ((0, '3f9fb4'), (40, '2f7fae'), (250, '23589c'), (1000, '1a3d80'), (2600, '122a62'))]); gy, gx = np.gradient(G(prof, 3)); s *= (1 + np.clip((gx + gy) * -.0016 / F.km, -.18, .18))[..., None]; s *= (1 + .06 * n1 + .02 * n3)[..., None]
        zz = np.abs(((X + 3 * n2) / 11) % 2 - 1) * 7; li = ((Y + zz + 2 * n1) % 21); zg = np.clip(1.4 - np.abs(li - 10) * .9, 0, 1) * (.65 + .35 * n1) * ss(10, 34, d); s = s * (1 - .30 * zg[..., None]) + np.array(hx('7fc4e8')) * .30 * zg[..., None]
        for k, r in enumerate((4, 9, 16, 26)): lg = np.exp(-((d - r - .8 * n2) / .9) ** 2) * (.62 - .14 * k); s = s * (1 - lg[..., None]) + np.array(hx('e8c878')) * lg[..., None]
        a = G(terre.astype(np.float32), .8)[..., None]; im = s * (1 - a) + im * a; bo = np.clip(1 - np.abs(G(terre.astype(np.float32), 1.1) - .5) * 3, 0, 1)[..., None] * .75; im = im * (1 - bo) + np.array([.10, .07, .12]) * bo
        ref = nd.distance_transform_edt(~((val > .5) | eau)); jour = np.exp(-(ref / 540) ** 1.5) * .92 + .08; jour = np.clip(jour + .22 * n1 * jour * (1 - jour) * 2, 0, 1)[..., None]; im = im * np.where(terre[..., None], jour + (1 - jour) * np.array([.36, .42, .92]), .80 + .20 * jour)
    # le fleuve
    for q, coul, ep in ((bras, '3f9fc0', 1.4), (eau, '2f86c4', 2.2)):
        a = G(q.astype(np.float32), .9 if not loupe else 1.6); d2 = nd.distance_transform_edt(q); bo = ss(.05, .4, G(q.astype(np.float32), ep)) * .8 * (1 - a); im = im * (1 - bo[..., None]) + np.array([.07, .14, .16]) * bo[..., None]
        eco = np.array(hx(coul)) * (.92 + .10 * n1 + .22 * np.clip(d2 / (4 if not loupe else 20), 0, 1))[..., None]; on = np.sin(Y / 2.2 + 1.5 * np.sin(X / 5 + n1 * 3)) * (.05 if not loupe else .07); eco = eco * (1 + on)[..., None] + np.array([.10, .16, .16]) * ss(.6, 1, np.clip(d2 / (3 if not loupe else 9), 0, 1))[..., None] * .6; im = im * (1 - a[..., None]) + eco * a[..., None]
    return im.astype(np.float32), dict(terre=terre, val=val, eau=eau | bras)

FA = facades()
# ---- monuments : petites scènes en relief ----
def sc(n=200, m=170): return Scene(n, m, 'd6ad62')
def palmes(s, pts, H=17, r=7):
    for x, z in pts: s.palmier(x, z, H * s.r.uniform(.8, 1.15), r)
def giza(s):
    s.pyramide(66, 52, 82, 56); s.pyramide(122, 82, 76, 52); s.pyramide(160, 118, 40, 27)
    for x in (100, 118, 136): s.pyramide(x, 148, 16, 12, 'c9a565')
def sphinx(s, x=40, z=140, f=1.):
    s.bloc(x, z, 44 * f, 15 * f, 9 * f, 'd2a562', fruit=.2); s.bloc(x + 26 * f, z - 5 * f, 22 * f, 4 * f, 4 * f, 'd2a562'); s.bloc(x + 26 * f, z + 5 * f, 22 * f, 4 * f, 4 * f, 'd2a562'); s.disque(x + 15 * f, z, 9 * f, 17 * f, LAPIS, b=0, dome=4 * f); s.disque(x + 18 * f, z + 1.5 * f, 6.4 * f, 17.5 * f, 'e2b878', b=0, dome=4.5 * f)
def saqqara(s): s.bloc(100, 90, 176, 120, 5, 'c9a565'); s.bloc(100, 90, 166, 110, 2, 'd6ad62', b=1); s.h[s.h < 3.2] = np.minimum(s.h, 2)[s.h < 3.2]; s.pyramide(100, 74, 104, 62, 'e2c27c', deg=6); s.colonnes(60, 134, 70, 8, 12, nb=8, r=2.5); s.temple(152, 122, 30, 24, 12, mat=False, cour=False)
def heliopolis(s): s.disque(100, 82, 62, 5, 'cfae70'); s.disque(100, 82, 44, 10, 'd8b878', b=0); s.obelisque(100, 82, 78, 6.5, b=10); s.temple(58, 122, 46, 34, 20, mat=False); s.temple(146, 122, 46, 34, 20, mat=False); s.disque(100, 82, 12, 13, OR, b=0)
def memphis(s):
    s.bloc(100, 88, 172, 124, 14, 'f4ecd6'); s.bloc(100, 88, 158, 110, 15, 'cda868', b=0); q = s._f(100, 88, 1); sl = (slice(34, 143), slice(22, 179)); k = np.abs(s.h[sl] - 15) < .1; s.h[sl] = np.where(k, 2, s.h[sl])
    for x in range(20, 182, 27): s.bloc(x, 149, 11, 10, 20, 'fbf5e4', b=0)
    s.temple(100, 88, 92, 76, 36, 'e4d2a4'); palmes(s, [(34, 60), (166, 60), (36, 118), (165, 116)])
def abydos(s): s.bloc(100, 60, 100, 40, 32, 'e6d6aa', mur=1); s.colonnes(100, 84, 150, 40, 25, toit='e6d6aa'); s.bloc(100, 126, 130, 34, 5, 'cdb27a'); s.colonnes(100, 134, 134, 8, 15, toit='dcc794'); palmes(s, [(20, 130), (182, 128), (16, 90)])
def karnak(s):
    s.temple(100, 66, 118, 84, 42, 'dcbf84'); s.obelisque(74, 128, 52, 4); s.obelisque(126, 128, 52, 4)
    for q in (-1, 1):
        for k in range(4): s.bloc(100 + q * 14, 128 + k * 9, 12, 5, 5, 'd2a562'); s.disque(100 + q * 9, 128 + k * 9, 3, 8, 'e2b878', b=0)
    palmes(s, [(22, 118), (14, 80), (184, 112), (178, 142), (32, 146)])
def dendera2(s): s.bloc(100, 66, 104, 84, 32, 'dcc48c', mur=1); s.colonnes(100, 116, 122, 14, 40, toit='e4cf9c'); palmes(s, [(20, 130), (184, 126), (14, 96)])
def edfu(s): s.temple(100, 62, 134, 96, 50, 'd9ba7c'); [s.bloc(x, 140, 9, 9, 6, 'b59a68') or s.disque(x, 140, 4, 15, '4a4a58', b=0, dome=4) for x in (78, 122)]
def elephantine(s):
    k = ((s.X - 100) / 88) ** 2 + ((s.Z - 90) / 62) ** 2; s.w[:] = 1; s.c[:] = hx('2f86c4'); i = k + .12 * bruit(170, 200, 30, 3, 4) < 1; s.c[i] = hx('6f9a4c'); s.h[i] = 6; s.w[i] = 0
    for x, z, r in ((26, 92, 14), (40, 126, 13), (168, 116, 15), (150, 138, 10), (178, 74, 11), (60, 144, 8)): s.disque(x, z, r, 3, 'b5705e', b=2, dome=r * .8)
    s.temple(100, 78, 70, 52, 28); palmes(s, [(54, 70), (46, 96), (148, 72), (146, 98), (128, 122), (70, 122)])
def kom(s): s.bloc(100, 70, 112, 60, 28, 'dcc48c', mur=1); s.colonnes(100, 108, 132, 12, 34, toit='e4cf9c'); s.boudin([(40, 146), (70, 140), (104, 144), (130, 142), (150, 146)], [2, 8, 9, 6, 3], lambda a, c: np.where((np.sin(a) > .2)[..., None], hx('4f7a44'), hx('86a050')))
def esna(s): s.colonnes(100, 88, 116, 56, 40, toit='e4cf9c'); palmes(s, [(28, 120), (174, 118)])
def coptos(s): s.temple(100, 80, 84, 62, 30); [s.disque(x, 140, 4, 22, '5a4a5c', b=0, dome=4) for x in (76, 124)]; palmes(s, [(30, 120), (172, 120)])
def hermopolis(s):
    s.colonnes(100, 62, 124, 26, 42, toit='e4cf9c')
    for x in (62, 138): s.bloc(x, 128, 30, 26, 14, 'c9a565', b=0); s.disque(x, 126, 11, 26, 'b9826a', b=8, dome=10); s.disque(x, 130, 7, 42, 'c99078', b=8, dome=6); s.bloc(x, 137, 5, 5, 44, 'a86a58', b=0)
    palmes(s, [(18, 110), (182, 110), (100, 140)])
def bubastis(s): s.w[:] = 1; s.c[:] = hx('3f93c8'); s.bloc(100, 82, 150, 112, 6, '7a9a4c', b=0); s.bloc(100, 142, 26, 30, 6, 'cdb27a', b=0); s.temple(100, 84, 76, 60, 32, 'e8b898'); palmes(s, [(40, 52), (40, 80), (40, 110), (160, 52), (160, 80), (160, 110), (62, 124), (138, 124)], 20, 9)
def sais(s): s.temple(100, 74, 86, 66, 36); s.disque(48, 138, 20, 2, '3f93c8', b=0); s.obelisque(60, 112, 36, 3.4); s.obelisque(140, 112, 36, 3.4); palmes(s, [(26, 100), (174, 100), (160, 136)])
def buto(s):
    for x in (62, 138): s.bloc(x, 82, 50, 50, 26, 'b98a5a', fruit=.12, cap=None); s.disque(x, 82, 24, 26, 'c9a060', b=0, dome=15)
    for x in (30, 100, 170): s.disque(x, 112, 2.6, 60, 'b06a34', b=0); s.bloc(x + 8, 112, 16, 2, 60, CORN, b=0)
    palmes(s, [(18, 134), (182, 134)])
def chemmis(s):
    s.w[:] = 1; s.c[:] = hx('3f9fc0'); k = ((s.X - 100) / 80) ** 2 + ((s.Z - 88) / 54) ** 2 + .15 * bruit(170, 200, 24, 3, 8) < 1; s.h[k] = 4; s.c[k] = hx('5f9a48'); s.w[k] = 0
    for _ in range(210):
        a, q = s.r.uniform(0, 6.28), s.r.uniform(.45, 1.02); x, z = 100 + 80 * q * math.cos(a), 88 + 54 * q * math.sin(a); s.disque(x, z, 1.2, s.r.uniform(16, 32), '3f8a48', b=3); s.touffe(x, z, 5, 5, '8fbf4f'); s.h[s._f(x, z, .5)] += 0
    s.disque(100, 90, 14, 8, 'c9a060', b=3, dome=9)
def avaris(s):
    s.bloc(100, 84, 160, 112, 24, 'b98a5a', fruit=.1); s.bloc(100, 84, 140, 92, 24.5, 'a97c50', b=0); sl = (slice(40, 129), slice(32, 169)); s.h[sl] = 6
    for i, (x, z) in enumerate([(54, 62), (84, 58), (118, 62), (148, 60), (52, 92), (148, 94), (60, 116), (140, 118)]): s.bloc(x, z, 22, 18, 15 + 4 * (i % 3), ('d9bc8a', 'c99a68', 'e4cfa0')[i % 3], b=6)
    s.temple(100, 94, 44, 34, 24); [s.bloc(x, z, 16, 16, 34, 'c79a66', b=0) for x in (24, 176) for z in (32, 138)]; s.bloc(84, 142, 14, 14, 34, 'c79a66', b=0); s.bloc(116, 142, 14, 14, 34, 'c79a66', b=0)
def byblos(s):
    k = s.X + 14 * np.sin(s.Z / 17) < 62; s.w[k] = 1; s.c[k] = hx('2f7fae'); s.h[~k] = 8; s.c[~k] = hx('8a9a58'); s.bloc(118, 92, 100, 88, 24, 'd8cfb4', b=8); s.bloc(118, 92, 86, 74, 25, 'b9a888', b=8); s.h[56:129, 76:161] = np.where(s.h[56:129, 76:161] > 30, 12, s.h[56:129, 76:161])
    for i, (x, z) in enumerate([(92, 72), (116, 70), (142, 74), (92, 104), (144, 104), (104, 118), (130, 120)]): s.bloc(x, z, 18, 15, 15 + i % 3 * 4, ('e8dcc0', 'c98a62', 'd9c49a')[i % 3], b=12)
    s.bloc(118, 94, 26, 24, 32, 'efe6cf', b=12, cap=None); [s.disque(110 + 16 * q, 110, 2.6, 34, 'c9a060', b=12) for q in (0, 1)]
    for _ in range(26): x, z = s.r.uniform(80, 194), s.r.uniform(8, 38); [s.disque(x, z, r, h, '1f6a4a', b=8, cone=9) for r, h in ((9, 8), (7, 18), (4, 28))]
def siwa(s): s.disque(100, 78, 46, 26, 'c0904e', b=0, dome=8); s.touffe(100, 78, 58, 18, 'c79a58', 0); s.bloc(100, 74, 46, 32, 20, 'e0c07a', b=28, cap=None); s.pylone(100, 96, 40, 24, 'e0c07a', mat=False); s.palm = [palmes(s, [(100 + 78 * math.cos(a) * q, 88 + 62 * math.sin(a) * q)], 20, 9) for a, q in zip(np.linspace(0, 6.1, 26), np.tile([.85, 1.02], 13))]
def thoueris(s): pass
def fayoum(s):
    s.w[:] = 1; s.c[:] = hx('2f8fb8'); s.bloc(100, 70, 74, 48, 5, 'cdb27a', b=0); s.colonnes(100, 70, 60, 26, 26, toit='e4cf9c')
    P = np.array([(20, 132), (44, 128), (66, 134), (90, 138), (116, 136), (140, 132), (164, 134), (184, 131)]); s.boudin(P, [1.5, 5, 9, 12, 12, 8, 7, 4], lambda a, c: np.where(((np.sin(a * .9) > 0) & (np.abs(c) < .7))[..., None], np.array(hx('3f6a3c')), np.array(hx('8aa552')))); s.disque(142, 127, 3, 14, OR, b=0); s.disque(142, 137, 3, 14, OR, b=0)
def pount(s):
    s.h[:] = 3; s.c[:] = hx('7f9a48')
    for x, z in ((54, 66), (104, 56), (150, 74), (92, 104)):
        for a in range(6): s.disque(x + 11 * math.cos(a), z + 9 * math.sin(a), 1.6, 18, '7a5530', b=3)
        s.disque(x, z, 17, 30, 'c9a060', b=3, cone=24)
    for x, z in ((24, 104), (52, 130), (128, 126), (176, 118), (180, 60), (24, 50)): s.disque(x, z, 2, 16, '7a5530', b=3); s.touffe(x, z, 14, 26, '4f9a5a', .1)
def nubie(s):  # Djebel Barkal, la « montagne pure », et son éperon en forme de cobra
    k = s.X / 200; t = 62 * ss(0, 16, 78 + 5 * np.sin(s.X / 9) - s.Z) * ss(6, 22, s.X) * ss(196, 180, s.X); s.h = np.maximum(s.h, (t + 3 * bruit(170, 200, 12, 3, 6) * (t > 3)).astype(np.float32)); s.c[t > 2] = hx('b8744a'); s.o |= t > 2; s.disque(46, 88, 7, 62, 'c9865a', b=0, cone=10); s.temple(112, 110, 64, 48, 28); [s.pyramide(x, 142, 20, 26, 'cf9c5e') for x in (28, 54, 172)]
def vallee(s):
    k = np.hypot((s.X - 100) / 88, (s.Z - 70) / 62); t = np.clip(1 - k, 0, 1) ** .8 * 78; t = t + 10 * bruit(170, 200, 16, 4, 6) * (t > 4); s.h = np.maximum(t, 0).astype(np.float32); s.c[t > 1] = hx('d09a5a'); s.o |= t > 1
    for x, z in ((66, 104), (100, 112), (134, 104), (116, 84), (82, 86)): s.bloc(x, z + 6, 15, 12, 13, 'e8cf98', cap=None); s.bloc(x, z + 12.5, 8, 2, 11, '120c18', b=s.base(x, z + 16))
def hatchep(s):
    t = 86 * ss(0, 14, 44 + 6 * np.sin(s.X / 8) - s.Z); s.h = np.maximum(s.h, (t + 5 * bruit(170, 200, 14, 3, 6) * (t > 3)).astype(np.float32)); s.c[t > 2] = hx('cf9a5c'); s.o |= t > 2
    for k, (z, H, L) in enumerate(((54, 54, 130), (84, 36, 150), (114, 18, 170))): s.colonnes(100, z + 2, L, 26, H, toit='ecdcb2')
    for z, H in ((100, 36), (130, 18)): s.bloc(100, z + 9, 20, 34, H * .7, 'd9c08c', b=0)
def amarna(s): s.temple(100, 58, 120, 60, 26, 'eadcb8'); [s.bloc(100 + x * 13, 124 + z * 10, 8, 6, 8, 'f1e6c8', b=0) for x in range(-5, 6) for z in range(3) if x]; s.disque(100, 146, 9, 14, OR, b=0)
def cadesh(s): s.w[:] = 1; s.c[:] = hx('2f7fae'); s.disque(100, 84, 78, 8, '7f8f58', b=0); s.bloc(100, 82, 104, 74, 26, 'b9a488', b=8, cap='8f7a68'); s.bloc(100, 82, 88, 58, 26.5, '9a8468', b=8); s.h[54:111, 57:144] = 14; [s.bloc(x, z, 17, 17, 42, 'cbb698', b=8, cap=None) for x in (50, 100, 150) for z in (46, 120)]; s.bloc(100, 84, 40, 30, 34, 'd9c8a4', b=12); s.bloc(100, 148, 14, 40, 9, 'b9a488', b=0)
def joppe(s): k = s.X < 54 + 10 * np.sin(s.Z / 15); s.w[k] = 1; s.c[k] = hx('2f7fae'); s.h[~k] = 10; s.c[~k] = hx('a89a5c'); s.bloc(122, 88, 116, 92, 26, 'd9c49a', b=10); s.bloc(122, 88, 100, 76, 26.5, 'b99a70', b=10); s.h[52:125, 74:171] = 16; [s.bloc(x, z, 20, 16, 14 + 5 * i, ('e8dcc0', 'cf9468', 'dcc49a')[i], b=16) for i, x in enumerate((90, 122, 154)) for z in (66, 90, 112)]; [s.bloc(x, 136, 18, 16, 40, 'e2d0a8', b=10) for x in (106, 138)]
def serabit(s): t = np.clip(1 - np.hypot((s.X - 100) / 94, (s.Z - 88) / 70), 0, 1) ** .7 * 34; t += 5 * bruit(170, 200, 18, 4, 9) * (t > 3); s.h = np.maximum(t, 0).astype(np.float32); s.c[t > 1] = hx('b8705a'); s.o |= t > 1; s.bloc(100, 84, 66, 44, 0.1, 'c9a070', b=30); [s.bloc(x, 104, 8, 4, 26, 'd99a78', b=26) for x in (62, 78, 122, 138)]; s.temple(100, 82, 52, 38, 22); [s.touffe(x, z, 6, 7, '2fc0b4', .1) for x, z in ((36, 112), (52, 130), (150, 126), (168, 106), (84, 140))]
MON = dict(giza=giza, saqqara=saqqara, heliopolis=heliopolis, memphis=memphis, abydos=abydos, thebes=karnak, dendera=dendera2, edfu=edfu, elephantine=elephantine, komombo=kom, esna=esna, coptos=coptos, hermopolis=hermopolis, bubastis=bubastis, sais=sais, buto=buto, chemmis=chemmis, avaris=avaris, byblos=byblos, siwa=siwa, fayum=fayoum, punt=pount, nubia=nubie, valley=vallee, hatshepsut=hatchep, amarna=amarna, kadesh=cadesh, joppa=joppe, serabit=serabit)
def sprite(n, L):
    s = sc(); MON[n](s); eau = s.w.sum() > 5000; rond = ((s.X - 100) / 96) ** 2 + ((s.Z - 88) / 74) ** 2 + .13 * bruit(170, 200, 40, 4, 77) < 1; m = (s.o | (s.w > 0) | (s.h > .5)); m &= rond | s.o; m &= ~((s.w > 0) & (n in ('byblos', 'joppa'))); ech = L / 200; H_ = int(L * 1.15)
    o = s.rend(L, H_, ech, v0=-105, phi=44, tex=FA, haut=1, ss_=4 if L < 180 else 3, amb=(.34, .38, .62), sunc=(1.02, .82, .55), sun=(-.62, .60, .30), spec=.25)
    # sol hors des bâtiments : transparent, sauf l'ombre portée
    s2 = sc(); s2.h = s.h.copy(); k = ~m; ph = math.radians(44); s2.c[:] = 0; s2.c[m] = 1; al = s2.rend(L, H_, ech, v0=-105, phi=44, ss_=4 if L < 180 else 3, amb=(0, 0, 0), sunc=(0, 0, 0)); 
    s3 = sc(); s3.h = s.h.copy(); s3.e[m] = 1; a = np.clip(s3.rend(L, H_, ech, v0=-105, phi=44, ss_=2, amb=(0, 0, 0), sunc=(0, 0, 0))[..., 0], 0, 1)
    s4 = sc(); s4.h = s.h.copy(); s4.c[:] = 1; om = s4.rend(L, H_, ech, v0=-105, phi=44, ss_=2, amb=(0, 0, 0), sunc=(1, 1, 1), sun=(-.62, .60, .30))[..., 0]; pl = .60 / math.sqrt(.62 ** 2 + .6 ** 2 + .3 ** 2); om = np.clip(1 - om / pl, 0, 1) * (1 - a) * (s4.rend(L, H_, ech, v0=-105, phi=44, ss_=1)[..., 3] > 0) * (nd.minimum_filter(s4.rend(L, H_, ech, v0=-105, phi=44, ss_=1)[..., 3], 9) > 0)
    yy, xx = np.mgrid[0:H_, 0:L].astype(np.float32); bx = np.minimum(xx, L - xx) / (L * .10); by = np.minimum(yy, H_ - yy) / (L * .07); fo = np.clip(np.minimum(bx, by), 0, 1)
    if eau: a = G(a, .7)
    return o[..., :3], a, om * fo, (L / 2, (88 * math.sin(ph) + 105) * ech)
def poser(im, n, x, y, L, garde=None):
    o, a, om, (cx, cy) = sprite(n, L); h, w = a.shape; x0, y0 = int(round(x - cx)), int(round(y - cy)); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(im.shape[1], x0 + w), min(im.shape[0], y0 + h); q = (slice(Y0 - y0, Y1 - y0), slice(X0 - x0, X1 - x0)); s = (slice(Y0, Y1), slice(X0, X1)); a, om, o = a[q][..., None], om[q][..., None], o[q]
    pied = np.clip(G(a[..., 0], 5) * 1.3, 0, 1)[..., None] * (1 - a); im[s] *= 1 - .30 * pied; im[s] = im[s] * (1 - om * np.array([.62, .55, .38])) ; im[s] = im[s] * (1 - a) + o * a

LIEUX = dict(byblos=(35.648, 34.119), kadesh=(36.519, 34.557), joppa=(34.752, 32.053), buto=(30.745, 31.196), chemmis=(31.05, 31.33), sais=(30.768, 30.965), avaris=(31.821, 30.787), bubastis=(31.511, 30.572), siwa=(25.545, 29.205), fayum=(30.84, 29.309), serabit=(33.459, 29.037), hermopolis=(30.803, 27.781), amarna=(30.905, 27.645), abydos=(31.919, 26.185), dendera=(32.670, 26.142), coptos=(32.816, 25.996), esna=(32.556, 25.293), edfu=(32.873, 24.978), komombo=(32.928, 24.452), elephantine=(32.886, 24.085), nubia=(31.830, 18.535), punt=(38.6, 17.9))
TAILLE = dict(byblos=170, kadesh=120, joppa=120, buto=84, chemmis=84, sais=84, avaris=100, bubastis=96, siwa=140, fayum=116, serabit=120, hermopolis=74, amarna=60, abydos=120, dendera=76, coptos=60, esna=84, edfu=104, komombo=88, elephantine=112, nubia=170, punt=180)
L1 = dict(memphis=(31.250, 29.845), saqqara=(31.216, 29.871), giza=(31.134, 29.979), heliopolis=(31.307, 30.129))
L2 = dict(thebes=(32.6573, 25.7188), valley=(32.6013, 25.7402), hatshepsut=(32.6065, 25.7380))
R1 = dict(x=112, y=1590, w=820, h=1010, lo0=30.985, larg=.385, la1=30.185); R2 = dict(x=2330, y=1150, w=720, h=860, lo0=32.583, larg=.085, la1=25.7575)
def cart_masque(w, h, r): a = Image.new('L', (w * 2, h * 2)); ImageDraw.Draw(a).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], r * 2, fill=255); return np.asarray(a.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255
def loupe(im, R, npz, seed, ex, opt, mon, tail):
    F = Fen(npz, R['lo0'], R['lo0'] + R['larg'], R['la1'], R['w'], R['h']); a, _ = peindre(F, seed, ex, opt); xy = {}
    for n in sorted(mon, key=lambda n: -mon[n][1]): x, y = map(float, F.p(*mon[n])); poser(a, n, x, y, tail[n]); xy[n] = [round(R['x'] + x), round(R['y'] + y)]
    r = 120; b = 26; w, h = R['w'], R['h']; x0, y0 = R['x'], R['y']; m = cart_masque(w, h, r); d = nd.distance_transform_edt(np.pad(m > .5, 1))[1:-1, 1:-1]; a *= (1 - .55 * np.exp(-d / 18))[..., None]
    M = cart_masque(w + 2 * b, h + 2 * b, r + b); s = (slice(y0 - b, y0 + h + b), slice(x0 - b, x0 + w + b)); T = np.zeros(im.shape[:2], np.float32); T[s] = M; o = G(np.roll(T, (22, 14), (0, 1))[::2, ::2], 14); im *= (1 - .62 * grand(o, *im.shape[:2]))[..., None]
    # fil d'or jusqu'à l'endroit réel
    x1, y1 = pos(R['lo0'], R['la1']); x2, y2 = pos(R['lo0'] + R['larg'], imercy(mercy(R['la1']) - h / F.k)); A = Image.new('L', (im.shape[1], im.shape[0])); D = ImageDraw.Draw(A); g = 12; pt = (x1 - g, y1 - g, x2 + g, y2 + g)
    D.rounded_rectangle(pt, 9, outline=255, width=4)
    for p, q in R['fils']: D.line([(x0 + w * p[0], y0 + h * p[1]), (pt[0] + (pt[2] - pt[0]) * q[0], pt[1] + (pt[3] - pt[1]) * q[1])], fill=255, width=4)
    q = np.asarray(A.filter(ImageFilter.GaussianBlur(.8))).astype(np.float32)[..., None] / 255; im *= 1 - .5 * G(q, (3, 3, 0)); im[:] = im * (1 - q * .95) + np.array(hx(OR)) * 1.05 * q * .95
    # corde torsadée du cartouche et son nœud
    dd = nd.distance_transform_edt(np.pad(M > .5, 1))[1:-1, 1:-1]; yy, xx = np.mgrid[0:M.shape[0], 0:M.shape[1]].astype(np.float32); t = np.clip(dd / b, 0, 1); tor = .5 + .5 * np.sin((xx + yy) * .30 + t * 2.4); vol = np.sqrt(np.clip(1 - (2 * t - 1) ** 2, 0, 1)); cor = np.array(hx(OR)) * (.35 + .55 * vol + .30 * tor * vol)[..., None]; cor = np.where((np.abs(t - .06) < .05)[..., None], np.array(hx(OR2)) * .5, cor); im[s] = im[s] * (1 - M[..., None]) + cor * M[..., None]
    im[y0:y0 + h, x0:x0 + w] = im[y0:y0 + h, x0:x0 + w] * (1 - m[..., None]) + a * m[..., None]; bw = int(w * .62); xb = x0 + (w - bw) // 2; yb = y0 + h + b - 2; yy = np.arange(30)[:, None]; im[yb:yb + 30, xb:xb + bw] = np.array(hx(OR)) * (.45 + .65 * np.sin(np.pi * (yy + .5) / 30))[..., None] * (.9 + .1 * np.sin((np.arange(bw) + 0) * .3))[None, :, None]
    return xy
def bateau(im, x, y, L, sens=1):  # voilier égyptien de haute mer
    k = 6; n = L * k; A = Image.new('RGBA', (n, n)); D = ImageDraw.Draw(A); T = lambda s, f=1: tuple(int(v * 255 * f) for v in hx(s)) + (255,); u = n / 100; q = lambda *p: [(a * u, b * u) for a, b in p]
    t = np.linspace(-1, 1, 40); D.polygon(q(*[(50 + 44 * v, 80 - 16 * abs(v) ** 3.2) for v in t], *[(50 + 40 * v, 87 - 14 * v * v) for v in t[::-1]]), fill=T('b9793c')); D.line(q(*[(50 + 44 * v, 79.5 - 16 * abs(v) ** 3.2) for v in t]), fill=T(OR), width=int(2.4 * u)); D.polygon(q((94, 64), (99, 55), (89, 58), (90, 66)), fill=T(TURQ)); D.line(q((52, 78), (52, 14)), fill=T('6a4020'), width=int(1.6 * u))
    D.polygon(q((22, 24), (82, 24), (85, 62), (52, 66), (19, 62)), fill=T(CREME)); [D.polygon(q((22 + 60 * a, 24), (22 + 60 * a + 7, 24), (19 + 66 * a + 8, 63), (19 + 66 * a, 63)), fill=T(CORN)) for a in (.08, .36, .64, .88)]; D.line(q((18, 23), (86, 23)), fill=T('6a4020'), width=int(2 * u)); D.line(q((16, 63), (88, 63)), fill=T('6a4020'), width=int(1.4 * u)); D.line(q((8, 66), (52, 14), (92, 64)), fill=T('3a2618'), width=max(1, int(.6 * u))); [D.line(q((a, 80), (a - 5, 92)), fill=T('e2c08a'), width=int(1 * u)) for a in range(26, 78, 7)]; D.line(q((10, 66), (4, 94)), fill=T(OR), width=int(1.6 * u))
    A = A.resize((L, L), Image.LANCZOS); A = A if sens > 0 else A.transpose(Image.FLIP_LEFT_RIGHT); a = np.asarray(A).astype(np.float32) / 255; x0, y0 = int(x - L / 2), int(y - L * .8); s = (slice(y0, y0 + L), slice(x0, x0 + L)); al = a[..., 3:]; om = G(np.roll(al[..., 0], (4, 5), (0, 1)), 3)[..., None]; im[s] *= 1 - .4 * om; im[s] = im[s] * (1 - al) + a[..., :3] * al * np.linspace(1.05, .85, L)[None, :, None]
    im[s] += (np.exp(-((np.mgrid[0:L, 0:L][0] - L * .90) / (L * .02)) ** 2) * np.exp(-((np.mgrid[0:L, 0:L][1] - L * .5) / (L * .33)) ** 2) * .22)[..., None]
R1['fils'] = (((.80, -.02), (0, 0)), ((1.02, .13), (0, 1))); R2['fils'] = (((0.0, .80), (1, 0)), ((.03, .92), (1, 1)))
def planche_test():
    A = np.zeros((5 * 330, 6 * 300, 3), np.float32) + np.array(hx('d6ad62')) * .8
    for i, n in enumerate(MON): poser(A, n, 150 + i % 6 * 300, 190 + i // 6 * 330, 270)
    Image.fromarray((np.clip(A, 0, 1) * 255).astype(np.uint8)).save('mon.png')
if __name__ == '__main__':
    if sys.argv[1:] == ['monuments']: planche_test(); sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == 'donnees':
        import urllib.request; os.makedirs('tuiles', exist_ok=True); urllib.request.urlretrieve('https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_rivers_lake_centerlines.geojson', 'riv.geojson')
        for n, a in dict(nil=(8, 23.8, 40.6, 16.2, 35.6), memphis=(12, 30.95, 31.5, 29.72, 30.24), thebes=(13, 32.53, 32.74, 25.64, 25.83)).items(): M, x, y = mosaique(*a); np.savez(n + '.npz', M=M.astype(np.float32), x=x, y=y, z=a[0])
        sys.exit()
    fleuves(); F = Fen('nil.npz', LO0, LO1, LA1, W, H); print(W, H, F.km, 'km/px', flush=True); im, inf = peindre(F, 5, 6.5); np.save('nil_base.npy', im.astype(np.float16)) if 0 else None; print('fond', flush=True)
    xy = {}
    for n in sorted(LIEUX, key=lambda n: -LIEUX[n][1]): x, y = map(float, pos(*LIEUX[n])); poser(im, n, x, y, TAILLE[n]); xy[n] = [round(x), round(y)]
    for lo, la, L, q in ((34.3, 33.75, 92, 1), (31.2, 33.2, 84, -1), (36.6, 23.6, 88, 1), (38.0, 20.2, 80, 1), (27.6, 32.6, 76, 1)): x, y = pos(lo, la); bateau(im, x, y, L, q)
    xy |= loupe(im, R1, 'memphis.npz', 21, 2.2, dict(rel=1.2, dr=70, h0=24, h1=42), L1, dict(memphis=150, saqqara=140, giza=230, heliopolis=180))
    xy |= loupe(im, R2, 'thebes.npz', 31, 1.3, dict(eau=71.5, dr=120, h0=81, h1=92), L2, dict(thebes=185, valley=190, hatshepsut=110))
    xy['memphis_reel'] = [round(float(v)) for v in pos(*L1['memphis'])]; xy['thebes_reel'] = [round(float(v)) for v in pos(*L2['thebes'])]
    Y, X = np.mgrid[0:H, 0:W].astype(np.float32); vg = np.clip(np.hypot((X - W / 2) / W * 1.15, (Y - H / 2) / H * 1.15) - .38, 0, 1) * 1.5; im = im * (1 - vg[..., None] * np.array([.75, .62, .30])) + vg[..., None] * np.array([.01, .02, .06]); im *= (1 + .025 * bruit(H, W, 500, 4, 9))[..., None]
    im = cadre(np.clip(im, 0, 1) ** .96); im = np.clip(im, 0, 1); A = Image.fromarray((im * 255).astype(np.uint8)); A.save('nile.png'); json.dump(dict(W=W, H=H, lieux=xy), open('nile.json', 'w')); A.resize((800, round(H * 800 / W)), Image.LANCZOS).save('nile_v.png'); print(xy)
