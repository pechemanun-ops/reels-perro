"""Perro v3: varias razas (colores, orejas, manchas, tamaño). Basado en perro_hd.py (que no se modifica)."""
import math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from perro_hd import _caps, _suave, _textura, _pintar, X0, X1, Y0, Y1, SS, NEGRO, BLANCO

RAZAS = {
    "border":    dict(c1=(30, 30, 36), c2=(238, 234, 226), oreja="semi"),
    "labrador":  dict(c1=(212, 162, 86), c2=(240, 214, 160), oreja="caida", blancos=False, sh=0.8),
    "dalmata":   dict(c1=(240, 237, 230), c2=(240, 237, 230), oreja="caida", blancos=False, manchas=(28, 28, 34), sh=0.5, c_oreja=(45, 42, 48)),
    "beagle":    dict(c1=(168, 98, 44), c2=(242, 236, 226), oreja="caida", sh=0.9, c_oreja=(95, 52, 22)),
    "chihuahua": dict(c1=(206, 152, 98), c2=(244, 226, 198), oreja="grande", escala=0.72, sh=0.8),
    "husky":     dict(c1=(104, 108, 122), c2=(240, 240, 244), oreja="parada", ojo=(80, 150, 225), sh=1.0),
    "basenji":   dict(c1=(178, 92, 46), c2=(244, 236, 226), oreja="parada", sh=0.9),
    "galgo":     dict(c1=(150, 150, 162), c2=(232, 232, 236), oreja="caida", patas=0.3, grosor=0.72, sh=0.9),
}

