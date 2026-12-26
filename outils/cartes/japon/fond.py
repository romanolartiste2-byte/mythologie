# Fond de carte du Japon : relief réel (Terrain Tiles), mer bleu de Prusse à vagues seigaiha, forêts sombres, neige, rizières.
import sys
from moteur import *
from relief import merc
from geo import mercy, imercy
class Fen:
    def __init__(s, npz, lo0, lo1, la1, w, h):
        a = np.load(npz); s.k = w / np.radians(lo1 - lo0); s.w, s.h, s.lo0, s.la1 = w, h, lo0, la1; lon = np.linspace(lo0, lo1, w, endpoint=False)[None].repeat(h, 0); lat = imercy(mercy(la1) - np.arange(h) / s.k)[:, None].repeat(w, 1); X, Y = merc(lon, lat, int(a['z'])); s.lon, s.lat = lon, lat
        r = 256 * 2 ** int(a['z']) * (lo1 - lo0) / 360 / w; M = a['M'].copy(); M[M > 4000] = 0; M = nd.gaussian_filter(M, r * .42) if r > 1 else M
        s.e = nd.map_coordinates(M, [Y - a['y'], X - a['x']], order=1, mode='nearest'); s.km = 111.3 * (lo1 - lo0) / w * np.cos(np.radians(lat.mean()))
    def p(s, lo, la): return np.radians(np.asarray(lo, float) - s.lo0) * s.k, (mercy(s.la1) - mercy(np.asarray(la, float))) * s.k
@njit(parallel=True, fastmath=True)
def ombres(e, k, dx, dy, tz):
    H, W = e.shape; o = np.ones((H, W), np.float32)
    for i in prange(H):
        for j in range(W):
            z = e[i, j]; m = 0.
            for q in range(1, 70):
                y, x = i + dy * q, j + dx * q
                if x < 0 or y < 0 or x >= W - 1 or y >= H - 1: break
                m = max(m, (e[int(y), int(x)] - z) * k - tz * q)
            o[i, j] = 1 - min(1., m * .9)
    return o
def seigaiha(X, Y, R):
    """Vagues en écailles : distance au centre de l'éventail visible."""
    r = R * 1.0; best = np.full(X.shape, 9e9, np.float32); row = np.floor(Y / (r * .5))
    out = np.zeros_like(X)
    fait = np.zeros(X.shape, bool)
    for k in range(3, -1, -1):  # l'éventail du rang le plus bas passe devant
        i = row + k; cy = i * r * .5 + r * .5; cx = (np.floor((X - (i % 2) * r) / (2 * r)) * 2 + 1) * r + (i % 2) * r; d = np.hypot(X - cx, Y - cy); ok = (d < r) & (Y <= cy + .01) & ~fait; out = np.where(ok, d / r, out); fait |= ok
    return out
