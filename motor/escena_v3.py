"""Humano, objetos y acciones para la serie v3 (perro que interactúa con su ambiente y con su humano)."""
import math
import numpy as np
from PIL import Image, ImageDraw

PIEL, PELO_H = (226, 182, 146), (58, 38, 28)
CAMISA, PANT, ZAP = (70, 132, 205), (48, 54, 78), (30, 30, 34)

def _cap(d, a, b, r, col):
    (ax, ay), (bx, by) = a, b; L = math.hypot(bx - ax, by - ay) or 1
    nx, ny = -(by - ay) / L * r, (bx - ax) / L * r
    d.ellipse([ax - r, ay - r, ax + r, ay + r], fill=col); d.ellipse([bx - r, by - r, bx + r, by + r], fill=col)
    d.polygon([(ax + nx, ay + ny), (bx + nx, by + ny), (bx - nx, by - ny), (ax - nx, ay - ny)], fill=col)

def humano(capa, x, piso, t, accion="parado", objetivo=None, alpha=1.0, k_lanzar=0.0):
    """Persona de perfil mirando a la izquierda. objetivo = (x, y) adonde va la mano al acariciar."""
    S = 2; F = 1.15; w, h = int(520 * F), int(900 * F)
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ox, oy = x - w / 2, piso - h + 20
    Q = lambda px, py: ((x + (px - x) * F - ox) * S, (piso + (py - piso) * F - oy) * S)
    if objetivo: objetivo = (x + (objetivo[0] - x) / F, piso + (objetivo[1] - piso) / F)
    resp = 4 * math.sin(t * 2.4)
    agach = 70 if accion == "acaricia" else 0
    cad = (x, piso - 330 + agach * 0.6); hom = (x - 18 - agach * 0.5, piso - 560 + agach + resp); cab = (hom[0] - 18 - agach * 0.2, hom[1] - 105)
    # sombra
    d.ellipse([*Q(x - 120, piso - 14), *Q(x + 110, piso + 16)], fill=(0, 0, 0, int(70 * alpha)))
    # piernas (atrás y adelante)
    for dx, tono in ((22, 0.8), (-18, 1.0)):
        rod = (cad[0] + dx - agach * 0.5, cad[1] + 150 - agach * 0.3)
        c = tuple(int(v * tono) for v in PANT) + (int(255 * alpha),)
        _cap(d, Q(*cad), Q(*rod), 30 * S * F, c); _cap(d, Q(*rod), Q(cad[0] + dx, piso - 20), 27 * S * F, c)
        d.rounded_rectangle([*Q(cad[0] + dx - 50, piso - 38), *Q(cad[0] + dx + 22, piso)], radius=14 * S * F, fill=ZAP + (int(255 * alpha),))
    # brazo de atrás
    _cap(d, Q(hom[0] + 10, hom[1] + 20), Q(hom[0] + 30, hom[1] + 190), 22 * S * F, tuple(int(v * 0.8) for v in CAMISA) + (int(255 * alpha),))
    # torso
    _cap(d, Q(*hom), Q(*cad), 62 * S * F, CAMISA + (int(255 * alpha),))
    # cuello y cabeza
    _cap(d, Q(hom[0] - 4, hom[1] - 10), Q(cab[0] + 6, cab[1] + 40), 22 * S * F, PIEL + (int(255 * alpha),))
    d.ellipse([*Q(cab[0] - 62, cab[1] - 70), *Q(cab[0] + 58, cab[1] + 62)], fill=PIEL + (int(255 * alpha),))
    d.chord([*Q(cab[0] - 66, cab[1] - 78), *Q(cab[0] + 64, cab[1] + 30)], 160, 360, fill=PELO_H + (int(255 * alpha),))
    d.ellipse([*Q(cab[0] + 8, cab[1] - 40), *Q(cab[0] + 64, cab[1] + 40)], fill=PELO_H + (int(255 * alpha),))
    d.ellipse([*Q(cab[0] - 70, cab[1] - 8), *Q(cab[0] - 52, cab[1] + 14)], fill=PIEL + (int(255 * alpha),))  # nariz
    d.ellipse([*Q(cab[0] - 38, cab[1] - 14), *Q(cab[0] - 26, cab[1] - 2)], fill=(30, 22, 20, int(255 * alpha)))  # ojo
    d.arc([*Q(cab[0] - 52, cab[1] + 6), *Q(cab[0] - 18, cab[1] + 34)], 20, 120, fill=(150, 60, 60, int(255 * alpha)), width=int(4 * S * F))
    # brazo de adelante según la acción
    if accion == "acaricia" and objetivo:
        tx, ty = objetivo; tx += 18 * math.sin(t * 6); ty += -6 + 6 * math.sin(t * 6)
        codo = ((hom[0] + tx) / 2 + 10, (hom[1] + ty) / 2 + 40)
    elif accion == "lanza":
        a = math.radians(-60 + 170 * k_lanzar); L = 230
        tx, ty = hom[0] - L * math.cos(a) * 0.9, hom[1] + L * math.sin(a) * 0.9 - 40
        codo = ((hom[0] + tx) / 2, (hom[1] + ty) / 2 + 20)
    elif accion == "saluda":
        a = math.radians(70 + 25 * math.sin(t * 9)); tx, ty = hom[0] - 120 * math.cos(a) - 40, hom[1] - 200 * math.sin(a)
        codo = (hom[0] - 60, hom[1] - 20)
    else:
        tx, ty = hom[0] - 10 + 6 * math.sin(t * 2), hom[1] + 220; codo = (hom[0] - 20, hom[1] + 110)
    _cap(d, Q(hom[0] - 5, hom[1] + 15), Q(*codo), 23 * S * F, CAMISA + (int(255 * alpha),))
    _cap(d, Q(*codo), Q(tx, ty), 19 * S * F, PIEL + (int(255 * alpha),))
    d.ellipse([*Q(tx - 24, ty - 22), *Q(tx + 24, ty + 22)], fill=PIEL + (int(255 * alpha),))
    im = im.resize((w, h), Image.LANCZOS)
    capa.alpha_composite(im, (int(ox), int(oy)))
    return (x + (tx - x) * F, piso + (ty - piso) * F)

