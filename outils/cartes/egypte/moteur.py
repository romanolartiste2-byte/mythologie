# Moteur de relief des cartes égyptiennes : scènes en hauteur (vue oblique, soleil, lampes, ombres portées, frises peintes sur les parois) et décor commun.
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np
from numba import njit, prange
from scipy import ndimage as nd
from PIL import Image, ImageDraw
from geo import bruit, ss, hx, ramp
G = nd.gaussian_filter
OR, OR2, LAPIS, NUIT, TURQ, CORN, CREME, VERT = 'e9bd55', 'a8742a', '1f3f94', '0d1638', '35b3ad', 'c4502e', 'f0e2bd', '2f8f5f'
grand = lambda q, h, w: np.asarray(Image.fromarray(np.ascontiguousarray(q, dtype=np.float32)).resize((w, h), Image.BICUBIC))

@njit(fastmath=True, cache=False)
def lit(a, x, z):
    n, m = a.shape
    if x < 0: x = 0.
    if z < 0: z = 0.
    if x > m - 1.001: x = m - 1.001
    if z > n - 1.001: z = n - 1.001
    i = int(z); j = int(x); f = z - i; g = x - j
    return (a[i, j] * (1 - g) + a[i, j + 1] * g) * (1 - f) + (a[i + 1, j] * (1 - g) + a[i + 1, j + 1] * g) * f

@njit(parallel=True, fastmath=True, cache=False)
def rendre(h, col, em, mur, eau, ao, tex, W, H, ech, v0, phi, sun, amb, sunc, lam, spec, haut=0):
    """h : hauteurs ; lam : lampes (x, y, z, r, v, b, portée) ; v0 : ligne de sol affichée en haut de l'image."""
    n, m = h.shape; s, c = math.sin(phi), math.cos(phi); O = np.zeros((H, W, 4), np.float32); hm = h.max() + 1; tn, tm = tex.shape[0], tex.shape[1]
    for py in prange(H):
        for px in range(W):
            X = (px + .5) / ech; v = (py + .5) / ech + v0
            if X >= m - 1: continue
            y = hm; pas = .8; ok = False; ded = False
            while y > -60:
                y -= pas * s; z = (v + y * c) / s
                if z < 0: break
                if z > n - 1: continue
                if y < lit(h, X, z): ok = ded or y > lit(h, X, z) - 3; break
                ded = True
            if not ok: continue
            a, b = 0., pas * s
            for _ in range(7):
                q = (a + b) / 2; yy = y + q
                if yy < lit(h, X, (v + yy * c) / s): a = q
                else: b = q
            y += a; z = (v + y * c) / s; i = min(n - 1, int(z)); j = int(X); k0 = min(n - 1, max(0, i - 1))
            e = .8; gx = (lit(h, X + e, z) - lit(h, X - e, z)) / (2 * e); gz = (lit(h, X, z + e) - lit(h, X, z - e)) / (2 * e)
            gx = max(-9., min(9., gx)); gz = max(-9., min(9., gz)); l = 1 / math.sqrt(gx * gx + gz * gz + 1); nx, ny, nz = -gx * l, l, -gz * l
            hi = k0 if h[k0, j] > h[i, j] else i
            r, g, bl = col[hi, j, 0], col[hi, j, 1], col[hi, j, 2]; oc = ao[i, j]
            mv = abs(mur[hi, j])
            if mv > 0 and gz < -1.2 and (haut or y > .5):   # paroi tournée vers nous : la frise peinte (seconde moitié de la texture si négatif)
                t0 = max(0., min(1., (h[hi, j] - y) / mv)) if haut else 1 - min(1., y / mv); t2 = tn // 2; tv = int(t0 * (t2 - 1)) + (t2 if mur[hi, j] < 0 else 0); tu = int(X * t2 / mv) % tm
                r, g, bl = tex[tv, tu, 0], tex[tv, tu, 1], tex[tv, tu, 2]; oc = max(oc, .55 + .4 * min(1., y / 40))
            w = eau[i, j]
            L = nx * sun[0] + ny * sun[1] + nz * sun[2]
            if L > 0:
                q = 1.5
                while q < 260:
                    yy = y + sun[1] * q
                    if yy > hm: break
                    if lit(h, X + sun[0] * q, z + sun[2] * q) > yy + .5: L = 0.; break
                    q += 1. + q * .025
            else: L = 0.
            R0 = (amb[0] * oc * (.5 + .5 * ny) + sunc[0] * L); R1 = (amb[1] * oc * (.5 + .5 * ny) + sunc[1] * L); R2 = (amb[2] * oc * (.5 + .5 * ny) + sunc[2] * L); S0 = S1 = S2 = 0.
            for t in range(lam.shape[0]):
                dx, dy, dz = lam[t, 0] - X, lam[t, 1] - y, lam[t, 2] - z; p = lam[t, 6]; d2 = dx * dx + dy * dy + dz * dz
                if d2 > 12 * p * p: continue
                d = math.sqrt(d2) + 1e-3; ll = (nx * dx + ny * dy + nz * dz) / d * .85 + .15
                if ll <= 0: continue
                vis = 1.; q = 3.; f = d2 / (12 * p * p); at = (1 - f) * (1 - f) / (1 + d2 / (p * p) * 3)
                while q < d:
                    if lit(h, X + dx / d * q, z + dz / d * q) > y + dy / d * q + 1.: vis = .12; break
                    q += max(1.5, q * .05)
                k = ll * at * vis * (.35 + .65 * oc); R0 += lam[t, 3] * k; R1 += lam[t, 4] * k; R2 += lam[t, 5] * k
                if w > 0:   # reflet sur l'eau
                    hx_, hy_, hz_ = dx / d, dy / d + s, dz / d + c; q = math.sqrt(hx_ * hx_ + hy_ * hy_ + hz_ * hz_); sp = max(0., (nx * hx_ + ny * hy_ + nz * hz_) / q) ** 60 * at * vis * 1.6; S0 += lam[t, 3] * sp; S1 += lam[t, 4] * sp; S2 += lam[t, 5] * sp
            if w > 0 and spec > 0:
                hx_, hy_, hz_ = sun[0], sun[1] + s, sun[2] + c; q = math.sqrt(hx_ * hx_ + hy_ * hy_ + hz_ * hz_); sp = max(0., (nx * hx_ + ny * hy_ + nz * hz_) / q) ** 40 * spec; S0 += sp; S1 += sp; S2 += sp
            O[py, px, 0] = r * R0 + S0 + em[i, j, 0]; O[py, px, 1] = g * R1 + S1 + em[i, j, 1]; O[py, px, 2] = bl * R2 + S2 + em[i, j, 2]; O[py, px, 3] = 1
    return O