def peindre(F, seed, exag, loupe=False):
    h, w = F.h, F.w; e = F.e; f = 2 if loupe else 1; n1, n2, n3 = bruit(h, w, 240 * f, 6, seed), bruit(h, w, 18 * f, 3, seed + 1), bruit(h, w, 3, 2, seed + 2); Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
    lab, n = nd.label(e <= .4); t = nd.sum(np.ones_like(e), lab, range(n + 1)); mer = (t > (5000 if loupe else 1500))[lab] & (lab > 0); q, n = nd.label(~mer); t = nd.sum(~mer, q, range(n + 1)); mer |= (t < 14)[q] & ~mer; g, n = nd.label(e < -3); t = nd.sum(np.ones_like(e), g, range(n + 1)); mer |= (t > (900 if loupe else 60))[g] & (g > 0); terre = ~mer; el = np.where(terre, np.maximum(e, 0), 0)
    # lacs : zones parfaitement plates à l'altitude connue (Biwa 85 m, Suwa 759 m, Shinji et Nakaumi à 0 m)
    lac = np.zeros((h, w), bool)
    for lo, la, z, tol, R in ((136.08, 35.25, 81.5, 1.7, .42), (138.09, 36.05, 761, 3, .07), (140.1, 37.48, 512, 2, .12)):
        k = (np.abs(e - z) < tol) & (np.hypot((F.lon - lo) * .82, F.lat - la) < R); k = nd.binary_opening(k, iterations=1 + f); L, n = nd.label(k)
        if n: t = nd.sum(k, L, range(n + 1)); lac |= L == t.argmax()
    lac &= terre
    omb = np.zeros((h, w), np.float32); S = np.array([-.60, -.52, .60]); S /= np.linalg.norm(S)
    for sig, p, z in ((.8 * f, .45, exag), (2.6 * f, .32, exag * 1.8), (8 * f, .23, exag * 3)):
        g = G(el, sig); gy, gx = np.gradient(g); k = z / (F.km * 1000); nz = 1 / np.sqrt((gx * k) ** 2 + (gy * k) ** 2 + 1); omb += p * (-gx * k * S[0] - gy * k * S[1] + S[2]) * nz
    omb /= S[2]; po = ombres(G(el, 1.).astype(np.float32), exag / (F.km * 1000), -.76, -.65, .55); L = np.clip(omb, 0, 1.8) ** 1.3 * (.35 + .65 * G(po, .8))
    alt = G(el, 1.2) * (1 + .10 * n1) + n2 * 22; pente = nd.gaussian_gradient_magnitude(el, 2 * f) / (F.km * 1000)
    c = ramp(alt, [(a, hx(q)) for a, q in ((0, '7d9a58'), (60, '5d8850'), (250, '3d7050'), (600, '2f6153'), (1000, '365a63'), (1500, '55627e'), (2000, '8d87a0'), (2500, 'd6cfdc'), (3100, 'f6f2f6'))])
    neige = ss(1050, 1900, alt + (F.lat - 36) * 330) * (.85 + .15 * n2); c = c * (1 - neige[..., None] * .8) + np.array(hx('ece9f4')) * neige[..., None] * .8
    # rizières des plaines, en damier clair
    val = ss(.035, .012, pente) * ss(170, 70, el) * (.9 + .1 * n1); cell = 8 * f; rng = np.random.default_rng(seed); u, v = (X + 9 * n1) / cell, (Y + 9 * n1) / (cell * .7); q = rng.random((400, 400)).astype(np.float32)[v.astype(int) % 400, u.astype(int) % 400]
    ch = ramp(q, [(0, hx('5b8a50')), (.45, hx('7a9c57')), (.75, hx('b39f58')), (1, hx('74a598'))]); ch *= (1 - .18 * (np.maximum(np.abs(u % 1 - .5), np.abs(v % 1 - .5)) > .42))[..., None]; c = c * (1 - .85 * val[..., None]) + ch * .85 * val[..., None]
    # forêts : arbres en relief, quelques cerisiers et érables
    gr = np.zeros((h, w), np.float32); m = int(h * w / (13 * f)); ys, xs = rng.integers(2, h - 4, m), rng.integers(2, w - 4, m); fo = (1 - val) * ss(2000, 1400, alt); ok = rng.random(m) < fo[ys, xs] * .8; ys, xs = ys[ok], xs[ok]
    for dy, dx, vv in ((0, 0, 1), (-1, 0, .8), (0, -1, .9), (0, 1, -.5), (1, 0, -.8), (1, 1, -1.2), (2, 1, -.6)): gr[ys + dy, xs + dx] = vv
    c *= (1 + .26 * gr)[..., None]; k = (rng.random(len(ys)) < .12 * ss(.2, 1.4, n1[ys, xs])) & (el[ys, xs] < 500); ry, rx = ys[k], xs[k]; ros = np.zeros((h, w), np.float32)
    for dy in (-1, 0, 1): 
        for dx in (-1, 0, 1): ros[ry + dy, rx + dx] = 1 - .2 * (dx + dy)
    c = np.where((ros > 0)[..., None], np.array(hx('e07a9c')) * np.clip(ros, 0, 1.)[..., None], c)
    c *= (1 + .05 * n1 + .03 * n3)[..., None]
    im = c * (np.array([.22, .25, .46]) * (.55 + .45 * np.clip(omb, 0, 1))[..., None] + np.array([1.02, .84, .66]) * L[..., None])
    # mer : bleu de Prusse, dégradé vers le large, écailles seigaiha, lisérés clairs
    eau = mer | lac; d = nd.distance_transform_edt(eau); prof = G(np.where(mer, np.maximum(-e, 0), 0), 3); s = ramp(d / f + 16 * n1, [(a, hx(q)) for a, q in ((0, '5aa9b8'), (16, '35799f'), (60, '235587'), (180, '1c3d70'), (420, '172c57'), (800, '131f42'))])
    gy, gx = np.gradient(G(prof, 4)); s *= (1 + np.clip((gx + gy) * -.0011 / F.km, -.16, .16))[..., None]; s *= (1 + .07 * n1 + .015 * n3)[..., None]
    R = 30 * f; q = seigaiha(X, Y, R); li = np.zeros_like(q)
    for a in (.97, .72, .47, .22): li = np.maximum(li, np.clip(1 - np.abs(q - a) * R / 1.25, 0, 1))
    li *= ss(14 * f, 60 * f, d) * np.clip(.55 + .45 * n1, .12, 1) * .30; s = s * (1 - li[..., None]) + np.array(hx('8fc7dc')) * li[..., None]; s *= (1 + .10 * (q - .5) * ss(14 * f, 60 * f, d))[..., None]
    for k, r in enumerate((4, 10, 18)): lg = np.exp(-((d / f - r - .8 * n2) / 1.0) ** 2) * (.60 - .16 * k); s = s * (1 - lg[..., None]) + np.array(hx('dff0ee')) * lg[..., None]
    a = G((~eau).astype(np.float32), .8)[..., None]; im = s * (1 - a) + im * a; bo = np.clip(1 - np.abs(G((~eau).astype(np.float32), 1.1 * f) - .5) * 3, 0, 1)[..., None] * .75; im = im * (1 - bo) + np.array([.07, .06, .13]) * bo
    return im.astype(np.float32), dict(terre=~eau, d=d, val=val)
W, LO0, LO1, LA0, LA1 = 3600, 127.6, 142.9, 30.4, 41.3
K = W / np.radians(LO1 - LO0); H = int(K * (mercy(LA1) - mercy(LA0)))
R1 = dict(x=2350, y=2070, w=1130, h=1000, lo0=134.80, larg=2.06, la1=35.56); R2 = dict(x=130, y=130, w=1290, h=640, lo0=132.42, larg=1.97, la1=35.72)
if __name__ == '__main__':
    q = sys.argv[1]; print(W, H)
    if q == 'japon': F = Fen('japon.npz', LO0, LO1, LA1, W, H); o, i = peindre(F, 5, 3.6)
    else: R, n = dict(kinki=(R1, 21), izumo=(R2, 31))[q]; F = Fen(q + '.npz', R['lo0'], R['lo0'] + R['larg'], R['la1'], R['w'], R['h']); o, i = peindre(F, n, 2.4, True)
    np.savez('f_' + q + '.npz', im=o, terre=i['terre'], d=i['d']); A = Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8)); A.save('f_' + q + '.png'); A.thumbnail((1500, 1500)); A.save('v_' + q + '.png')
