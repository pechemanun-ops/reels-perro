# Historia 3, mismo estilo, gancho fuerte: "Algo se come la comida de mi perro".
import math, sys
from PIL import Image, ImageDraw, ImageFont
import caricatura as C
from caricatura import elipse, poli, linea, perro, pop, ease, chispas, corazon, rayas_velocidad, fondo_plano, K, W, H
from caricatura2 import nina

HUSKY = dict(c1=(150, 160, 175), c2=(110, 118, 132), panza=(245, 245, 250), iris=(90, 170, 240), orejas="paradas")
CHIHU = dict(c1=(235, 200, 150), c2=(215, 170, 120), panza=(250, 235, 210), orejas="grandes")

def plato(d, x, y, s=1.0, lleno=True, col=(70, 140, 220)):
    S = lambda v: v * s
    poli(d, [(x - S(130), y - S(60)), (x + S(130), y - S(60)), (x + S(100), y), (x - S(100), y)], col)
    elipse(d, x, y - S(60), S(130), S(30), tuple(max(0, c - 40) for c in col))
    if lleno:
        for k in range(7): elipse(d, x - S(90) + S(30) * k, y - S(70) - S(10) * (k % 2), S(20), S(14), (170, 110, 60), 5)
    else: elipse(d, x, y - S(60), S(105), S(18), (50, 40, 40), 0)

def monstruo(d, x, y, s, t, ojos=(255, 230, 60)):
    """Sombra enorme: picos, ojos que brillan y dientes que mastican."""
    S = lambda v: v * s; m = abs(math.sin(t * 14))
    pts = []
    for k in range(26):
        a = math.pi + k * math.pi / 25; r = S(330) * (1.0 if k % 2 else 1.18) + S(10) * math.sin(t * 9 + k)
        pts.append((x + r * math.cos(a), y + r * math.sin(a) * 1.15))
    d.polygon(pts + [(x + S(330), y + S(60)), (x - S(330), y + S(60))], fill=(15, 10, 20))
    for lado in (-1, 1):
        elipse(d, x + lado * S(110), y - S(170), S(55), S(32), ojos, 0); elipse(d, x + lado * S(110), y - S(170), S(16), S(26), (15, 10, 20), 0)
    boca = S(40) + S(70) * m
    d.ellipse([x - S(170), y - S(60), x + S(170), y - S(60) + boca * 2], fill=(120, 20, 30))
    for k in range(7):  # dientes
        dx = x - S(150) + S(50) * k
        d.polygon([(dx, y - S(55)), (dx + S(40), y - S(55)), (dx + S(20), y - S(5))], fill=(250, 250, 240))
        d.polygon([(dx, y - S(65) + boca * 2), (dx + S(40), y - S(65) + boca * 2), (dx + S(20), y - S(110) + boca * 2)], fill=(250, 250, 240))

def cocina_dia(d):
    d.rectangle([0, 0, W, H], fill=(255, 236, 180)); d.rectangle([0, 1380, W, H], fill=(230, 190, 120))
    poli(d, [(0, 900), (600, 900), (600, 1380), (0, 1380)], (240, 150, 100))
    for k in range(3): poli(d, [(30 + 190 * k, 940), (190 + 190 * k, 940), (190 + 190 * k, 1340), (30 + 190 * k, 1340)], (225, 130, 85), 7)
    poli(d, [(-20, 860), (640, 860), (640, 905), (-20, 905)], (250, 250, 250))

def vision_nocturna(d, t):
    d.rectangle([0, 0, W, H], fill=(20, 60, 25)); d.rectangle([0, 1380, W, H], fill=(30, 80, 35))
    for y in range(0, H, 8): d.line([(0, y), (W, y)], fill=(25, 70, 30), width=2)
    if int(t * 3) % 2 == 0: elipse(d, 120, 560, 22, 22, (240, 50, 50), 0)
    f = ImageFont.truetype(C.FUENTE, 54); d.text((160, 530), "REC  03:00 AM", font=f, fill=(170, 255, 170))
    for x0, y0 in ((60, 480), (W - 60, 480), (60, 1700), (W - 60, 1700)):  # esquinas de cámara
        sx = 1 if x0 < W / 2 else -1; sy = 1 if y0 < H / 2 else -1
        linea(d, [(x0, y0 + sy * 90), (x0, y0), (x0 + sx * 90, y0)], (170, 255, 170), 8)

def oscuro_linterna(d, cx, cy, r):
    d.ellipse([cx - 2600, cy - 2600, cx + 2600, cy + 2600], outline=(10, 8, 15), width=2600 - int(r))

# tomas
def h1(d, t):  # GANCHO
    fondo_plano(d, (35, 25, 50)); d.rectangle([0, 1450, W, H], fill=(50, 40, 60))
    plato(d, 540, 1560, 1.6, lleno=(t < 0.7)); monstruo(d, 540, 1350 + 10 * math.sin(t * 20), 1.35, t)
    for k in range(6):  # migajas que saltan
        ph = (t * 2.2 + k * 0.17) % 1; d.ellipse([480 + 30 * k - 12, 1450 - 300 * math.sin(ph * math.pi) - 10, 480 + 30 * k + 12, 1450 - 300 * math.sin(ph * math.pi) + 10], fill=(170, 110, 60))