class Scene:
    def __init__(s, nx, nz, sol=None, seed=1):
        s.nx, s.nz = nx, nz; s.Z, s.X = np.mgrid[0:nz, 0:nx].astype(np.float32); s.h = np.zeros((nz, nx), np.float32); s.c = np.zeros((nz, nx, 3), np.float32) + (np.array(hx(sol), np.float32) if sol else 0)
        s.e = np.zeros((nz, nx, 3), np.float32); s.m = np.zeros((nz, nx), np.float32); s.w = np.zeros((nz, nx), np.float32); s.o = np.zeros((nz, nx), bool); s.r = np.random.default_rng(seed); s.lam = []
    def _f(s, x, z, R): return (slice(max(0, int(z - R)), max(0, min(s.nz, int(z + R) + 2))), slice(max(0, int(x - R)), max(0, min(s.nx, int(x + R) + 2))))
    def base(s, x, z): return float(s.h[min(s.nz - 1, max(0, int(z))), min(s.nx - 1, max(0, int(x)))])
    def pose(s, sl, k, t, c, em=None):
        k = k & (t > s.h[sl]); s.h[sl] = np.where(k, t, s.h[sl]); c = np.asarray(hx(c) if isinstance(c, str) else c, np.float32); s.c[sl] = np.where(k[..., None], c, s.c[sl]); s.o[sl] |= k; s.w[sl] = np.where(k, 0, s.w[sl]); s.m[sl] = np.where(k, 0, s.m[sl])
        s.e[sl] = np.where(k[..., None], np.asarray(em if em is not None else (0, 0, 0), np.float32), s.e[sl])
    def loc(s, x, z, R, ang=0):
        sl = s._f(x, z, R); a = math.radians(ang); dx, dz = s.X[sl] - x, s.Z[sl] - z; return sl, dx * math.cos(a) + dz * math.sin(a), -dx * math.sin(a) + dz * math.cos(a)
    def bloc(s, x, z, L, l, H, c, ang=0, fruit=0., b=None, em=None, rang=0, cap=None, mur=0):
        """Bloc aux parois inclinées (fruit), avec assises (rang) et corniche peinte (cap)."""
        sl, u, v = s.loc(x, z, max(L, l), ang); b = s.base(x, z) if b is None else b; d = np.minimum(L / 2 - np.abs(u), l / 2 - np.abs(v)); t = b + (np.minimum(H, d / fruit) if fruit else H); k = d > 0
        cc = np.array(hx(c), np.float32) * np.ones(k.shape + (1,), np.float32)
        if rang: cc = cc * (.86 + .14 * (np.sin((t - b) * 2 * np.pi / rang) > -.6))[..., None]
        if cap: cc = np.where(((d < 1.6 + fruit * H) & (d > fruit * (H - 3)))[..., None], np.array(hx(cap)), cc)
        if mur: vis = k & (t > s.h[sl])
        s.pose(sl, k, t, cc, em)
        if mur: s.m[sl] = np.where(vis, H * mur, s.m[sl])
        return b + H
    def pyramide(s, x, z, L, H, c='e0c07a', pointe='ffe9a8', deg=0, b=None):
        sl, u, v = s.loc(x, z, L); b = s.base(x, z) if b is None else b; f = 1 - np.maximum(np.abs(u), np.abs(v)) / (L / 2); k = f > 0; t = np.ceil(f * deg) / deg if deg else f
        cc = np.array(hx(c)) * (.93 + .07 * (np.sin(f * 46) > 0))[..., None]; cc = np.where((f > .86)[..., None] & (deg == 0), np.array(hx(pointe)), cc); s.pose(sl, k, b + t * H, cc)
    def disque(s, x, z, r, H, c, b=None, em=None, dome=0., cone=0.):
        sl, u, v = s.loc(x, z, r + 2); d = np.hypot(u, v) / r; b = s.base(x, z) if b is None else b; s.pose(sl, d < 1, b + H + dome * np.sqrt(np.clip(1 - d * d, 0, 1)) + cone * np.clip(1 - d, 0, 1), c, em)
    def obelisque(s, x, z, H, r=3.2, c='d9a08a', b=None):
        sl, u, v = s.loc(x, z, r + 2); d = np.maximum(np.abs(u), np.abs(v)) / r; b = s.base(x, z) if b is None else b; s.pose(sl, d < 1, b + H - np.where(d > .55, (d - .55) * H * .25, 0), np.where((d < .5)[..., None], np.array(hx('ffe08a')), np.array(hx(c))), None)
    def pylone(s, x, z, L, H, c='d8bd84', mat=True, porte=.2, ep=None):
        """Façade de temple : deux tours, porte basse, mâts à oriflammes."""
        ep = ep or L * .17; b = s.base(x, z); w = L * (1 - porte) / 2
        for q in (-1, 1):
            xx = x + q * (L * porte / 2 + w / 2); s.bloc(xx, z, w, ep, H, c, fruit=.10, b=b, cap=OR); s.bloc(xx, z + ep * .50, w * .70, 1.6, H * .74, 'c99a5c', b=b); s.bloc(xx, z + ep * .53, w * .60, 1.6, H * .66, 'e6cb92', b=b); s.bloc(xx - w * .14, z + ep * .56, w * .13, 1.6, H * .56, CORN, b=b); s.bloc(xx + w * .14, z + ep * .56, w * .13, 1.6, H * .50, LAPIS, b=b); s.bloc(xx, z + ep * .50, w * .74, 1.8, H * .06, TURQ, b=b)
            if mat:
                for o in (-.28, .28): s.disque(xx + o * w, z + ep * .6 + 2, 1.5, H * 1.25, 'b06a34', b=b); s.bloc(xx + o * w + 4, z + ep * .6 + 2, 9, 2, H * 1.25, CORN if o < 0 else TURQ, b=b)
        s.bloc(x, z, L * porte + 2, ep * .7, H * .62, c, b=b, cap=OR); s.bloc(x, z + ep * .36, L * porte * .6, 2, H * .42, '1a1420', b=b)
    def colonnes(s, x, z, L, l, H, c='e2c78e', nb=6, r=3., toit=None):
        """Rangée de colonnes libres, ou salle dont la façade peinte montre la colonnade (toit)."""
        b = s.base(x, z)
        if toit: s.bloc(x, z, L, l + 2 * r, H + 3, toit, b=b, mur=-1); return
        for i in range(nb):
            u = x - L / 2 + (i + .5) * L / nb
            for zz in (z - l / 2, z + l / 2): s.disque(u, zz, r * .8, H - 3, c if i % 2 else 'eed9a6', b=b); s.disque(u, zz, r * 1.25, H, TURQ if i % 2 else CORN, b=b)
    def temple(s, x, z, L, P, H=26, c='d8bd84', mat=True, cour=True):
        """Plan classique : pylône au sud, cour à colonnes, salle, sanctuaire plus bas."""
        b = s.base(x, z); s.bloc(x, z, L * .84, P, H * .30, 'c9ad75', b=b); 
        s.bloc(x, z - P * .24, L * .66, P * .46, H * .66, c, b=b, mur=-1); s.bloc(x, z - P * .36, L * .40, P * .24, H * .82, c, b=b, mur=1)
        if cour: s.colonnes(x, z + P * .20, L * .62, P * .28, H * .55, nb=5, r=2.6)
        s.pylone(x, z + P * .5, L, H, c, mat)
    def palmier(s, x, z, H=20, r=8, c='5fa84a'):
        r = r * 1.15; b = s.base(x, z); sl, u, v = s.loc(x, z, r + 2); d = np.hypot(u, v) / r; a = np.arctan2(v, u); k = (d < 1) & (np.cos(a * 4 + s.r.uniform(0, 6)) > d * 1.7 - .95)
        H = H * .42; s.pose(sl, k, b + H + 2 - d * d * (H - 1), np.array(hx(c)) * (1.25 - .55 * d)[..., None] * s.r.uniform(.8, 1.15))
    def touffe(s, x, z, r, H, c, var=.15):
        sl, u, v = s.loc(x, z, r + 1); d = np.hypot(u, v) / r; b = s.base(x, z); s.pose(sl, d < 1, b + H * (.35 + .65 * np.sqrt(np.clip(1 - d * d, 0, 1))), np.array(hx(c)) * (1.2 - .5 * d)[..., None] * s.r.normal(1, var))
    def boudin(s, P, R, coul, H0=0., em=None, haut=1.):
        """Tube posé au sol (serpents, digues). P : points, R : rayons, coul(arc, côté)->rgb."""
        P = np.asarray(P, float); R = np.broadcast_to(np.asarray(R, float), (len(P),)); arc = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; H0 = np.broadcast_to(H0, (len(P),))
        for i in range(len(P) - 1):
            a, b = P[i], P[i + 1]; r = max(R[i], R[i + 1]); mi = (a + b) / 2; sl = s._f(mi[0], mi[1], r + np.hypot(*(b - a))); dx, dz = s.X[sl] - a[0], s.Z[sl] - a[1]; q = b - a; l2 = q @ q + 1e-6; t = np.clip((dx * q[0] + dz * q[1]) / l2, 0, 1)
            ex, ez = dx - t * q[0], dz - t * q[1]; d = np.hypot(ex, ez); rr = R[i] + (R[i + 1] - R[i]) * t; k = d < rr; c = (ex * -q[1] + ez * q[0]) / math.sqrt(l2) / rr
            if k.any(): s.pose(sl, k, H0[i] + (H0[i + 1] - H0[i]) * t + haut * np.sqrt(np.clip(rr * rr - d * d, 0, None)), coul(arc[i] + t * math.sqrt(l2), c), em)
    def rend(s, W, H, ech, v0=0., phi=50, sun=(-.55, .62, .50), amb=(.42, .46, .62), sunc=(1.1, .98, .74), tex=None, ss_=2, spec=0., aok=1., haut=0):
        ao = np.clip(1 + (s.h - G(s.h, 5)) * .035 * aok, .35, 1.2) * np.clip(1 + (s.h - G(s.h, 24)) * .009 * aok, .5, 1.15); sun = np.array(sun, float); sun /= np.linalg.norm(sun)
        lam = np.array(s.lam, float).reshape(-1, 7); tex = np.zeros((8, 8, 3), np.float32) if tex is None else tex
        o = rendre(s.h, s.c.astype(np.float32), s.e, s.m, s.w, ao.astype(np.float32), tex, W * ss_, H * ss_, ech * ss_, v0, math.radians(phi), sun, np.array(amb, float), np.array(sunc, float), lam, spec, haut); s.phi = math.radians(phi); s.v0, s.ech = v0, ech
        return o.reshape(H, ss_, W, ss_, 4).mean((1, 3)) if ss_ > 1 else o
    def proj(s, x, z, y=0): return x * s.ech, (z * math.sin(s.phi) - (s.base(x, z) + y) * math.cos(s.phi) - s.v0) * s.ech

