import sys, json
from decor import *
from taille import *
def poser(im, n, x, y, terre):
    o = np.load(f'sp/{n}.npy'); L = T[n]; h, w = o.shape[:2]; x0, y0 = int(round(x - L * .53)), int(round(y - L * .74)); s = (slice(max(0, y0), min(H, y0 + h)), slice(max(0, x0), min(W, x0 + w))); q = (slice(s[0].start - y0, s[0].stop - y0), slice(s[1].start - x0, s[1].stop - x0)); o = o[q]
    a, sol, om = o[..., 3], np.clip(o[..., 5], 0, 1), o[..., 4]; dur = np.clip(a - sol, 0, 1); p = np.pad(a > .5, 3)
    f = np.clip(nd.distance_transform_edt(np.pad(a > .5, 1))[1:-1, 1:-1] / (L * .055), 0, 1); al = np.where(sol > .5, f * f * (3 - 2 * f) * .94, a); al = np.maximum(al, np.where(sol > .5, 0, a)); hh, ww = a.shape; yy, xx = np.mgrid[0:hh, 0:ww]; bd = np.clip(np.minimum.reduce([xx, ww - 1 - xx, yy, hh - 1 - yy]) / (L * .06), 0, 1); om = om * bd * (1 - a)
    pied = np.clip(G(dur, 6) * 1.2, 0, 1)[..., None] * (1 - al[..., None]); d = im[s] * (1 - .28 * pied) * (1 - om[..., None] * np.array([.58, .52, .36])); c = film(o[..., :3] / np.maximum(a, .02)[..., None]); im[s] = d * (1 - al[..., None]) + c * al[..., None]
def film(x): return np.clip(x, 0, 3) ** .92 * 1.02
def cart(w, h, r): a = Image.new('L', (w * 2, h * 2)); ImageDraw.Draw(a).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], r * 2, fill=255); return np.asarray(a.resize((w, h), Image.LANCZOS)).astype(np.float32) / 255
def loupe(im, R, q, lieux):
    A = np.load(f'f_{q}.npz')['im'].copy(); w, h = R['w'], R['h']; B = im.copy(); sl = (slice(R['y'], R['y'] + h), slice(R['x'], R['x'] + w)); B[sl] = A
    for n in sorted(lieux, key=lambda n: XY[n][1]): poser(B, n, *XY[n], None)
    b = 24; m = cart(w, h, 70); M = cart(w + 2 * b, h + 2 * b, 70 + b); T_ = np.zeros((H, W), np.float32); s2 = (slice(R['y'] - b, R['y'] + h + b), slice(R['x'] - b, R['x'] + w + b)); T_[s2] = M; o = G(np.roll(T_, (22, 14), (0, 1)), 24); im *= (1 - .6 * o)[..., None]
    # rectangle du lieu réel et fils d'or
    x1, y1 = pos(R['lo0'], R['la1']); lab = np.degrees(2 * np.arctan(np.exp(mercy(R['la1']) - h / (w / np.radians(R['larg'])))) - np.pi / 2); x2, y2 = pos(R['lo0'] + R['larg'], lab); L_ = Image.new('L', (W, H)); D = ImageDraw.Draw(L_); D.rounded_rectangle([x1, y1, x2, y2], 12, outline=255, width=5)
    for p, u in R['fils']: D.line([(R['x'] + w * p[0], R['y'] + h * p[1]), (x1 + (x2 - x1) * u[0], y1 + (y2 - y1) * u[1])], fill=255, width=4)
    k = np.asarray(L_.filter(ImageFilter.GaussianBlur(.8))).astype(np.float32)[..., None] / 255; im *= 1 - .55 * G(k, (3, 3, 0)); im[:] = im * (1 - k * .95) + np.array([1., .80, .38]) * k * .95
    d = nd.distance_transform_edt(np.pad(M > .5, 1))[1:-1, 1:-1]; t = np.clip(d / b, 0, 1); cad = np.where((t < .16)[..., None] | (t > .84)[..., None], np.array([.92, .70, .32]), np.array([.40, .07, .06])) * (.75 + .5 * np.sin(t * np.pi))[..., None]; im[s2] = im[s2] * (1 - M[..., None]) + cad * M[..., None]
    vi = 1 - .5 * np.exp(-nd.distance_transform_edt(np.pad(m > .5, 1))[1:-1, 1:-1] / 16); im[sl] = im[sl] * (1 - m[..., None]) + B[sl] * vi[..., None] * m[..., None]; ov = B - im; return im