def h2(d, t):
    cocina_dia(d); nina(d, 360, 1650, 1.0, "feliz", ("frente", "abajo"), t)
    plato(d, 720, 1640, 1.0, lleno=t > 0.6); perro(d, 860, 1600, 0.6, "feliz", t, **HUSKY)
    if t < 0.7:
        for k in range(5): elipse(d, 600 + 10 * k, 1250 + ((t * 900 + k * 60) % 330), 14, 10, (170, 110, 60), 4)
def h3(d, t): fondo_plano(d, (255, 236, 180)); plato(d, 540, 1350, 2.6 * max(pop(t), 0.01), lleno=False)
def h4(d, t):
    fondo_plano(d, (180, 200, 225)); perro(d, 430, 2000, 2.3, "miedo", t, **HUSKY)
    for k in range(3): d.arc([700 + 40 * k, 1500 - 40 * k, 820 + 40 * k, 1620 - 40 * k], 300, 420, fill=K, width=8)  # gruñido de panza
def h5(d, t):
    fondo_plano(d, (70, 50, 110)); nina(d, 470, 2350, 2.0, "sospecha", ("abajo", "frente"), t)
    poli(d, [(760, 1430), (960, 1430), (960, 1560), (760, 1560)], (40, 40, 50)); elipse(d, 860, 1495, 45, 45, (120, 170, 230), 8)
def h6(d, t): vision_nocturna(d, t); plato(d, 540, 1500, 1.5, lleno=True)
def h7(d, t):
    vision_nocturna(d, t); plato(d, 540, 1500, 1.5, lleno=(t < 0.8))
    s = 1.3 * ease(t / 0.35); monstruo(d, 540, 1300, max(s, 0.01), t, ojos=(220, 255, 220)) if s > 0.02 else None
def h8(d, t):
    fondo_plano(d, (230, 70, 70)); rayas_velocidad(d, t); nina(d, 540 + 30 * math.sin(t * 22), 2150, 1.6, "enojada", ("frente", "arriba"), t)
def h9(d, t):
    fondo_plano(d, (60, 50, 60)); plato(d, 620, 1450, 1.1, lleno=False)
    hx, hy = perro(d, 430, 1460, 0.75, "miedo", t, **CHIHU)
    elipse(d, hx - 40, hy + 40, 34, 26, (235, 200, 150)); elipse(d, hx + 40, hy + 40, 34, 26, (235, 200, 150))  # cachetes llenos
    r = 70 + 330 * ease(t / 0.4); oscuro_linterna(d, 520, 1300, r)
def h10(d, t):
    fondo_plano(d, (250, 220, 170)); poli(d, [(300, 1500), (780, 1500), (780, 700), (300, 700)], (180, 120, 80))
    poli(d, [(440, 1500), (640, 1500), (640, 1250), (440, 1250)], (120, 80, 55))
    q = (t * 0.9) % 1; perro(d, 400 + 300 * q, 1500, 0.55, "feliz", t, **CHIHU)
    poli(d, [(440, 1250), (640, 1250), (640, 1265 + 60 * abs(math.sin(t * 8))), (440, 1265 + 60 * abs(math.sin(t * 8)))], (150, 100, 70), 6)
def h11(d, t):
    fondo_plano(d, (250, 200, 215)); plato(d, 330, 1600, 1.0, True); plato(d, 760, 1600, 0.7, True, (240, 110, 150))
    perro(d, 260, 1560, 0.75, "feliz", t, **HUSKY); perro(d, 700, 1570, 0.45, "feliz", t, **CHIHU)
    for k in range(6): corazon(d, 150 + k * 160, 1150 - ((t * 280 + k * 150) % 700), 34 + 8 * (k % 3))

C.OUT = "final_hist/caricatura3.mp4"
C.TOMAS[:] = [
    ("¡Algo se está comiendo la comida de mi perro!", "¡ALGO SE ESTÁ COMIENDO LA COMIDA DE MI PERRO!", h1, 0.0),
    ("Todo empezó el lunes.", "TODO EMPEZÓ EL LUNES", h2, 0.0),
    ("En la mañana, el plato estaba vacío.", "EN LA MAÑANA, EL PLATO ESTABA VACÍO", h3, 0.0),
    ("Y Thor no había comido nada.", "Y THOR NO HABÍA COMIDO NADA", h4, 0.0),
    ("Así que puse una cámara.", "ASÍ QUE PUSE UNA CÁMARA", h5, 0.0),
    ("A las tres de la mañana...", "A LAS 3 DE LA MAÑANA...", h6, 0.0),
    ("¡Ahí está!", "¡AHÍ ESTÁ!", h7, 1.0),
    ("¡Te tengo, monstruo!", "¡TE TENGO, MONSTRUO!", h8, 0.0),
    ("Era... un chihuahua chiquitito.", "ERA... UN CHIHUAHUA CHIQUITITO", h9, 0.0),
    ("Se metía por la puerta del perro.", "SE METÍA POR LA PUERTA DEL PERRO", h10, 0.0),
    ("Ahora tiene su propio plato.", "AHORA TIENE SU PROPIO PLATO", h11, 1.6),
]

if __name__ == "__main__":
    if "--prev" in sys.argv:
        tiles = []
        for v, cap, fn, dmin in C.TOMAS:
            im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); fn(d, 0.9); C.caption(d, cap); tiles.append(im.resize((180, 320)))
        c = Image.new("RGB", (180 * 6, 320 * 2))
        for k, im in enumerate(tiles): c.paste(im, ((k % 6) * 180, (k // 6) * 320))
        c.save("trabajo_car/prev3.png")
    else: C.main()
