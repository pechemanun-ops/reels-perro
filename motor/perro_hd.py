"""Perro mejorado (border collie) con silueta orgánica, sombreado, luz de contorno y textura de pelo."""
import math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

SS = 1
X0, X1, Y0, Y1 = -3.4, 3.2, -2.9, 2.0
NEGRO, BLANCO = np.array([30, 30, 36], np.float32), np.array([238, 234, 226], np.float32)
_ruido = {}

def _caps(d, a, b, r, v=255):
    (ax, ay), (bx, by) = a, b; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L * r, dx / L * r
    for px, py in (a, b): d.ellipse([px - r, py - r, px + r, py + r], fill=v)
    d.polygon([(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], fill=v)

def _suave(m, sig):
    m = ndi.gaussian_filter(m, sig); return np.clip((m - 0.35) / 0.3, 0, 1)

def _textura(h, w, s):
    k = (h, w)
    if k not in _ruido:
        rng = np.random.default_rng(11); n = rng.standard_normal((h, w)).astype(np.float32)
        n = ndi.gaussian_filter(n, (0.6 * s / 40, 3.0 * s / 40)); _ruido[k] = n / (np.abs(n).max() + 1e-6)
    return _ruido[k]

def _pintar(capa, ox, oy, s, masks, colores, extras, alpha):
    """masks: lista de (mask float 0..1, color base RGB, sombreado). Compone y pega en capa."""
    h, w = masks[0][0].shape
    rgb = np.zeros((h, w, 3), np.float32); A = np.zeros((h, w), np.float32)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    tex = _textura(h, w, s * SS)
    for m, col, sh, tx in masks:
        c = col[None, None, :] * (1 + sh * (0.55 - yy[..., None]) * 0.9) * (1 + tx * tex[..., None])
        rgb = rgb * (1 - m[..., None]) + c * m[..., None]; A = np.maximum(A, m)
    cuerpo = masks[-1][2] if False else None
    # luz de contorno (arriba) y contorno oscuro suave
    sil = A
    rim = np.clip(sil - np.roll(sil, int(0.06 * s * SS), axis=0), 0, 1) * np.clip(sil, 0, 1)
    rgb += rim[..., None] * np.array([150, 150, 175], np.float32) * 0.55
    borde = np.clip(ndi.gaussian_filter(sil, 0.025 * s * SS) * 1.25 - sil, 0, 1) * (1 - sil)
    rgb = rgb * (1 - borde[..., None]) + np.array([8, 8, 12], np.float32) * borde[..., None]; A = np.maximum(A, borde)
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), A * alpha * 255]).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im); extras(d)
    im = im.resize((w // SS, h // SS), Image.LANCZOS)
    capa.alpha_composite(im, (int(ox), int(oy)))

def perro(capa, cx, cy, s, t, bow=0.0, cola=40.0, wag=1.0, orejas=0.0, lengua=0.0, boca=0.0, pelo=0.0, alpha=255, andar=0.0, nod=0.0):
    w, h = int((X1 - X0) * s * SS), int((Y1 - Y0) * s * SS)
    P = lambda x, y: ((x - X0) * s * SS, (y - Y0) * s * SS); R = lambda r: r * s * SS
    mk = lambda: (Image.new("L", (w, h), 0),)
    g = 1.55; Hx, Hy = -1.05, -0.05; Sx, Sy = 0.95, -0.05 + 0.75 * bow
    far, body, white = Image.new("L", (w, h)), Image.new("L", (w, h)), Image.new("L", (w, h))
    df, db, dw = ImageDraw.Draw(far), ImageDraw.Draw(body), ImageDraw.Draw(white)
    # sombra en el piso
    sombra = Image.new("L", (w, h)); ImageDraw.Draw(sombra).ellipse([*P(Hx - 0.9, g - 0.12), *P(Sx + 1.0 + 0.9 * bow, g + 0.14)], fill=150)
    # patas del fondo
    sw = 0.3 * andar * math.sin(t * 11); up = 0.12 * andar * max(0.0, math.cos(t * 11))
    _caps(df, P(Hx + 0.18, Hy + 0.35), P(Hx + 0.08 - sw, g - 0.08 - up), R(0.18))
    _caps(df, P(Sx + 0.18, Sy + 0.35), P(Sx + 0.28 + 0.9 * bow - sw, g - 0.08 - 0.02 * bow - up), R(0.18))
    # cola
    th = math.radians(cola + wag * 14 * math.sin(t * 13))
    T0 = (Hx - 0.45, Hy - 0.25); T1 = (T0[0] - 0.62 * math.cos(th), T0[1] - 0.62 * math.sin(th))
    th2 = th + math.radians(25); T2 = (T1[0] - 0.6 * math.cos(th2), T1[1] - 0.6 * math.sin(th2))
    _caps(db, P(*T0), P(*T1), R(0.19)); _caps(db, P(*T1), P(*T2), R(0.15))
    # cuerpo, muslo, patas
    _caps(db, P(Hx, Hy), P(Sx, Sy), R(0.62))
    db.ellipse([*P(Sx - 0.45, Sy - 0.5), *P(Sx + 0.5, Sy + 0.78)], fill=255)
    db.ellipse([*P(Hx - 0.55, Hy - 0.45), *P(Hx + 0.45, Hy + 0.62)], fill=255)
    rx = Hx - 0.2 + sw; _caps(db, P(Hx - 0.05, Hy + 0.4), P(rx, g - 0.08), R(0.2))
    fx = Sx + 0.1 + 0.95 * bow + sw; _caps(db, P(Sx - 0.05, Sy + 0.35), P(fx, g - 0.08), R(0.2))
    # cuello, cabeza, hocico, oreja
    Hd = (Sx + 0.75 + 0.04 * nod * math.sin(t * 3.1), Sy - 0.95 + 0.25 * bow + 0.09 * nod * math.sin(t * 3.1 + 1) + 0.04 * andar * math.sin(t * 22))
    _caps(db, P(Sx + 0.15, Sy - 0.15), P(*Hd), R(0.42))
    db.ellipse([*P(Hd[0] - 0.55, Hd[1] - 0.55), *P(Hd[0] + 0.55, Hd[1] + 0.52)], fill=255)
    db.ellipse([*P(Hd[0] + 0.12, Hd[1] - 0.08), *P(Hd[0] + 0.98, Hd[1] + 0.4)], fill=255)
    tip = (Hd[0] - 0.15 - 0.62 * orejas, Hd[1] - 1.0 + 0.72 * orejas)
    db.polygon([P(Hd[0] - 0.36, Hd[1] - 0.28), P(Hd[0] + 0.12, Hd[1] - 0.46), P(*tip)], fill=255)
    # partes blancas (collar, pecho, hocico, franja, patas, punta de cola)
    _caps(dw, P(Sx + 0.3, Sy + 0.5), P(Hd[0] + 0.4, Hd[1] + 0.32), R(0.27))
    dw.ellipse([*P(Hd[0] + 0.3, Hd[1] + 0.02), *P(Hd[0] + 1.05, Hd[1] + 0.46)], fill=255)
    _caps(dw, P(Hd[0] + 0.5, Hd[1] + 0.02), P(Hd[0] + 0.36, Hd[1] - 0.42), R(0.055))
    for (a, b) in ((P(rx, g - 0.08), R(0.2)), (P(fx, g - 0.08), R(0.2))): dw.ellipse([a[0] - b, a[1] - b * 1.3, a[0] + b, a[1] + b * 0.6], fill=255)
    dw.ellipse([*P(T2[0] - 0.2, T2[1] - 0.2), *P(T2[0] + 0.2, T2[1] + 0.2)], fill=255)
    sig = R(0.06)
    mb = _suave(np.asarray(body, np.float32) / 255, sig)
    mw = _suave(np.asarray(white, np.float32) / 255, sig * 0.6) * mb
    mf = _suave(np.asarray(far, np.float32) / 255, sig) * (1 - mb)
    ms = ndi.gaussian_filter(np.asarray(sombra, np.float32) / 255, R(0.08)) * (1 - mb) * (1 - mf) * 0.55

    def extras(d):
        a = int(alpha)
        if pelo > 0.01:   # pelo erizado
            L = math.hypot(Sx - Hx, Sy - Hy); ux, uy = (Sx - Hx) / L, (Sy - Hy) / L; nx, ny = uy, -ux
            for i in range(26):
                k = 0.05 + 0.9 * i / 25; bx, by = Hx + (Sx - Hx) * k + nx * 0.5, Hy + (Sy - Hy) * k + ny * 0.5
                hh = pelo * (0.2 + 0.12 * math.sin(i * 2.3) ** 2)
                for j, c in ((0, (26, 26, 32)), (1, (110, 105, 125))):
                    off = 0.03 * j
                    d.polygon([P(bx - ux * 0.07, by - uy * 0.07), P(bx + ux * 0.07, by + uy * 0.07),
                               P(bx + nx * (hh - off) + ux * 0.04, by + ny * (hh - off) + uy * 0.04)], fill=c + (a,))
        if boca > 0.01:
            d.ellipse([*P(Hd[0] + 0.38, Hd[1] + 0.14), *P(Hd[0] + 0.92, Hd[1] + 0.26 + 0.55 * boca)], fill=(70, 20, 28, a), outline=(20, 10, 12, a), width=int(R(0.03)))
            d.ellipse([*P(Hd[0] + 0.48, Hd[1] + 0.2 + 0.3 * boca), *P(Hd[0] + 0.84, Hd[1] + 0.23 + 0.5 * boca)], fill=(235, 105, 125, a))
        else:
            d.line([P(Hd[0] + 0.45, Hd[1] + 0.3), P(Hd[0] + 0.66, Hd[1] + 0.34), P(Hd[0] + 0.82, Hd[1] + 0.28)], fill=(60, 50, 50, a), width=int(R(0.035)), joint="curve")
        if lengua > 0.01:
            l = lengua; d.ellipse([*P(Hd[0] + 0.8, Hd[1] + 0.14 - 0.12 * l), *P(Hd[0] + 0.96 + 0.2 * l, Hd[1] + 0.38)], fill=(235, 105, 125, a), outline=(150, 50, 70, a), width=int(R(0.02)))
        # nariz con brillo
        d.ellipse([*P(Hd[0] + 0.84, Hd[1] - 0.04), *P(Hd[0] + 1.06, Hd[1] + 0.14)], fill=(14, 12, 14, a))
        d.ellipse([*P(Hd[0] + 0.88, Hd[1] - 0.01), *P(Hd[0] + 0.95, Hd[1] + 0.04)], fill=(140, 140, 150, a))
        # ojo ámbar
        ex, ey = Hd[0] + 0.2, Hd[1] - 0.13
        d.ellipse([*P(ex - 0.12, ey - 0.1), *P(ex + 0.12, ey + 0.1)], fill=(10, 8, 8, a))
        d.ellipse([*P(ex - 0.09, ey - 0.08), *P(ex + 0.09, ey + 0.08)], fill=(160, 100, 40, a))
        d.ellipse([*P(ex - 0.05, ey - 0.05), *P(ex + 0.05, ey + 0.05)], fill=(10, 8, 8, a))
        d.ellipse([*P(ex + 0.0, ey - 0.06), *P(ex + 0.045, ey - 0.02)], fill=(255, 255, 255, a))
        # interior de la oreja
        d.polygon([P(Hd[0] - 0.24, Hd[1] - 0.36), P(Hd[0] + 0.02, Hd[1] - 0.45), P(tip[0] + 0.07 + 0.1 * orejas, tip[1] + 0.2 - 0.1 * orejas)], fill=(95, 70, 80, a))

    capas = [(ms, np.array([5, 5, 10], np.float32), 0.0, 0.0), (mf, NEGRO * 0.6, 0.3, 0.1), (mb * (1 - mw), NEGRO, 1.2, 0.12), (mw, BLANCO, 0.12, 0.02)]
    _pintar(capa, cx + X0 * s, cy + Y0 * s, s, capas, None, extras, alpha / 255)
    Q = lambda x, y: (cx + x * s, cy + y * s)
    return Q(*Hd), Q(Hx, Hy), Q(*T2)

def perro_arriba(capa, cx, cy, s, ang, alpha=255):
    w, h = int(3.4 * s * SS), int(5.0 * s * SS)
    P = lambda x, y: ((x + 1.7) * s * SS, (y + 2.5) * s * SS); R = lambda r: r * s * SS
    body, white = Image.new("L", (w, h)), Image.new("L", (w, h)); db, dw = ImageDraw.Draw(body), ImageDraw.Draw(white)
    for x, y in ((-0.55, -0.6), (0.55, -0.6), (-0.55, 0.75), (0.55, 0.75)): db.ellipse([*P(x - 0.22, y - 0.32), *P(x + 0.22, y + 0.32)], fill=255)
    a = math.radians(ang); T1 = (math.sin(a) * 1.2, 1.0 + math.cos(a) * 1.2)
    _caps(db, P(0, 1.0), P(*T1), R(0.17)); db.ellipse([*P(-0.64, -1.1), *P(0.64, 1.15)], fill=255)
    for x in (-0.42, 0.42): db.ellipse([*P(x - 0.2, -1.8), *P(x + 0.2, -1.25)], fill=255)
    db.ellipse([*P(-0.46, -1.85), *P(0.46, -1.02)], fill=255); db.ellipse([*P(-0.22, -2.25), *P(0.22, -1.55)], fill=255)
    _caps(dw, P(0, -2.2), P(0, -1.45), R(0.09)); _caps(dw, P(-0.45, -1.0), P(0.45, -1.0), R(0.13))
    dw.ellipse([*P(T1[0] - 0.2, T1[1] - 0.2), *P(T1[0] + 0.2, T1[1] + 0.2)], fill=255)
    for x, y in ((-0.55, -0.88), (0.55, -0.88), (-0.55, 1.02), (0.55, 1.02)): dw.ellipse([*P(x - 0.22, y - 0.12), *P(x + 0.22, y + 0.12)], fill=255)
    sig = R(0.06); mb = _suave(np.asarray(body, np.float32) / 255, sig); mw = _suave(np.asarray(white, np.float32) / 255, sig * 0.6) * mb
    def extras(d):
        d.ellipse([*P(-0.09, -2.3), *P(0.09, -2.14)], fill=(14, 12, 14, int(alpha)))
    capas = [(mb * (1 - mw), NEGRO, 0.6, 0.12), (mw, BLANCO, 0.1, 0.02)]
    _pintar(capa, cx - 1.7 * s, cy - 2.5 * s, s, capas, None, extras, alpha / 255)

def ojo(capa, cx, cy, R, w, alpha=255):
    S = int(R * 4) * SS; c = S / 2; r = R * SS
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    rx, ry = r * (0.78 + 0.5 * w), r * (0.6 + 0.3 * w)
    piel = (((xx - c) / (1.9 * r)) ** 2 + ((yy - c) / (1.45 * r)) ** 2) < 1
    rgb = np.zeros((S, S, 3), np.float32) + NEGRO * (1 + 0.15 * _textura(S, S, r)[..., None])
    dentro = (((xx - c) / rx) ** 2 + ((yy - c) / ry) ** 2)
    ix = c + w * 0.62 * r; ir = 0.66 * r; di = np.sqrt((xx - ix) ** 2 + (yy - c) ** 2)
    escl = np.array([246, 242, 234], np.float32) * (1 - 0.25 * np.clip((c - yy) / ry + 0.2, 0, 1))[..., None]
    iris = np.array([175, 110, 40], np.float32) * (0.6 + 0.6 * (1 - di / ir))[..., None]
    ojo_rgb = np.where((di < ir)[..., None], iris, escl)
    ojo_rgb = np.where((di < 0.36 * r)[..., None], np.array([8, 6, 6], np.float32), ojo_rgb)
    anillo = np.clip(1 - np.abs(di - ir) / (0.05 * r), 0, 1); ojo_rgb = ojo_rgb * (1 - 0.7 * anillo[..., None])
    m = np.clip((1 - dentro) * ry / 3, 0, 1)
    rgb = rgb * (1 - m[..., None]) + ojo_rgb * m[..., None]
    borde = np.clip(1 - np.abs(np.sqrt(dentro) - 1) * ry / (0.08 * r), 0, 1)
    rgb = rgb * (1 - borde[..., None]) + np.array([5, 4, 4], np.float32) * borde[..., None]
    hl = np.sqrt((xx - ix - 0.18 * r) ** 2 + (yy - c + 0.2 * r) ** 2) < 0.1 * r
    rgb[hl & (dentro < 1)] = 255
    A = piel.astype(np.float32); A = ndi.gaussian_filter(A, 2) * alpha
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), A]).astype(np.uint8), "RGBA").resize((S // SS, S // SS), Image.LANCZOS)
    capa.alpha_composite(im, (int(cx - S / SS / 2), int(cy - S / SS / 2)))
