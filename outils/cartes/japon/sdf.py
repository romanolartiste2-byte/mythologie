# Petit moteur 3D par distances signées : toits courbes, torii, arbres, rochers, sous un soleil bas, pour les cartes japonaises.
import numpy as np, math
from numba import njit, prange
# types : 0 boîte, 1 cylindre/cône, 2 ellipsoïde, 3 toit courbe, 4 capsule, 5 anneau, 6 mont
NP = 20  # t, x,y,z, ang, a,b,c, d,e, r,g,b, bruit, motif, brillance, rayon, em, r2, libre
@njit(fastmath=True)
def h3(x, y, z):
    v = math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return v - math.floor(v)
@njit(fastmath=True)
def bru(x, y, z):
    i, j, k = math.floor(x), math.floor(y), math.floor(z); f, g, h = x - i, y - j, z - k; f = f * f * (3 - 2 * f); g = g * g * (3 - 2 * g); h = h * h * (3 - 2 * h)
    a = h3(i, j, k) * (1 - f) + h3(i + 1, j, k) * f; b = h3(i, j + 1, k) * (1 - f) + h3(i + 1, j + 1, k) * f; c = h3(i, j, k + 1) * (1 - f) + h3(i + 1, j, k + 1) * f; d = h3(i, j + 1, k + 1) * (1 - f) + h3(i + 1, j + 1, k + 1) * f
    return (a * (1 - g) + b * g) * (1 - h) + (c * (1 - g) + d * g) * h
@njit(fastmath=True)
def dist(p, x, y, z):
    X, Y, Z = x - p[1], y - p[2], z - p[3]; ca, sa = math.cos(p[4]), math.sin(p[4]); u, w = X * ca + Z * sa, -X * sa + Z * ca; t = int(p[0]); a, b, c = p[5], p[6], p[7]
    if t == 0:  # boîte posée sur Y=0, demi-tailles a (long), c (profond), hauteur b, fruit d
        k = p[8] * min(1., max(0., Y / b)); qx, qy, qz = abs(u) - a + k, abs(Y - b / 2) - b / 2, abs(w) - c + k; q = math.sqrt(max(qx, 0) ** 2 + max(qy, 0) ** 2 + max(qz, 0) ** 2) + min(max(qx, qy, qz), 0.); q -= p[9]
    elif t == 1:  # cône tronqué : rayon a en bas, c en haut, hauteur b
        r = math.hypot(u, w); k = min(1., max(0., Y / b)); qx = (r - (a + (c - a) * k)) * .92; qy = abs(Y - b / 2) - b / 2; q = math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0.)
    elif t == 2:
        k0 = math.sqrt((u / a) ** 2 + (Y / b) ** 2 + (w / c) ** 2); k1 = math.sqrt((u / a ** 2) ** 2 + (Y / b ** 2) ** 2 + (w / c ** 2) ** 2) + 1e-6; q = k0 * (k0 - 1) / k1 if k0 > 1e-4 else -min(a, b, c)
    elif t == 3:  # toit : demi-longueur a, hauteur b, demi-profondeur c ; d = part de croupe (0 pignon) ; e = relèvement des angles
        v = abs(w) / c; s = v; au = abs(u)
        if p[8] > 0:
            f = a - c * p[8]; q2 = (au - f) / (a - f) if au > f else 0.
            s = max(v, q2)
        s = min(s, 1.25); ht = b * (1 - s) * (1 - .62 * s * (1 - .25 * s)) + p[9] * (au / a) ** 5 * v ** 2
        ep = min(b * .10, 1.2) + .7; dd = max(Y - ht, ht - ep - Y - b * .85 * (1 - s)); q = max(dd * .6, au - a, abs(w) - c)
    elif t == 4:  # capsule de (0,0,0) à (a,b,c), rayon d -> e
        l = a * a + b * b + c * c + 1e-6; k = min(1., max(0., (X * a + Y * b + Z * c) / l)); q = math.sqrt((X - k * a) ** 2 + (Y - k * b) ** 2 + (Z - k * c) ** 2) - (p[8] + (p[9] - p[8]) * k)
    elif t == 5: q = math.hypot(math.hypot(u, w) - a, Y) - b
    else:  # mont : rayon a, hauteur b, exposant c
        r = math.hypot(u, w) / a; an = math.atan2(w, u); r *= 1 + .10 * math.sin(an * 5 + p[8]) + .05 * math.sin(an * 13 + p[8] * 3); ht = b * max(0., 1 - r) ** c * 1.0; q = (Y - ht) * .5
        if p[9] > 0: q = max(q, Y - b * p[9] + 1.2 * math.sin(an * 4))
        q = max(q, -Y - .5, (r - 1) * a * .8)
    if p[13] > 0 and (t != 6 or Y > 1.5):
        e = p[18] if p[18] > 0 else 6.; q -= p[13] * (bru(x / e, y / e, z / e) - .5) + p[13] * .5 * (bru(x / e * 2.3, y / e * 2.3, z / e * 2.3) - .5); q *= .8
    return q