def perro(capa, cx, cy, s, t, bow=0.0, cola=40.0, wag=1.0, orejas=0.0, lengua=0.0, boca=0.0, pelo=0.0, alpha=255, andar=0.0, nod=0.0, raza="border"):
    RZ = RAZAS.get(raza, RAZAS["border"]); s = s * RZ.get("escala", 1.0); cy = cy + (1 - RZ.get("escala", 1.0)) * 1.55 * s / RZ.get("escala", 1.0)
    C1 = np.array(RZ["c1"], np.float32); C2 = np.array(RZ["c2"], np.float32); OR = RZ["oreja"]
    w, h = int((X1 - X0) * s * SS), int((Y1 - Y0) * s * SS)
    P = lambda x, y: ((x - X0) * s * SS, (y - Y0) * s * SS); R = lambda r: r * s * SS
    mk = lambda: (Image.new("L", (w, h), 0),)
    g = 1.55 + RZ.get("patas", 0.0); Hx, Hy = -1.05, -0.05; Sx, Sy = 0.95, -0.05 + 0.75 * bow
    far, body, white = Image.new("L", (w, h)), Image.new("L", (w, h)), Image.new("L", (w, h)); oreja_im = Image.new("L", (w, h)); GR = RZ.get("grosor", 1.0)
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
    _caps(db, P(Hx, Hy), P(Sx, Sy), R(0.62 * GR))
    db.ellipse([*P(Sx - 0.45 * GR, Sy - 0.5 * GR), *P(Sx + 0.5 * GR, Sy + 0.78 * GR)], fill=255)
    db.ellipse([*P(Hx - 0.55 * GR, Hy - 0.45 * GR), *P(Hx + 0.45 * GR, Hy + 0.5 * GR)], fill=255)
    rx = Hx - 0.2 + sw; _caps(db, P(Hx - 0.05, Hy + 0.4), P(rx, g - 0.08), R(0.2))
    fx = Sx + 0.1 + 0.95 * bow + sw; _caps(db, P(Sx - 0.05, Sy + 0.35), P(fx, g - 0.08), R(0.2))
    # cuello, cabeza, hocico, oreja
    Hd = (Sx + 0.75 + 0.04 * nod * math.sin(t * 3.1), Sy - 0.95 + 0.25 * bow + 0.09 * nod * math.sin(t * 3.1 + 1) + 0.04 * andar * math.sin(t * 22))
    _caps(db, P(Sx + 0.15, Sy - 0.15), P(*Hd), R(0.42))
    db.ellipse([*P(Hd[0] - 0.55, Hd[1] - 0.55), *P(Hd[0] + 0.55, Hd[1] + 0.52)], fill=255)
    db.ellipse([*P(Hd[0] + 0.12, Hd[1] - 0.08), *P(Hd[0] + 0.98, Hd[1] + 0.4)], fill=255)
    if OR == "caida":
        tip = (Hd[0] - 0.42, Hd[1] + 0.42 - 0.15 * orejas + 0.05 * math.sin(t * 7) * (andar + 0.3))
        do_ = ImageDraw.Draw(oreja_im)
        do_.polygon([P(Hd[0] + 0.02, Hd[1] - 0.47), P(Hd[0] - 0.42, Hd[1] - 0.32), P(*tip), P(Hd[0] - 0.02, Hd[1] + 0.2)], fill=255)
        do_.ellipse([*P(tip[0] - 0.17, tip[1] - 0.26), *P(tip[0] + 0.2, tip[1] + 0.1)], fill=255)
    elif OR in ("parada", "grande"):
        k = 1.35 if OR == "grande" else 1.0
        tip = (Hd[0] - 0.12 - 0.35 * orejas, Hd[1] - 1.0 * k + 0.4 * orejas)
        db.polygon([P(Hd[0] - 0.4 * k, Hd[1] - 0.25), P(Hd[0] + 0.15 * k, Hd[1] - 0.42), P(*tip)], fill=255)
    else:
        tip = (Hd[0] - 0.15 - 0.62 * orejas, Hd[1] - 1.0 + 0.72 * orejas)
        db.polygon([P(Hd[0] - 0.36, Hd[1] - 0.28), P(Hd[0] + 0.12, Hd[1] - 0.46), P(*tip)], fill=255)
    # partes blancas (collar, pecho, hocico, franja, patas, punta de cola)
    if not RZ.get("blancos", True): dw = ImageDraw.Draw(Image.new("L", (w, h)))
    _caps(dw, P(Sx + 0.3, Sy + 0.5), P(Hd[0] + 0.4, Hd[1] + 0.32), R(0.27))
    dw.ellipse([*P(Hd[0] + 0.3, Hd[1] + 0.02), *P(Hd[0] + 1.05, Hd[1] + 0.46)], fill=255)
    _caps(dw, P(Hd[0] + 0.5, Hd[1] + 0.02), P(Hd[0] + 0.36, Hd[1] - 0.42), R(0.055))
    for (a, b) in ((P(rx, g - 0.08), R(0.2)), (P(fx, g - 0.08), R(0.2))): dw.ellipse([a[0] - b, a[1] - b * 1.3, a[0] + b, a[1] + b * 0.6], fill=255)
    dw.ellipse([*P(T2[0] - 0.2, T2[1] - 0.2), *P(T2[0] + 0.2, T2[1] + 0.2)], fill=255)
    man = Image.new("L", (w, h))
    if RZ.get("manchas") is not None:
        dm = ImageDraw.Draw(man); rng = np.random.default_rng(7)
        for _ in range(70):
            x, y = rng.uniform(X0 + 0.4, X1 - 0.4), rng.uniform(Y0 + 0.6, g - 0.1); r = rng.uniform(0.05, 0.11)
            dm.ellipse([*P(x - r, y - r), *P(x + r, y + r)], fill=255)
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
        d.ellipse([*P(ex - 0.09, ey - 0.08), *P(ex + 0.09, ey + 0.08)], fill=tuple(RZ.get("ojo", (160, 100, 40))) + (a,))
        d.ellipse([*P(ex - 0.05, ey - 0.05), *P(ex + 0.05, ey + 0.05)], fill=(10, 8, 8, a))
        d.ellipse([*P(ex + 0.0, ey - 0.06), *P(ex + 0.045, ey - 0.02)], fill=(255, 255, 255, a))
        # interior de la oreja
        if OR != "caida": d.polygon([P(Hd[0] - 0.24, Hd[1] - 0.36), P(Hd[0] + 0.02, Hd[1] - 0.45), P(tip[0] + 0.07 + 0.1 * orejas, tip[1] + 0.2 - 0.1 * orejas)], fill=(95, 70, 80, a))

    mm = (np.asarray(man, np.float32) / 255) * mb
    mo = _suave(np.asarray(oreja_im, np.float32) / 255, sig)
    capas = [(ms, np.array([5, 5, 10], np.float32), 0.0, 0.0), (mf, C1 * 0.62, 0.3, 0.1), (mb * (1 - mw), C1, RZ.get("sh", 1.2), 0.12), (mw, C2, 0.12, 0.02)]
    if RZ.get("manchas") is not None: capas.append((mm, np.array(RZ["manchas"], np.float32), 0.3, 0.05))
    if OR == "caida": capas.append((mo, np.array(RZ.get("c_oreja", C1 * 0.72), np.float32), 0.9, 0.1))
    _pintar(capa, cx + X0 * s, cy + Y0 * s, s, capas, None, extras, alpha / 255)
    Q = lambda x, y: (cx + x * s, cy + y * s)
    return Q(*Hd), Q(Hx, Hy), Q(*T2)