def film(x, k=.9): x = np.clip(x, 0, None); g = x.mean(-1, keepdims=True); x = g + (x - g) * k; return x * (1 + x / 2.6) / (1 + x * .78)
def etoile5(D, x, y, r, c, a0=-90):  # étoile égyptienne à cinq branches fines
    p = []
    for k in range(10): a = math.radians(a0 + k * 36); q = r if k % 2 == 0 else r * .30; p.append((x + q * math.cos(a), y + q * math.sin(a)))
    D.polygon(p, fill=c)
def cadre(im, e=46):
    """Bordure en blocs des tombes thébaines : lapis, or, turquoise, cornaline."""
    H, W = im.shape[:2]; A = Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)); D = ImageDraw.Draw(A); T = lambda s, f=1: tuple(int(v * 255 * f) for v in hx(s))
    seq = [(LAPIS, 1.15, 62), (TURQ, .85, 40), (LAPIS, 1.15, 62), (CORN, .95, 40)]; tot = sum(q[2] for q in seq)
    for L, hor in ((W, 1), (H, 0)):
        n = round(L / tot); f = L / (n * tot)
        for bord in (0, 1):
            p = 0.
            for _ in range(n):
                for c, g, l in seq:
                    a, b = p * f, (p + l) * f; p += l; m0 = (W if not hor else H) - e if bord else 0; q = lambda u, v: (u, m0 + v) if hor else (m0 + v, u)
                    D.rectangle([*q(a, 0), *q(b, e)], fill=T(c, g)); D.rectangle([*q(a + 9, 14), *q(b - 9, 17)], fill=T(c, g * 1.35)); D.rectangle([*q(a, 0), *q(a + 5, e)], fill=T(OR)); D.rectangle([*q(a + 5, 0), *q(a + 7, e)], fill=T(OR2, .7))
    for x, y in ((0, 0), (W - e, 0), (0, H - e), (W - e, H - e)): D.rectangle([x, y, x + e, y + e], fill=T(NUIT)); etoile5(D, x + e / 2, y + e / 2, e * .42, T(OR))
    for o, l, c in ((0, 6, OR), (6, 3, OR2), (e - 6, 7, OR), (e + 1, 3, OR2)): D.rectangle([o, o, W - 1 - o, H - 1 - o], outline=T(c), width=l)
    q = np.asarray(A).astype(np.float32) / 255; d = np.minimum.reduce([*(lambda Y, X: (X, Y, W - 1 - X, H - 1 - Y))(*np.mgrid[0:H, 0:W])]).astype(np.float32); omb = np.where(d > e + 3, 1 - .55 * np.exp(-(d - e - 3) / 16), 1 + .10 * np.sin(d / e * np.pi))
    return q * omb[..., None]