@njit(fastmath=True)
def carte(P, idx, n, x, y, z):
    m = 1e9; j = -1
    for k in range(n):
        i = idx[k]; p = P[i]; b = math.sqrt((x - p[1]) ** 2 + (y - p[2]) ** 2 + (z - p[3]) ** 2) - p[16]
        if b > m: continue
        d = dist(p, x, y, z) if b < 6 else b + 2
        if d < m: m = d; j = i
    return m, j
@njit(fastmath=True)
def couleur(p, x, y, z, ny):
    r, g, b = p[10], p[11], p[12]; m = int(p[14]); X, Y, Z = x - p[1], y - p[2], z - p[3]; ca, sa = math.cos(p[4]), math.sin(p[4]); u, w = X * ca + Z * sa, -X * sa + Z * ca; f = 1.
    if m in (1, 2, 10, 11) and p[0] == 3:
        s = abs(w) / p[7]; ht = p[6] * (1 - s) * (1 - .62 * s * (1 - .25 * s)); hip = p[8] > 0 and abs(u) > p[5] - p[7] * p[8] * .98 and abs(w) / p[7] < (abs(u) - p[5] + p[7] * p[8]) / (p[7] * p[8])
        if ny < -.15: g2 = 1 if (u * 1.0 + 200) % 2.2 < 1. else 0; return (.62, .17, .10) if g2 and m != 2 else (.42, .26, .17)
        if p[8] == 0 and abs(u) > p[5] - .25 and ny < .5:  # face du pignon
            if Y > ht - p[6] * .16 - .5: return (.80, .24, .15) if m != 2 else (.62, .44, .26)
            if abs(w) < p[7] * .09: return .95, .74, .34
            return (.93, .88, .78) if m != 2 else (.55, .37, .24)
        q = w if hip else u
        if m == 1: f = .70 + .42 * (math.sin(q * 3.) * .5 + .5) ** 1.5; f *= .93 + .12 * (math.sin((s + (abs(u) / p[5] if hip else 0)) * 40) > 0)
        elif m == 2: f = .80 + .35 * bru(q * 3, Y * .5, s * 3)
        elif m == 10: f = .80 + .22 * bru(q * 5, s * 14, 1.) + .06 * math.sin(s * 60)   # écorce de cyprès
        else: f = .74 + .40 * (math.sin(q * 3.) * .5 + .5)
    elif m == 2: f = .80 + .35 * bru(u * 3, w * .5, Y * .5)
    elif m == 12:  # corde tressée
        f = .72 + .5 * (math.sin((x + z) * 2.2 + y * 3) * .5 + .5)
    elif m == 3:  # mur blanc à colombage : poteaux et portes
        s = abs((u + 100) % 5.2 - 2.6); s2 = abs((w + 100) % 5.2 - 2.6)
        if (s > 2.15 and abs(w) > p[7] - .4) or (s2 > 2.15 and abs(u) > p[5] - .4) or Y > p[6] * .86: r, g, b = .55, .12, .07
        elif Y < p[6] * .28: r, g, b = .30, .20, .16
        elif (u + 102.6) % 10.4 < 5.2 and Y < p[6] * .8: r, g, b = .95, .70, .36  # panneaux éclairés
    elif m == 4: f = 1 - .35 * (1 if (Y % 2.4) < .35 or (u + 1.2 * (math.floor(Y / 2.4) % 2)) % 3.4 < .35 else 0)  # pierres
    elif m == 5: f = .75 + .5 * bru(x * .8, y * .8, z * .8)  # feuillage
    elif m == 6:  # Fuji : neige en haut
        t = Y / p[6] + .10 * math.sin(math.atan2(w, u) * 9 + 2) + .05 * math.sin(math.atan2(w, u) * 23)
        if t > .60: r, g, b = .95, .95, 1.
        f = .85 + .3 * bru(x * .4, y * .2, z * .4)
    elif m == 7: f = .7 + .6 * bru(x * .35, y * .9, z * .35)  # roche
    elif m == 8:  # planches
        f = 1 - .3 * (1 if (u + 100) % 2.2 < .3 else 0)
    elif m == 13:  # étoffe brodée : fleurs rondes en quinconce, galon clair en bas, plis
        an = math.atan2(w, u); k = p[5]; v = Y / k * 2.6; h2 = (an / 6.2832 * 9 + .5 * (math.floor(v) % 2)) % 1 - .5; v2 = v % 1 - .5; q = math.hypot(h2 * 1.15, v2); a5 = .20 + .07 * math.cos(5 * math.atan2(v2, h2)); f = .93 + .09 * math.sin(an * 14)
        if Y < p[6] * .13: r, g, b = .96, .82, .46
        elif q < .07: r, g, b = .95, .75, .33
        elif q < a5: r, g, b = r + (1 - r) * .62, g + (1 - g) * .62, b + (1 - b) * .62
    elif m == 9:  # écailles
        f = .72 + .5 * abs(math.sin(x * 1.3 + z * .6) * math.sin(y * 1.5))
    return r * f, g * f, b * f