if __name__ == '__main__':
    im = np.load('f_japon.npz')['im'].copy(); R1['fils'] = [((.0, .02), (0, 1)), ((.55, -.01), (1, 1))]; R2['fils'] = [((.10, 1.01), (0, 0)), ((.97, 1.01), (1, 0))]
    for n in sorted(MAIN, key=lambda n: XY[n][1]): poser(im, n, *XY[n], None)
    im = loupe(im, R2, 'izumo', IZ); im = loupe(im, R1, 'kinki', KI)
    N = [(700, 60, 700, 120), (1380, 20, 560, 80), (2900, 60, 640, 150), (3180, 230, 330, 80), (-90, 800, 640, 130), (1240, 720, 520, 130), (-120, 2960, 900, 170), (760, 3050, 560, 80), (1500, 3040, 700, 90), (-140, 2120, 360, 110), (2090, 2930, 420, 130), (3300, 1330, 380, 120), (3260, 1950, 420, 130), (1930, 2010, 480, 100), (980, 1010, 420, 80), (2480, 700, 0, 0)][:-1]
    im, m = nuages(im, N); c, a = np.load('br.npz').values() if 0 else branche(1500, 760, 11, chemins=[((256, 4, 0), math.pi + .20, 215, 6.4), ((215, 4, -4), math.pi + .62, 90, 3.6)], dens=1.2)
    Y0, X0 = 0, 1480; s = (slice(Y0, Y0 + 760), slice(X0, X0 + 1500)); om = G(np.roll(a, (26, 18), (0, 1)), 9); im[s] = im[s] * (1 - .45 * om[..., None] * (1 - a[..., None])) ; im[s] = im[s] * (1 - a[..., None]) + film(c)
    r = np.random.default_rng(2); P = Image.new('RGBA', (W, H)); D = ImageDraw.Draw(P)
    for _ in range(90): x, y, q = r.uniform(300, W - 100), r.uniform(200, H - 100), r.uniform(7, 13); t = r.uniform(0, 3.1); pts = [(x + q * (1.0 * math.cos(u) * math.cos(t) - .55 * math.sin(u) * math.sin(t)), y + q * (1.0 * math.cos(u) * math.sin(t) + .55 * math.sin(u) * math.cos(t))) for u in np.linspace(0, 6.28, 14)]; D.polygon(pts, fill=(250, 190 + int(r.integers(30)), 208, 235)); D.line([(x, y), (x + q * math.cos(t), y + q * math.sin(t))], fill=(226, 110, 140, 200), width=2)
    p = np.asarray(P.filter(ImageFilter.GaussianBlur(.6))).astype(np.float32) / 255; im = im * (1 - p[..., 3:]) + p[..., :3] * p[..., 3:]
    Y, X = np.mgrid[0:H, 0:W].astype(np.float32); vg = np.clip(np.hypot((X - W / 2) / W * 1.1, (Y - H / 2) / H * 1.1) - .40, 0, 1) * 1.3; im = im * (1 - vg[..., None] * np.array([.7, .72, .5]))
    im = cadre(np.clip(im, 0, 1)); A = Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)); A.save('japan.png'); json.dump(dict(W=W, H=H, lieux={k: [round(float(v[0])), round(float(v[1]))] for k, v in XY.items() if k in T}), open('japan.json', 'w')); A.resize((1500, round(H * 1500 / W)), Image.LANCZOS).save('v.png')