def pelota(d, x, y, r=34, alpha=1.0, giro=0.0):
    a = int(255 * alpha)
    d.ellipse([x - r + 6, y + r - 6, x + r + 6, y + r + 6], fill=(0, 0, 0, int(60 * alpha)))
    d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 60, 50, a), outline=(120, 20, 20, a), width=3)
    d.arc([x - r * 0.8, y - r * 0.8, x + r * 0.8, y + r * 0.8], 30 + giro, 150 + giro, fill=(255, 235, 90, a), width=7)
    d.ellipse([x - r * 0.5, y - r * 0.6, x - r * 0.15, y - r * 0.3], fill=(255, 190, 180, a))

def plato(d, x, piso, t, alpha=1.0):
    a = int(255 * alpha)
    d.ellipse([x - 95, piso - 12, x + 95, piso + 16], fill=(0, 0, 0, int(60 * alpha)))
    d.polygon([(x - 95, piso - 50), (x + 95, piso - 50), (x + 70, piso), (x - 70, piso)], fill=(60, 120, 220, a))
    d.ellipse([x - 95, piso - 66, x + 95, piso - 34], fill=(40, 95, 190, a))
    d.ellipse([x - 80, piso - 62, x + 80, piso - 38], fill=(140, 205, 250, a))
    for k in range(3):   # gotas que salpican
        ph = (t * 1.7 + k * 0.33) % 1.0; gx = x - 30 + k * 30 + 60 * (ph - 0.5); gy = piso - 70 - 90 * math.sin(math.pi * ph)
        d.ellipse([gx - 7, gy - 10, gx + 7, gy + 8], fill=(150, 210, 255, int(a * (1 - ph))))
    d.text((x - 50, piso - 32), "", fill=(255, 255, 255, a))

def olor(d, x, y, t, alpha=1.0):
    """Rastro de olor: líneas onduladas que suben hacia la nariz."""
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1.0; a = int(200 * alpha * math.sin(math.pi * ph))
        pts = [(x + 120 - 160 * ph + 14 * math.sin(j * 0.9 + t * 5 + k), y + 40 - 20 * k - j * 6) for j in range(12)]
        d.line(pts, fill=(255, 255, 255, a), width=6, joint="curve")

def hueso(d, x, y, alpha=1.0, ang=0.0):
    a = int(255 * alpha); c = (246, 238, 220, a); o = (150, 130, 100, a)
    d.rounded_rectangle([x - 55, y - 12, x + 55, y + 12], radius=10, fill=c, outline=o, width=3)
    for dx in (-55, 55):
        for dy in (-14, 14): d.ellipse([x + dx - 18, y + dy - 18, x + dx + 18, y + dy + 18], fill=c, outline=o, width=3)