@njit(parallel=True, fastmath=True)
def rendre(P, W, H, ech, cx, cy, phi, yaw, sun, amb, sunc, lam, tuile=24, fond=0, brume=0.):
    """Vue orthographique. cx, cy : pixel du point (0,0,0). Rend couleur, présence, ombre au sol."""
    sp, cp, sy, cyw = math.sin(phi), math.cos(phi), math.sin(yaw), math.cos(yaw); R = np.array([cyw, 0., sy]); U = np.array([sy * sp, cp, -cyw * sp]); V = np.array([sy * cp, -sp, -cyw * cp])  # droite, haut, regard
    O = np.zeros((H, W, 6), np.float32); n = P.shape[0]; Tx, Ty = (W + tuile - 1) // tuile, (H + tuile - 1) // tuile; s0 = sun
    for tt in prange(Tx * Ty):
        ty, tx = tt // Tx, tt % Tx; idx = np.empty(n, np.int64); ids = np.empty(n, np.int64); q = 0; qs = 0; mx, my = ((tx + .5) * tuile - cx) / ech, -((ty + .5) * tuile - cy) / ech; rt = tuile * .75 / ech
        near = -1e9
        for i in range(n):
            p = P[i]; a = p[1] * R[0] + p[2] * R[1] + p[3] * R[2]; b = p[1] * U[0] + p[2] * U[1] + p[3] * U[2]
            if (a - mx) ** 2 + (b - my) ** 2 < (p[16] + rt) ** 2: idx[q] = i; q += 1
        pr = 1e9; lo = -1e9
        for k in range(q):
            p = P[idx[k]]; d = p[1] * V[0] + p[2] * V[1] + p[3] * V[2]; pr = min(pr, d - p[16]); lo = max(lo, d + p[16])
        for py in range(ty * tuile, min(H, (ty + 1) * tuile)):
            for px in range(tx * tuile, min(W, (tx + 1) * tuile)):
                a, b = (px + .5 - cx) / ech, -(py + .5 - cy) / ech; ox, oy, oz = R[0] * a + U[0] * b, R[1] * a + U[1] * b, R[2] * a + U[2] * b
                tsol = -oy / V[1] ; t = pr; ok = -1; tm = min(lo, tsol) if fond == 0 else lo
                if q:
                    for _ in range(140):
                        d, j = carte(P, idx, q, ox + V[0] * t, oy + V[1] * t, oz + V[2] * t)
                        if d < .06: ok = j; break
                        t += d * .9
                        if t > tm: break
                if ok < 0: t = tsol
                x, y, z = ox + V[0] * t, oy + V[1] * t, oz + V[2] * t; nx, ny, nz = 0., 1., 0.
                if ok < 0 and fond: continue
                if ok >= 0:
                    e = .12; p = P[ok]; d0 = dist(p, x, y, z); nx = dist(p, x + e, y, z) - d0; ny = dist(p, x, y + e, z) - d0; nz = dist(p, x, y, z + e) - d0; l = math.sqrt(nx * nx + ny * ny + nz * nz) + 1e-9; nx /= l; ny /= l; nz /= l
                # ombre portée : seuls comptent les volumes proches de l'axe du soleil
                X0, Y0, Z0 = x + nx * .5, y + ny * .5, z + nz * .5; qs = 0
                for i in range(n):
                    p = P[i]; ux, uy, uz = p[1] - X0, p[2] - Y0, p[3] - Z0; k = ux * s0[0] + uy * s0[1] + uz * s0[2]
                    if k < -p[16]: continue
                    if ux * ux + uy * uy + uz * uz - k * k < (p[16] + 2) ** 2: ids[qs] = i; qs += 1
                sh = 1.; k = .4
                for _ in range(36):
                    if qs == 0: break
                    d, j = carte(P, ids, qs, X0 + s0[0] * k, Y0 + s0[1] * k, Z0 + s0[2] * k)
                    if d < .04: sh = 0.; break
                    sh = min(sh, 7 * d / k + (max(0., k - 45) / 50) ** 2); k += max(.3, d)
                    if k > 95: break
                if ok < 0:
                    O[py, px, 4] = 1 - sh; continue
                oc = 1.
                for r_, w_ in ((1.5, .32), (4., .11), (9., .035)):
                    d, j = carte(P, idx, q, x + nx * r_, y + ny * r_, z + nz * r_); oc -= w_ * max(0., r_ - d)
                    if fond == 0: oc -= w_ * .5 * max(0., r_ - (y + ny * r_))
                oc = min(1., max(.12, oc)); p = P[ok]; r, g, bl = couleur(p, x, y, z, ny); L = max(0., nx * s0[0] + ny * s0[1] + nz * s0[2]) * sh; ha = .55 + .45 * ny
                hx_, hy_, hz_ = s0[0] - V[0], s0[1] - V[1], s0[2] - V[2]; l = math.sqrt(hx_ ** 2 + hy_ ** 2 + hz_ ** 2); sp_ = max(0., (nx * hx_ + ny * hy_ + nz * hz_) / l) ** 40 * p[15] * sh; R0, R1, R2 = amb[0] * oc * ha + sunc[0] * L, amb[1] * oc * ha + sunc[1] * L, amb[2] * oc * ha + sunc[2] * L
                for i in range(lam.shape[0]):
                    dx, dy, dz = lam[i, 0] - x, lam[i, 1] - y, lam[i, 2] - z; d2 = dx * dx + dy * dy + dz * dz; at = 1 / (1 + d2 / (lam[i, 6] ** 2)) ** 2
                    if at < .003: continue
                    k = (max(0., (nx * dx + ny * dy + nz * dz) / math.sqrt(d2 + 1e-6)) * .8 + .2) * at * (.4 + .6 * oc); R0 += lam[i, 3] * k; R1 += lam[i, 4] * k; R2 += lam[i, 5] * k
                em = p[17]; O[py, px, 0] = r * (R0 + em) + sp_; O[py, px, 1] = g * (R1 + em) + sp_ * .9; O[py, px, 2] = bl * (R2 + em) + sp_ * .75; O[py, px, 3] = 1; O[py, px, 5] = p[19]
    return O