def frise(h=128, w=640):
    """Décor peint des parois : ciel étoilé, khekerou, porteurs, lotus et ligne de sol."""
    im = Image.new('RGB', (w * 2, h * 2), tuple(int(v * 255) for v in hx('c99d55'))); D = ImageDraw.Draw(im); T = lambda s, f=1: tuple(int(v * 255 * f) for v in hx(s)); H, W = 2 * h, 2 * w
    D.rectangle([0, 0, W, 44], fill=T(LAPIS))
    for x in range(16, W, 32): etoile5(D, x, 14, 11, T(OR))
    for x in range(0, W, 32): D.polygon([(x + 16, 24), (x + 24, 34), (x + 21, 58), (x + 27, 74), (x + 5, 74), (x + 11, 58), (x + 8, 34)], fill=T((TURQ, CORN, VERT)[x // 32 % 3])); D.line([(x + 6, 62), (x + 26, 62)], fill=T(OR), width=4)
    D.rectangle([0, 74, W, 80], fill=T(CORN)); D.rectangle([0, 80, W, 84], fill=T(OR)); r = np.random.default_rng(3)
    for i, x in enumerate(range(24, W, 64)):   # personnages stylisés
        p = T(('8a3f24', 'd9a05a')[i % 2]); y = 208; k = i % 5
        if k == 4: # lotus
            D.line([(x, y), (x, 130)], fill=T(VERT), width=7); D.polygon([(x - 22, 104), (x, 138), (x + 22, 104), (x + 9, 116), (x, 98), (x - 9, 116)], fill=T(TURQ)); continue
        D.polygon([(x - 7, 160), (x + 9, 160), (x + 14, 184), (x - 12, 184)], fill=T(CREME)); D.line([(x - 5, 182), (x - 10, y)], fill=p, width=6); D.line([(x + 6, 182), (x + 13, y)], fill=p, width=6); D.polygon([(x - 13, 126), (x + 13, 126), (x + 6, 162), (x - 5, 162)], fill=p); D.ellipse([x - 9, 102, x + 9, 124], fill=p); D.polygon([(x - 13, 98), (x + 5, 98), (x + 3, 110), (x - 6, 130), (x - 14, 128)], fill=T(NUIT))
        D.line([(x + 11, 130), (x + 24, 146), (x + 30, 128)], fill=p, width=5)
        if k == 0: D.ellipse([x - 8, 84, x + 10, 100], fill=T(CORN))
        if k == 1: D.line([(x + 30, 100), (x + 30, y)], fill=T(OR), width=4)
        if k == 2: D.polygon([(x + 22, 118), (x + 40, 118), (x + 34, 130), (x + 26, 130)], fill=T(TURQ))
    D.rectangle([0, 208, W, 213], fill=T(OR)); D.rectangle([0, 213, W, 228], fill=T(CORN, .8)); D.rectangle([0, 228, W, 233], fill=T(OR)); D.rectangle([0, 233, W, H], fill=T('2a1d2c'))
    q = np.asarray(im.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255; return np.concatenate([q, q])
def facades(h=96, w=192):
    """Façades des monuments : mur gravé (haut) et colonnade à chapiteaux de papyrus (bas), corniche à gorge peinte."""
    k = 4; T = lambda s, f=1: tuple(int(v * 255 * f) for v in hx(s)); im = Image.new('RGB', (w * k, 2 * h * k), T('dcc08a')); D = ImageDraw.Draw(im); H, W = h * k, w * k
    def corniche(y):
        for x in range(0, W, 24): D.rectangle([x, y, x + 24, y + 44], fill=T((LAPIS, 'e8d3a0', CORN, 'e8d3a0', TURQ, 'e8d3a0')[x // 24 % 6]))
        D.rectangle([0, y, W, y + 8], fill=T('f0dcae')); D.rectangle([0, y + 44, W, y + 56], fill=T(OR)); D.rectangle([0, y + 56, W, y + 60], fill=T('7a5530'))
    corniche(0)
    for x in range(48, W, 96):
        o = T('b08a55'); y = 330; D.ellipse([x - 13, 120, x + 13, 150], fill=o); D.polygon([(x - 20, 154), (x + 20, 154), (x + 9, 220), (x - 9, 220)], fill=o); D.polygon([(x - 11, 218), (x + 13, 218), (x + 20, 262), (x - 16, 262)], fill=T('c9a06a')); D.line([(x - 8, 260), (x - 14, y)], fill=o, width=10); D.line([(x + 9, 260), (x + 20, y)], fill=o, width=10); D.line([(x + 16, 160), (x + 38, 190)], fill=o, width=8); D.line([(x + 40, 110), (x + 40, y)], fill=T('c08a4a'), width=5)
    D.rectangle([0, 336, W, 342], fill=T('a87f4c')); D.rectangle([0, 356, W, H], fill=T('b8935e')); D.rectangle([0, H, W, 2 * H], fill=T('241a26')); 
    for x in range(48, W, 96):
        y = H; D.rectangle([x - 20, y + 120, x + 20, 2 * H - 14], fill=T('d9bb82')); D.rectangle([x - 20, y + 120, x - 9, 2 * H - 14], fill=T('f0d8a4')); D.rectangle([x + 11, y + 120, x + 20, 2 * H - 14], fill=T('a8875a'))
        D.polygon([(x - 40, y + 76), (x + 40, y + 76), (x + 20, y + 126), (x - 20, y + 126)], fill=T(TURQ)); [D.polygon([(x + q * 20 - 9, y + 78), (x + q * 20 + 9, y + 78), (x + q * 10, y + 124)], fill=T(CORN if q % 2 else LAPIS)) for q in (-1, 0, 1)]
        for q, c in ((134, CORN), (148, OR), (200, LAPIS), (214, OR), (300, CORN)): D.rectangle([x - 20, y + q, x + 20, y + q + 9], fill=T(c, .9))
        D.rectangle([x - 28, 2 * H - 16, x + 28, 2 * H], fill=T('e2c78e'))
    corniche(H); D.rectangle([0, H + 60, W, H + 76], fill=T('e6cb92'))
    return np.asarray(im.resize((w, 2 * h), Image.LANCZOS)).astype(np.float32) / 255
