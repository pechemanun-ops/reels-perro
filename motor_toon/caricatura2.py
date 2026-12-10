# Historia 2, mismo estilo: "El ladrón de calcetines".
import math, sys
from PIL import Image, ImageDraw
import caricatura as C
from caricatura import elipse, poli, linea, brazo, perro, pop, ease, chispas, corazon, rayas_velocidad, fondo_plano, K, PIEL, W, H

ROSA = (240, 120, 160); PELO_N = (70, 40, 30)
def nina(d, x, y, s=1.0, cara="normal", brazos=("abajo", "abajo"), t=0.0, lupa=False, calcetin=False):
    """Sofi: coletas, playera rosa. (x, y) = pies."""
    S = lambda v: v * s
    for dx in (-40, 40): poli(d, [(x + S(dx) - S(22), y), (x + S(dx) + S(22), y), (x + S(dx) + S(18), y - S(130)), (x + S(dx) - S(18), y - S(130))], PIEL)
    for dx in (-45, 45): elipse(d, x + S(dx), y - S(5), S(40), S(18), (240, 240, 245))
    poli(d, [(x - S(95), y - S(120)), (x + S(95), y - S(120)), (x + S(70), y - S(200)), (x - S(70), y - S(200))], (110, 140, 220))   # falda
    poli(d, [(x - S(75), y - S(190)), (x + S(75), y - S(190)), (x + S(70), y - S(360)), (x - S(70), y - S(360))], ROSA)
    for lado, pose in zip((-1, 1), brazos):
        sx, sy = x + lado * S(70), y - S(340)
        if pose == "arriba": ex, ey = sx + lado * S(80), sy - S(150) + S(10) * math.sin(t * 16)
        elif pose == "frente": ex, ey = sx + lado * S(140), sy + S(20)
        elif pose == "abrazo": ex, ey = sx - lado * S(40), sy + S(60)
        else: ex, ey = sx + lado * S(30), sy + S(150)
        brazo(d, sx, sy, ex, ey, ROSA, S(32))
        if lupa and lado == 1:
            linea(d, [(ex, ey), (ex + S(60), ey - S(60))], K, S(14)); elipse(d, ex + S(95), ey - S(95), S(55), S(55), (200, 235, 255), S(10))
        if calcetin and lado == -1:
            poli(d, [(ex - S(25), ey - S(10)), (ex + S(15), ey - S(10)), (ex + S(15), ey + S(80)), (ex + S(55), ey + S(95)), (ex + S(50), ey + S(125)), (ex - S(25), ey + S(110))], (120, 200, 255), 7)
    cy = y - S(480)
    for lado in (-1, 1): elipse(d, x + lado * S(130), cy - S(20), S(40), S(70), PELO_N)        # coletas
    elipse(d, x, cy, S(115), S(118), PIEL)
    d.chord([x - S(118), cy - S(125), x + S(118), cy + S(40)], 180, 360, fill=PELO_N, outline=K, width=8)
    for lado in (-1, 1):
        ex = x + lado * S(45)
        if cara == "feliz": d.arc([ex - S(22), cy - S(5), ex + S(22), cy + S(30)], 200, 340, fill=K, width=8)
        elif cara == "sospecha": linea(d, [(ex - S(25), cy + S(15)), (ex + S(25), cy + S(15))], K, 10)
        else:
            elipse(d, ex, cy + S(15), S(26), S(30), (255, 255, 255), 7); elipse(d, ex, cy + S(20), S(12), S(14), K, 0)
        if cara in ("enojada", "sospecha"): linea(d, [(ex - lado * S(32), cy - S(8)), (ex + lado * S(28), cy - S(32))], K, 11)
    my = cy + S(70)
    if cara == "grita":
        a = S(34) + S(8) * abs(math.sin(t * 16)); elipse(d, x, my, S(40), a, (150, 40, 50), 7)
    elif cara == "sorpresa": elipse(d, x, my, S(18), S(24), (150, 40, 50), 7)
    elif cara in ("enojada", "sospecha"): linea(d, [(x - S(30), my), (x + S(30), my - S(6))], K, 8)
    else: d.chord([x - S(45), my - S(30), x + S(45), my + S(30)], 0, 180, fill=(150, 40, 50), outline=K, width=7)
    d.ellipse([x - S(95), cy + S(45), x - S(55), cy + S(68)], fill=(245, 150, 150)); d.ellipse([x + S(55), cy + S(45), x + S(95), cy + S(68)], fill=(245, 150, 150))