hx = lambda s: tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4))
VERM, TUILE, CHAUME, BOIS, BLANC, PIN, SAK, ORJ, PIER, MOUS, ERA = 'd8412c', '46506a', '8c6b48', '7a5236', 'f3ead8', '2f6a4c', 'f6a3bd', 'e9bd55', '9a96a0', '5f8a4a', 'd4602e'
class Sc:
    def __init__(s, seed=1): s.P = []; s.r = np.random.default_rng(seed); s.lam = []; s.ox = s.oy = s.oz = 0.; s.f = 1.; s.a0 = 0.
    def add(s, t, x, y, z, a, b, c, col, ang=0, d=0., e=0., n=0., mot=0, bri=0., R=None, em=0., r2=0., sol=0):
        f = s.f; ca, sa = math.cos(s.a0), math.sin(s.a0); X, Z = x * ca - z * sa, x * sa + z * ca; col = hx(col) if isinstance(col, str) else col
        if t == 4: a, c = a * ca - c * sa, a * sa + c * ca
        l = {0: math.sqrt(a * a + c * c + b * b), 1: math.hypot(max(a, c), b), 2: max(a, b, c), 3: math.sqrt(a * a + c * c + b * b), 4: math.sqrt(a * a + b * b + c * c) + max(d, e), 5: a + b, 6: math.hypot(a, b) * 1.2}[t] + n + 1
        if t in (0, 1, 3, 5): ech = (f, f, f)
        d2, e2 = (d * f, e * f) if t in (0, 4) else (d, e * f if t == 3 else e); cc = c * f if t != 6 else c
        s.P.append([t, s.ox + X * f, s.oy + y * f, s.oz + Z * f, math.radians(ang) + s.a0 if t != 6 else 0, a * f, b * f, cc, d2, e2, *col, n * f, mot, bri, l * f, em, r2 * (f if t != 3 else 1), sol])
    def bo(s, x, y, z, L, h, l, c, ang=0, fruit=0., mot=0, **k): s.add(0, x, y, z, L / 2, h, l / 2, c, ang, d=fruit, mot=mot, **k)
    def cy(s, x, y, z, r, h, c, rt=None, **k): s.add(1, x, y, z, r, h, r if rt is None else rt, c, **k)
    def el(s, x, y, z, a, b, c, col, **k): s.add(2, x, y, z, a, b, c, col, **k)
    def cap(s, p, q, r, c, rf=None, **k): s.add(4, *p, q[0] - p[0], q[1] - p[1], q[2] - p[2], c, d=r, e=r if rf is None else rf, **k)
    def toit(s, x, y, z, L, h, l, c=TUILE, ang=0, croupe=0., rel=1.5, pig=0., mot=1, or_=True, fait='2c2f40'):
        """Toit à deux pans (croupe=0), en croupe (1), ou irimoya (pig>0 : pignon posé sur la croupe)."""
        a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); W = lambda u, w: (x + u * ca - w * sa, z + u * sa + w * ca)
        if pig: s.add(3, x, y, z, L / 2, h, l / 2, c, ang, d=1., e=rel, mot=mot); hh, LL, ll = h * .74, L - l * .62, l * .62; yy = y + h * .35; s.add(3, x, yy, z, LL / 2, hh, ll / 2, c, ang, d=0., e=.3, mot=mot); top = yy + hh; k = LL
        else: s.add(3, x, y, z, L / 2, h, l / 2, c, ang, d=croupe, e=rel, mot=mot); top = y + h; k = L - l * croupe * .92
        if not or_: return top
        s.bo(x, top - h * .07, z, k + .6, h * .10 + .9, 1.5, fait, ang); q = h * .10 + .9
        for u in (-1, 1): p = W(u * (k / 2 + .2), 0); s.bo(p[0], top - h * .09, p[1], 1.3, q + 1.5, 2.2, fait, ang, fruit=.3); s.el(p[0], top + q * .35, p[1], .85, .85, .85, ORJ, bri=.5)
        return top
    def corps(s, x, y, z, L, h, l, ang=0, mot=3, c=BLANC): s.bo(x, y, z, L, h, l, c, ang, mot=mot)
    def salle(s, x, z, L, h, l, ang=0, y=0, base=3, toit=TUILE, mot=1, croupe=1., pig=1, ht=None, corps=BLANC, cm=3, deb=1.30, marches=1, bois=VERM, escal=None, gal=1):
        """Salle : socle, galerie à balustrade, colonnes, chevrons, toit courbe."""
        a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); W = lambda u, w: (x + u * ca - w * sa, z + u * sa + w * ca)
        if base: s.bo(x, y, z, L * 1.24, base, l * 1.30, PIER, ang, mot=4)
        yb = y + base; s.corps(x, yb, z, L, h, l, ang, cm, corps); n = max(3, int(L / 7))
        for i in range(n + 1):
            u = -L * .54 + i * L * 1.08 / n; p = W(u, l * .60); s.cy(p[0], yb, p[1], .75, h, bois); s.bo(p[0], yb + h - 2.2, p[1], 2.6, 1., 1.6, bois, ang)
        for w in (0, -.5): p = W(L * .56, l * (w + .1)); s.cy(p[0], yb, p[1], .75, h, bois)
        p = W(0, l * .60); s.bo(p[0], yb + h - 1.4, p[1], L * 1.10, 1.1, 1.1, bois, ang)
        if gal:
            for u0, u1 in ((-.58, -.16), (.16, .58)): p, q = W(u0 * L, l * .64), W(u1 * L, l * .64); [s.cap((p[0], yb + k, p[1]), (q[0], yb + k, q[1]), .28, bois) for k in (1.4, 2.6)]
        if marches:
            for k in range(3): p = W(0, l * .65 + k * 1.3); s.bo(p[0], y, p[1], L * .30, base * (1 - k / 3.2), 1.6, 'b9b4ba', ang)
        s.bo(x, yb + h - .8, z, L * 1.12, 1.4, l * 1.16, bois, ang)
        return s.toit(x, yb + h - .2, z, L * deb, ht or l * .66, l * deb * 1.16, toit, ang, croupe, 1.8, pig, mot)
    def shimmei(s, x, z, L, h, l, ang=0, y=0, col='b98a56', pilotis=5):
        """Sanctuaire ancien : bois nu, pilotis, chaume, poutres croisées (chigi) et rondins (katsuogi)."""
        a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); W = lambda u, w: (x + u * ca - w * sa, z + u * sa + w * ca)
        for u in np.linspace(-L / 2, L / 2, 4):
            for w in (-l / 2, l / 2): q = W(u, w); s.cy(q[0], y, q[1], .9, pilotis + h, col)
        s.bo(x, y + pilotis, z, L * 1.2, 1.2, l * 1.3, col, ang, mot=8); s.bo(x, y + pilotis + 1, z, L, h, l, 'c99b66', ang, mot=8); hh = l * .85; s.add(3, x, y + pilotis + h, z, L * .66, hh, l * .85, CHAUME, ang, d=0., e=.5, mot=2)
        yy = y + pilotis + h + hh; s.bo(x, yy - 1.4, z, L * 1.34, 1.6, 2.4, '6a4a30', ang)
        for u in np.linspace(-L * .45, L * .45, 6): p, q = W(u, -2.4), W(u, 2.4); s.cap((p[0], yy + 1, p[1]), (q[0], yy + 1, q[1]), .85, 'd9b070')
        for u in (-L * .64, L * .64):
            for k in (-1, 1): p, q = W(u, -k * 3), W(u, k * 6.); s.cap((p[0], yy - 4, p[1]), (q[0], yy + 6, q[1]), .55, 'e0b878')
    def torii(s, x, z, H=20, L=None, ang=0, y=0, c=VERM, simple=False):
        L = L or H * .95; a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); W = lambda u: (x + u * ca, z + u * sa); r = H * .055; cap = c if simple else '2a2430'
        for k in (-1, 1): p, q = W(k * L * .40), W(k * L * .35); s.cap((p[0], y, p[1]), (q[0], y + H * .92, q[1]), r, c, r * .85); s.cy(p[0], y, p[1], r * 1.35, H * .07, '2a2430' if not simple else c)
        p, q = W(-L * .46), W(L * .46); s.cap((p[0], y + H * .70, p[1]), (q[0], y + H * .70, q[1]), r * .72, c)
        if simple: p, q = W(-L * .58), W(L * .58); s.cap((p[0], y + H * .95, p[1]), (q[0], y + H * .95, q[1]), r, c); return
        for (u0, y0), (u1, y1) in (((-.64, 1.03), (-.34, .955)), ((-.34, .955), (.34, .955)), ((.34, .955), (.64, 1.03))):
            p, q = W(u0 * L), W(u1 * L); s.cap((p[0], y + H * y0, p[1]), (q[0], y + H * y1, q[1]), r, c); s.cap((p[0], y + H * y0 + r * 1.1, p[1]), (q[0], y + H * y1 + r * 1.1, q[1]), r * .75, cap)
        p = W(0); s.bo(p[0], y + H * .73, p[1], H * .10, H * .18, H * .05, ORJ, ang)
    def pagode(s, x, z, L=18, n=5, h=6, ang=0, y=0, c=VERM):
        s.bo(x, y, z, L * 1.25, 2.5, L * 1.25, PIER, ang, mot=4); yy = y + 2.5
        for i in range(n): f = 1 - i * .10; s.bo(x, yy, z, L * .62 * f, h, L * .62 * f, BLANC, ang, mot=3); yy += h - .3; s.toit(x, yy, z, L * 1.18 * f, h * (.62 if i < n - 1 else 1), L * 1.18 * f, TUILE, ang, 1., 1.6, 0, 1, or_=False); yy += h * .36
        s.cy(x, yy, z, .7, h * 2.2, ORJ, .3, bri=.6); [s.add(5, x, yy + h * (.8 + k * .28), z, 1.3 - k * .15, .3, 0, ORJ, bri=.6) for k in range(4)]
    def chateau(s, x, z, L=30, n=4, ang=0, y=0, c=BLANC, toit='56657a'):
        s.bo(x, y, z, L * 1.35, L * .30, L * 1.08, PIER, ang, fruit=L * .10, mot=4); yy = y + L * .30
        for i in range(n):
            f = 1 - i * .72 / n; h = L * .235; s.bo(x, yy, z, L * f, h, L * .8 * f, c, ang, mot=0, em=.16); s.bo(x, yy + h * .35, z, L * f * 1.005, h * .22, L * .8 * f * 1.005, '3a3440', ang); yy += h; s.toit(x, yy - .4, z, L * f * 1.20, L * .11 * (1.8 if i == n - 1 else 1), L * .8 * f * 1.24, toit, ang, 1. if i < n - 1 else .8, 1.8, 0 if i < n - 1 else .5, 1, or_=i == n - 1); yy += L * .055
        for k in (-1, 1): s.el(x + k * L * .17, yy + L * .20, z, 1.2, 2.4, 1., ORJ, bri=.7)
    def pin(s, x, z, H=18, y=0, c=PIN):
        s.cap((x, y, z), (x + s.r.uniform(-2, 2), y + H * .8, z), H * .05, '5a3c2c', H * .025)
        for k in range(4): t = .42 + .17 * k; R = H * (.36 - .065 * k); s.el(x + s.r.uniform(-1, 1) * H * .10, y + H * t, z + s.r.uniform(-1, 1) * H * .08, R, H * .10, R * .85, c, n=H * .07, mot=5, r2=2.2)
    def cedre(s, x, z, H=24, y=0, c='28583f'): s.cy(x, y, z, H * .04, H * .3, '5a3c2c'); s.cy(x, y + H * .14, z, H * .19, H * .86, c, .3, n=H * .07, mot=5, r2=2.)
    def cerisier(s, x, z, H=16, y=0, c=SAK):
        s.cap((x, y, z), (x, y + H * .5, z), H * .055, '4a3030', H * .035)
        for k in range(6): a = k * 1.05 + s.r.uniform(0, 1); R = H * .27; q = (x + math.cos(a) * R, y + H * s.r.uniform(.60, .82), z + math.sin(a) * R); s.cap((x, y + H * .4, z), q, H * .02, '4a3030'); s.el(*q, H * .24, H * .18, H * .24, c, n=H * .10, mot=5, r2=1.8)
        s.el(x, y + H * .86, z, H * .24, H * .17, H * .24, c, n=H * .10, mot=5, r2=1.8)
    def bosq(s, pts, H=17, m='pin', y=0): [getattr(s, m)(x, z, H * s.r.uniform(.8, 1.2), y=y) for x, z in pts]
    def roc(s, x, z, a, b, c, y=0, col=PIER, n=None): s.el(x, y, z, a, b, c, col, n=n or min(a, b, c) * .45, mot=7, r2=max(3., a * .35))
    def mont(s, x, z, R, H, ex=1.35, col='5a6a72', n=2., cr=0., mot=7, y=0): s.add(6, x, y, z, R, H, ex, col, d=s.r.uniform(0, 6), e=cr, n=n, mot=mot, r2=max(4., R * .12))
    def pont(s, x, z, L, H, l=7, ang=0, y=0, c=VERM):
        a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); W = lambda u, w: (x + u * ca - w * sa, z + u * sa + w * ca); t = np.linspace(-1, 1, 11); Y = y + H * (1 - t * t)
        for i in range(10):
            for w in np.linspace(-l / 2, l / 2, 5): p, q = W(t[i] * L / 2, w), W(t[i + 1] * L / 2, w); s.cap((p[0], Y[i], p[1]), (q[0], Y[i + 1], q[1]), l * .15, 'a87048')
            for w in (-l / 2 - .6, l / 2 + .6): p, q = W(t[i] * L / 2, w), W(t[i + 1] * L / 2, w); s.cap((p[0], Y[i] + 4, p[1]), (q[0], Y[i + 1] + 4, q[1]), .55, c); s.cap((p[0], Y[i], p[1]), (p[0], Y[i] + 4.6, p[1]), .5, c)
        for u in (-.45, .45):
            for w in (-l / 2, l / 2): p = W(u * L / 2, w); s.cy(p[0], y - 4, p[1], .9, H + 3, c)
    def corde(s, p, q, r=1., fleche=2., shide=3):
        """Shimenawa : corde de paille et bandes de papier plié."""
        t = np.linspace(0, 1, 7); P = [(p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k - fleche * 4 * k * (1 - k), p[2] + (q[2] - p[2]) * k) for k in t]; R = [r * (.6 + .4 * math.sin(math.pi * k)) for k in t]
        for i in range(6): s.cap(P[i], P[i + 1], R[i], 'd9b774', R[i + 1], mot=12)
        for k in np.linspace(.2, .8, shide): X = [p[j] + (q[j] - p[j]) * k for j in range(3)]; Y = X[1] - fleche * 4 * k * (1 - k) - r; s.bo(X[0], Y - r * 2.6, X[2], r * 1.1, r * 2.4, .3, 'ffffff', em=.25); s.bo(X[0] + r * .6, Y - r * 4., X[2] + .1, r * 1.1, r * 2., .3, 'ffffff', em=.25)
    def escalier(s, x, z, L, H, P, n=9, ang=0, y=0, c='b3aeb4'):
        a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
        for i in range(n): w = P * (i + .5) / n; s.bo(x - w * sa, y, z + w * ca, L, H * (1 - i / n), P / n + .1, c, ang)
        for k in (-1, 1): s.cap((x + k * L * .55 * ca, y + H + 2, z + k * L * .55 * sa), (x + k * L * .55 * ca - P * sa, y + 2.5, z + k * L * .55 * sa + P * ca), .4, VERM)
    def bete(s, x, z, f=1., c='f4f1ec', y=0, ang=0, oreilles=1, queue=1, assis=1, col2=None):
        """Renard ou lièvre assis, tourné vers le spectateur."""
        a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); W = lambda u, v, w: (x + (u * ca - w * sa) * f, y + v * f, z + (u * sa + w * ca) * f); E = lambda u, v, w, r, r2=None, c_=c: s.el(*W(u, v, w), r * f, (r2 or r) * f, r * f, c_)
        E(0, 2.2, -1., 1.9, 2.3); s.cap(W(0, 2.6, -.4), W(0, 5.4, .8), 1.35 * f, c, .95 * f); E(0, 6.4, 1.2, 1.35); s.cap(W(0, 6.2, 1.6), W(0, 5.8, 3.3), .75 * f, c, .3 * f); [s.cap(W(k * .8, 3.6, .6), W(k * .8, .3, 1.6), .5 * f, c) for k in (-1, 1)]
        for k in (-1, 1):
            if oreilles == 1: s.cap(W(k * .75, 7.2, 1.), W(k * 1.05, 9., .8), .5 * f, c, .12 * f)
            else: s.cap(W(k * .6, 7.2, 1.), W(k * 1.2, 11.2, .2), .55 * f, c, .4 * f)
        if queue: s.cap(W(1.4, 1.2, -2.), W(3.4, 4., -2.6), .7 * f, c, 1.2 * f); s.cap(W(3.4, 4., -2.6), W(3.2, 7., -2.2), 1.2 * f, col2 or c, .25 * f)
    def lanterne(s, x, z, H=7, y=0): s.cy(x, y, z, H * .11, H * .6, PIER); s.cy(x, y, z, H * .24, H * .10, PIER); s.cy(x, y + H * .46, z, H * .17, H * .07, PIER, H * .24); s.bo(x, y + H * .53, z, H * .32, H * .22, H * .32, 'ffd98a', em=.9); s.toit(x, y + H * .74, z, H * .72, H * .24, H * .72, '8b8790', 0, 1., .5, 0, 0, or_=False); s.el(x, y + H * 1., z, H * .06, H * .09, H * .06, PIER)
    def rend(s, W, H, ech, cx, cy, phi=36, yaw=-28, sun=(-.50, .62, .70), amb=(.56, .55, .72), sunc=(1.16, .98, .74), ss=2, fond=0):
        S = np.array(sun, float); S /= np.linalg.norm(S); P = np.array(s.P, float)
        for j in range(len(P)):  # centre des sphères englobantes : large et sûr
            pass
        o = rendre(P, W * ss, H * ss, ech * ss, cx * ss, cy * ss, math.radians(phi), math.radians(yaw), S, np.array(amb, float), np.array(sunc, float), np.array(s.lam, float).reshape(-1, 7), 24, fond)
        return o.reshape(H, ss, W, ss, 6).mean((1, 3))