COLS = [(120, 200, 255), (255, 200, 80), (140, 220, 140), (255, 140, 170), (200, 160, 255)]
def calcetin(d, x, y, s=1.0, k=0, ang=0.0):
    S = lambda v: v * s; c, s_ = math.cos(ang), math.sin(ang)
    R = lambda px, py: (x + px * c - py * s_, y + px * s_ + py * c)
    pts = [R(-S(25), -S(70)), R(S(15), -S(70)), R(S(15), S(20)), R(S(60), S(35)), R(S(55), S(65)), R(-S(25), S(50))]
    poli(d, pts, COLS[k % 5], 7)
    d.line([R(-S(25), -S(40)), R(S(15), -S(40))], fill=(255, 255, 255), width=max(3, int(S(10))))

def huella(d, x, y, s=0.6):
    S = lambda v: v * s
    elipse(d, x, y, S(30), S(26), (120, 80, 60), 0)
    for dx, dy in ((-28, -34), (-9, -46), (11, -46), (30, -34)): elipse(d, x + S(dx), y + S(dy), S(11), S(13), (120, 80, 60), 0)

def casita(d, x, y, s=1.0):
    S = lambda v: v * s
    poli(d, [(x - S(260), y), (x + S(260), y), (x + S(260), y - S(330)), (x - S(260), y - S(330))], (200, 120, 80))
    poli(d, [(x - S(320), y - S(320)), (x, y - S(560)), (x + S(320), y - S(320))], (190, 60, 60))
    d.chord([x - S(130), y - S(260), x + S(130), y + S(10)], 180, 360, fill=(60, 35, 30), outline=K, width=9)
    d.rectangle([x - S(130), y - S(130), x + S(130), y], fill=(60, 35, 30)); linea(d, [(x - S(130), y - S(130)), (x - S(130), y)]); linea(d, [(x + S(130), y - S(130)), (x + S(130), y)])

def fondo_recamara(d, t):
    d.rectangle([0, 0, W, H], fill=(190, 215, 250)); d.rectangle([0, 1420, W, H], fill=(160, 140, 200))
    poli(d, [(650, 1420), (650, 950), (1010, 950), (1010, 1420)], (240, 200, 150))                       # cómoda
    for k in range(3): poli(d, [(670, 970 + 150 * k), (990, 970 + 150 * k), (990, 1100 + 150 * k), (670, 1100 + 150 * k)], (225, 180, 130), 7)
    poli(d, [(690, 970), (970, 970), (990, 1060), (670, 1060)], (90, 70, 60), 7)                          # cajón abierto vacío
def fondo_patio(d, t):
    d.rectangle([0, 0, W, H], fill=(170, 220, 250)); d.rectangle([0, 1250, W, H], fill=(140, 210, 120))
    elipse(d, 880, 300, 90, 90, (255, 230, 120), 0)
    for x in range(0, W, 110): poli(d, [(x, 1250), (x, 980), (x + 45, 940), (x + 90, 980), (x + 90, 1250)], (245, 240, 230), 6)

def cachorro(d, x, y, s, t, k, z=True):
    S = lambda v: v * s
    elipse(d, x, y, S(55), S(35), (196, 140, 90)); elipse(d, x + S(40), y - S(30), S(36), S(32), (196, 140, 90))
    elipse(d, x + S(15), y - S(30), S(12), S(22), (150, 100, 60)); elipse(d, x + S(66), y - S(30), S(12), S(22), (150, 100, 60))
    for dx in (28, 52): d.arc([x + S(dx) - S(9), y - S(40), x + S(dx) + S(9), y - S(28)], 200, 340, fill=K, width=5)
    elipse(d, x + S(40), y - S(18), S(6), S(5), K, 0)
    if z: d.text((x + S(70), y - S(90) - 30 * ((t * 1.5 + k * 0.4) % 1)), "z", fill=(255, 255, 255), font=C.F_CAP)

# tomas
def t1(d, t): fondo_recamara(d, t); nina(d, 330, 1600, 1.15, "grita", ("arriba", "abajo"), t, calcetin=True)
def t2(d, t): fondo_plano(d, (250, 120, 150)); rayas_velocidad(d, t); nina(d, 540, 2550, 2.3, "grita", ("abajo", "abajo"), t)
def t3(d, t): fondo_plano(d, (70, 50, 110)); nina(d, 520, 2350, 2.0, "sospecha", ("abajo", "frente"), t, lupa=True)
def t4(d, t):
    fondo_plano(d, (230, 220, 200)); d.rectangle([0, 1250, W, H], fill=(200, 170, 130))
    for k in range(4):
        if t > 0.25 * k: calcetin(d, 180 + 240 * k, 1450 - 40 * (k % 2), 1.3 * pop(t, 0.25 * k), k, 0.4 * (k % 2 - 0.5))
    nina(d, 120 + 80 * ease(t / 1.2), 1250, 0.55, "sospecha", ("abajo", "frente"), t, lupa=True)
def t5(d, t):
    fondo_patio(d, t); casita(d, 760, 1500, 1.0)
    for k in range(6): huella(d, 120 + 95 * k, 1650 - 25 * k + (14 if k % 2 else -14), 0.8) if t > 0.12 * k else None
    calcetin(d, 330, 1530, 0.8, 1, 0.9); calcetin(d, 560, 1470, 0.8, 3, -0.5)
def t6(d, t): fondo_plano(d, (230, 70, 70)); rayas_velocidad(d, t); nina(d, 540 + 40 * math.sin(t * 20), 2150, 1.6, "enojada", ("arriba", "arriba"), t)
def t7(d, t):
    fondo_patio(d, t); casita(d, 540, 2250, 2.2)
    h = perro(d, 380, 2080, 1.5, "miedo", t, cola=False)
    calcetin(d, h[0] + 20, h[1] + 150, 1.3, 0, 1.4)
def t8(d, t): fondo_plano(d, (180, 210, 250)); nina(d, 540, 2350, 2.0, "sorpresa", ("abajo", "abajo"), t)
def t9(d, t):
    fondo_plano(d, (60, 40, 45)); elipse(d, 540, 1350, 420, 170, (110, 80, 70), 0)
    for k in range(9): calcetin(d, 260 + 70 * k, 1300 + 40 * math.sin(k), 1.0, k, k * 0.8)                # nido de calcetines
    perro(d, 330, 1360, 0.9, "feliz", t)
    for k, x in enumerate((560, 720, 880)): cachorro(d, x, 1330 + 6 * math.sin(t * 3 + k), 1.4, t, k)
    chispas(d, t, 10, (255, 240, 180))
def t10(d, t):
    fondo_plano(d, (250, 200, 215)); nina(d, 420, 1750, 1.2, "feliz", ("abrazo", "abrazo"), t)
    perro(d, 680, 1650, 0.7, "feliz", t)
    for k in range(3): cachorro(d, 560 + 150 * k, 1800, 1.3, t, k, z=False)
    for k in range(6): corazon(d, 150 + k * 160, 1250 - ((t * 280 + k * 150) % 800), 36 + 8 * (k % 3))

C.OUT = "final_hist/caricatura2.mp4"
C.TOMAS[:] = [
    ("¡Mamá! ¡Alguien se está robando mis calcetines!", "¡ALGUIEN SE ESTÁ ROBANDO MIS CALCETINES!", t1, 0.0),
    ("¡Otra vez!", "¡OTRA VEZ!", t2, 0.0),
    ("Hoy voy a atrapar al ladrón.", "HOY VOY A ATRAPAR AL LADRÓN", t3, 0.0),
    ("Uno, dos, tres, cuatro calcetines.", "UNO... DOS... TRES... CUATRO", t4, 1.3),
    ("Y huellas... directo al patio.", "Y HUELLAS... DIRECTO AL PATIO", t5, 0.0),
    ("¡Te tengo, ladrón!", "¡TE TENGO, LADRÓN!", t6, 0.0),
    (None, "", t7, 0.8),
    ("¿Canela?", "¿CANELA?", t8, 0.0),
    ("Le estaba haciendo una camita a sus bebés.", "LE ESTABA HACIENDO UNA CAMITA A SUS BEBÉS", t9, 1.2),
    ("Bueno... quédense con todos.", "BUENO... QUÉDENSE CON TODOS", t10, 1.6),
]

if __name__ == "__main__":
    if "--prev" in sys.argv:
        tiles = []
        for v, cap, fn, dmin in C.TOMAS:
            im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); fn(d, 0.9); C.caption(d, cap); tiles.append(im.resize((216, 384)))
        c = Image.new("RGB", (216 * 5, 384 * 2))
        for k, im in enumerate(tiles): c.paste(im, ((k % 5) * 216, (k // 5) * 384))
        c.save("trabajo_car/prev2.png")
    else: C.main()
