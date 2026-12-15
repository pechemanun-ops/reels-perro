# Motor de caricaturas por especificación (estilo plano, contorno grueso, cortes rápidos).
# Uso: python3 toon.py historias.py SLUG [--prev]   (o importar y llamar render(historia))
import math, os, subprocess, sys
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
import caricatura as C
from caricatura import (elipse, poli, linea, brazo, perro, senora, pop, ease, chispas, corazon, rayas_velocidad,
                        fondo_calle, fondo_cuarto, fondo_bano, K, PIEL, W, H, FPS, FUENTE)
from caricatura2 import nina, calcetin, huella, casita, cachorro, fondo_recamara, fondo_patio
from caricatura3 import plato, monstruo, cocina_dia, vision_nocturna, oscuro_linterna

VAR = {"cafe": {}, "husky": dict(c1=(150, 160, 175), c2=(110, 118, 132), panza=(245, 245, 250), iris=(90, 170, 240), orejas="paradas"),
       "chihu": dict(c1=(235, 200, 150), c2=(215, 170, 120), panza=(250, 235, 210), orejas="grandes"),
       "negro": dict(c1=(70, 70, 82), c2=(45, 45, 55), panza=(210, 210, 220)),
       "blanco": dict(c1=(248, 246, 240), c2=(225, 215, 200), panza=(255, 255, 255)),
       "dorado": dict(c1=(240, 190, 100), c2=(215, 160, 70), panza=(250, 230, 190)),
       "gris": dict(c1=(165, 160, 160), c2=(130, 125, 125), panza=(220, 215, 210)),
       "manchas": dict(c1=(245, 245, 245), c2=(60, 60, 70), panza=(255, 255, 255))}

def hombre(d, x, y, s=1.0, cara="normal", brazos=("abajo", "abajo"), t=0.0, pelo=(60, 40, 30), gorra=None, bigote=True,
           ropa=(110, 130, 150), lentes=False, antifaz=False, canas=False):
    S = lambda v: v * s
    for dx in (-45, 45): poli(d, [(x + S(dx) - S(30), y), (x + S(dx) + S(30), y), (x + S(dx) + S(28), y - S(200)), (x + S(dx) - S(28), y - S(200))], (70, 90, 140))
    for dx in (-48, 48): elipse(d, x + S(dx), y - S(5), S(44), S(20), (50, 40, 40))
    poli(d, [(x - S(95), y - S(190)), (x + S(95), y - S(190)), (x + S(85), y - S(400)), (x - S(85), y - S(400))], ropa)
    for lado, pose in zip((-1, 1), brazos):
        sx, sy = x + lado * S(85), y - S(380)
        ex, ey = {"abajo": (sx + lado * S(35), sy + S(170)), "apunta": (sx + lado * S(230), sy - S(30)),
                  "arriba": (sx + lado * S(90), sy - S(180) + S(12) * math.sin(t * 14)), "frente": (sx + lado * S(150), sy + S(30)),
                  "carga": (sx - lado * S(30), sy + S(90)), "tira": (sx + lado * S(200), sy - S(120) + S(160) * ease(t / 0.3))}.get(pose, (sx + lado * S(35), sy + S(170)))
        brazo(d, sx, sy, ex, ey, ropa, S(40))
    cy = y - S(520); pc = (200, 200, 205) if canas else pelo
    elipse(d, x, cy, S(110), S(120), PIEL)
    d.chord([x - S(112), cy - S(122), x + S(112), cy + S(10)], 180, 360, fill=pc, outline=K, width=8)
    if gorra: d.chord([x - S(118), cy - S(140), x + S(118), cy - S(10)], 180, 360, fill=gorra, outline=K, width=8); poli(d, [(x, cy - S(50)), (x + S(170), cy - S(45)), (x + S(160), cy - S(25)), (x, cy - S(28))], gorra, 7)
    if antifaz: d.rectangle([x - S(110), cy - S(15), x + S(110), cy + S(40)], fill=(30, 30, 35))
    for lado in (-1, 1):
        ex = x + lado * S(42)
        if lentes: elipse(d, ex, cy + S(12), S(32), S(32), (255, 255, 255), 7)
        if cara == "feliz": d.arc([ex - S(20), cy, ex + S(20), cy + S(30)], 200, 340, fill=(255, 255, 255) if antifaz else K, width=8)
        else: elipse(d, ex, cy + S(14), S(11), S(13), (255, 255, 255) if antifaz else K, 0)
        if cara in ("enojado", "grita", "malo"): linea(d, [(ex - lado * S(30), cy - S(10)), (ex + lado * S(28), cy - S(32))], K, 12)
        if cara == "triste": linea(d, [(ex - lado * S(30), cy - S(32)), (ex + lado * S(28), cy - S(14))], K, 10)
    my = cy + S(70)
    if bigote: poli(d, [(x - S(55), my - S(22)), (x + S(55), my - S(22)), (x + S(35), my - S(5)), (x - S(35), my - S(5))], pc if not canas else (210, 210, 215), 6)
    if cara == "grita": a = S(30) + S(8) * abs(math.sin(t * 16)); elipse(d, x, my + S(12), S(38), a, (150, 40, 50), 7)
    elif cara == "sorpresa": elipse(d, x, my + S(12), S(18), S(24), (150, 40, 50), 7)
    elif cara in ("enojado", "malo"): linea(d, [(x - S(30), my + S(16)), (x + S(30), my + S(10))], K, 8)
    elif cara == "triste": d.arc([x - S(30), my + S(10), x + S(30), my + S(40)], 200, 340, fill=K, width=8)
    else: d.chord([x - S(40), my - S(10), x + S(40), my + S(40)], 0, 180, fill=(150, 40, 50), outline=K, width=7)

# ---------- objetos ----------
def caja(d, x, y, s=1.0, texto=""):
    S = lambda v: v * s
    poli(d, [(x - S(170), y), (x + S(170), y), (x + S(170), y - S(220)), (x - S(170), y - S(220))], (205, 160, 105))
    poli(d, [(x - S(170), y - S(220)), (x - S(230), y - S(300)), (x - S(60), y - S(240))], (185, 140, 90))
    poli(d, [(x + S(170), y - S(220)), (x + S(230), y - S(300)), (x + S(60), y - S(240))], (185, 140, 90))
    if texto: d.text((x, y - S(110)), texto, font=ImageFont.truetype(FUENTE, int(S(60))), fill=K, anchor="mm")
def poste(d, x, y, s=1.0):
    S = lambda v: v * s
    poli(d, [(x - S(22), y), (x + S(22), y), (x + S(22), y - S(900)), (x - S(22), y - S(900))], (120, 120, 130))
    elipse(d, x + S(70), y - S(900), S(80), S(30), (255, 240, 160))
def cuerda(d, x0, y0, x1, y1): linea(d, [(x0, y0), ((x0 + x1) / 2, max(y0, y1) + 40), (x1, y1)], (200, 50, 50), 10)
def carro(d, x, y, s=1.0, col=(220, 70, 70)):
    S = lambda v: v * s
    poli(d, [(x - S(300), y - S(60)), (x + S(300), y - S(60)), (x + S(300), y - S(200)), (x + S(150), y - S(200)), (x + S(90), y - S(320)), (x - S(170), y - S(320)), (x - S(230), y - S(200)), (x - S(300), y - S(200))], col)
    poli(d, [(x - S(150), y - S(210)), (x - S(110), y - S(295)), (x + S(70), y - S(295)), (x + S(115), y - S(210))], (180, 220, 250), 7)
    for dx in (-180, 180): elipse(d, x + S(dx), y - S(55), S(62), S(62), (40, 40, 45)); elipse(d, x + S(dx), y - S(55), S(26), S(26), (180, 180, 190), 6)
def globo(d, x, y, s=1.0, col=(240, 80, 110), t=0.0):
    S = lambda v: v * s; y += S(12) * math.sin(t * 3 + x)
    linea(d, [(x, y + S(90)), (x - S(10), y + S(320))], K, 5); elipse(d, x, y, S(75), S(92), col)
    d.ellipse([x - S(40), y - S(60), x - S(15), y - S(25)], fill=(255, 255, 255))
def pastel(d, x, y, s=1.0):
    S = lambda v: v * s
    poli(d, [(x - S(200), y), (x + S(200), y), (x + S(200), y - S(140)), (x - S(200), y - S(140))], (250, 200, 220))
    poli(d, [(x - S(150), y - S(140)), (x + S(150), y - S(140)), (x + S(150), y - S(250)), (x - S(150), y - S(250))], (255, 230, 240))
    for k in range(3): linea(d, [(x - S(60) + S(60) * k, y - S(250)), (x - S(60) + S(60) * k, y - S(320))], (120, 180, 240), int(S(16))); elipse(d, x - S(60) + S(60) * k, y - S(335), S(10), S(18), (255, 200, 60), 0)
def cuna(d, x, y, s=1.0):
    S = lambda v: v * s
    poli(d, [(x - S(260), y - S(60)), (x + S(260), y - S(60)), (x + S(260), y - S(330)), (x - S(260), y - S(330))], (240, 235, 250))
    for k in range(9): linea(d, [(x - S(240) + S(60) * k, y - S(330)), (x - S(240) + S(60) * k, y - S(60))], (200, 180, 220), int(S(10)))
    elipse(d, x - S(80), y - S(250), S(55), S(50), PIEL); d.arc([x - S(110), y - S(260), x - S(90), y - S(240)], 200, 340, fill=K, width=5); d.arc([x - S(70), y - S(260), x - S(50), y - S(240)], 200, 340, fill=K, width=5)
def hoja(d, x, y, s=1.0, rota=False):
    S = lambda v: v * s
    pts = [(x - S(110), y - S(140)), (x + S(110), y - S(140)), (x + S(110), y + S(140)), (x - S(110), y + S(140))]
    if rota: pts = [(x - S(110), y - S(140)), (x + S(40), y - S(150)), (x + S(10), y - S(60)), (x + S(110), y - S(40)), (x + S(90), y + S(140)), (x - S(110), y + S(120))]
    poli(d, pts, (255, 255, 250))
    for k in range(5): d.line([(x - S(80), y - S(90) + S(45) * k), (x + S(60), y - S(90) + S(45) * k)], fill=(150, 170, 220), width=5)
def letrero(d, x, y, s=1.0, texto="", col=(255, 255, 255)):
    f = ImageFont.truetype(FUENTE, max(1, int(56 * s))); w = d.textlength(texto, font=f) / 2 + 40 * s
    d.rounded_rectangle([x - w, y - 55 * s, x + w, y + 55 * s], int(20 * s), fill=col, outline=K, width=8); d.text((x, y), texto, font=f, fill=K, anchor="mm")
def hueso(d, x, y, s=1.0):
    S = lambda v: v * s
    poli(d, [(x - S(80), y - S(18)), (x + S(80), y - S(18)), (x + S(80), y + S(18)), (x - S(80), y + S(18))], (250, 245, 230))
    for dx in (-90, 90):
        for dy in (-22, 22): elipse(d, x + S(dx), y + S(dy), S(26), S(26), (250, 245, 230))
def bolsa(d, x, y, s=1.0):
    S = lambda v: v * s
    poli(d, [(x - S(130), y), (x + S(130), y), (x + S(100), y - S(230)), (x - S(100), y - S(230))], (60, 60, 70))
    poli(d, [(x - S(40), y - S(230)), (x + S(40), y - S(230)), (x + S(20), y - S(290)), (x - S(20), y - S(290))], (60, 60, 70), 7)
def jaula(d, x, y, s=1.0):
    S = lambda v: v * s
    d.rectangle([x - S(200), y - S(330), x + S(200), y], outline=K, width=10)
    for k in range(1, 8): linea(d, [(x - S(200) + S(50) * k, y - S(330)), (x - S(200) + S(50) * k, y)], (110, 110, 120), int(S(9)))
def cama(d, x, y, s=1.0, col=(120, 170, 230)):
    S = lambda v: v * s
    elipse(d, x, y - S(40), S(240), S(70), col); elipse(d, x, y - S(55), S(180), S(42), tuple(min(255, c + 40) for c in col), 0)
def arbol(d, x, y, s=1.0):
    S = lambda v: v * s
    poli(d, [(x - S(40), y), (x + S(40), y), (x + S(30), y - S(380)), (x - S(30), y - S(380))], (140, 95, 60))
    for dx, dy, r in ((0, -520, 190), (-140, -420, 140), (140, -420, 140)): elipse(d, x + S(dx), y + S(dy), S(r), S(r * 0.85), (110, 190, 100))
def mono(d, x, y, s=1.0, col=(240, 90, 140)):
    S = lambda v: v * s
    poli(d, [(x, y), (x - S(70), y - S(45)), (x - S(70), y + S(45))], col, 7); poli(d, [(x, y), (x + S(70), y - S(45)), (x + S(70), y + S(45))], col, 7); elipse(d, x, y, S(20), S(20), col, 7)
def avispa(d, x, y, s, t):
    S = lambda v: v * s; y += S(20) * math.sin(t * 9)
    for lado in (-1, 1): elipse(d, x + lado * S(60), y - S(110) + S(15) * math.sin(t * 60), S(70), S(45), (220, 240, 255), 6)
    elipse(d, x, y, S(150), S(95), (255, 210, 50))
    for dx in (-60, 0, 60): d.rectangle([x + S(dx) - S(15), y - S(88), x + S(dx) + S(15), y + S(88)], fill=K)
    elipse(d, x + S(150), y - S(10), S(55), S(55), (255, 210, 50)); elipse(d, x + S(165), y - S(25), S(12), S(12), K, 0)
    poli(d, [(x - S(150), y - S(15)), (x - S(230), y), (x - S(150), y + S(15))], K, 4)

def lagrima(d, x, y, s, t):
    q = (t * 1.6) % 1; elipse(d, x, y + 140 * s * q, 12 * s, 18 * s, (150, 210, 255), 5)

OBJ = dict(plato=lambda d, x, y, s, t, *a: plato(d, x, y, s, *(a or (True,))), caja=lambda d, x, y, s, t, *a: caja(d, x, y, s, *a),
           poste=lambda d, x, y, s, t, *a: poste(d, x, y, s), carro=lambda d, x, y, s, t, *a: carro(d, x, y, s, *a),
           globo=lambda d, x, y, s, t, *a: globo(d, x, y, s, *(a or ((240, 80, 110),)), t=t), pastel=lambda d, x, y, s, t, *a: pastel(d, x, y, s),
           cuna=lambda d, x, y, s, t, *a: cuna(d, x, y, s), hoja=lambda d, x, y, s, t, *a: hoja(d, x, y, s, *a),
           letrero=lambda d, x, y, s, t, *a: letrero(d, x, y, s, *a), hueso=lambda d, x, y, s, t, *a: hueso(d, x, y, s),
           bolsa=lambda d, x, y, s, t, *a: bolsa(d, x, y, s), jaula=lambda d, x, y, s, t, *a: jaula(d, x, y, s),
           cama=lambda d, x, y, s, t, *a: cama(d, x, y, s, *a), arbol=lambda d, x, y, s, t, *a: arbol(d, x, y, s),
           mono=lambda d, x, y, s, t, *a: mono(d, x, y, s, *a), calcetin=lambda d, x, y, s, t, *a: calcetin(d, x, y, s, *(a or (0,))),
           huella=lambda d, x, y, s, t, *a: huella(d, x, y, s), casita=lambda d, x, y, s, t, *a: casita(d, x, y, s),
           cuerda=lambda d, x, y, s, t, *a: cuerda(d, *a), avispa=lambda d, x, y, s, t, *a: avispa(d, x, y, s, t), corazon=lambda d, x, y, s, t, *a: corazon(d, x, y, 60 * s),
           lagrima=lambda d, x, y, s, t, *a: lagrima(d, x, y, s, t))

def compu(d, x, y, s=1.0):
    S = lambda v: v * s
    d.rounded_rectangle([x - S(330), y - S(430), x + S(330), y - S(20)], int(S(24)), fill=(40, 42, 50), outline=K, width=9)
    d.rectangle([x - S(295), y - S(395), x + S(295), y - S(55)], fill=(150, 200, 235))
    poli(d, [(x - S(400), y - S(20)), (x + S(400), y - S(20)), (x + S(440), y + S(30)), (x - S(440), y + S(30))], (170, 170, 180))
    elipse(d, x + S(250), y - S(360), S(14), S(14), (230, 40, 40), 0)
def calzon(d, x, y, s=1.0, col=(250, 250, 250)):
    S = lambda v: v * s
    poli(d, [(x - S(120), y - S(70)), (x + S(120), y - S(70)), (x + S(110), y + S(10)), (x + S(30), y + S(80)), (x, y + S(40)), (x - S(30), y + S(80)), (x - S(110), y + S(10))], col)
    for k in range(-2, 3): elipse(d, x + S(k * 45), y - S(15), S(13), S(13), (230, 80, 110), 0)
    linea(d, [(x - S(118), y - S(55)), (x + S(118), y - S(55))], K, 7)
def boleto(d, x, y, s=1.0):
    f = ImageFont.truetype(FUENTE, max(1, int(46 * s))); S = lambda v: v * s
    d.rounded_rectangle([x - S(230), y - S(120), x + S(230), y + S(120)], int(S(18)), fill=(255, 225, 90), outline=K, width=8)
    d.text((x, y - S(55)), "LOTERÍA", font=f, fill=(200, 30, 40), anchor="mm"); d.text((x, y + S(30)), "$10,000,000", font=f, fill=K, anchor="mm")
def faros(d, x, y, s=1.0, t=0.0):
    r = s * (90 + 25 * math.sin(t * 6))
    for dx in (-200, 200):
        for k, a in ((2.4, (90, 90, 60)), (1.6, (200, 190, 120)), (1.0, (255, 250, 210))): elipse(d, x + dx * s, y, r * k, r * k * 0.8, a, 0)
OBJ.update(faros=lambda d, x, y, s, t, *a: faros(d, x, y, s, t), compu=lambda d, x, y, s, t, *a: compu(d, x, y, s), calzon=lambda d, x, y, s, t, *a: calzon(d, x, y, s, *a),
           boleto=lambda d, x, y, s, t, *a: boleto(d, x, y, s))

# ---------- fondos ----------
def fondo(d, bg, t):
    if bg.startswith("#"): d.rectangle([0, 0, W, H], fill=bg); return
    if bg == "calle": fondo_calle(d, t, lluvia=False); return
    if bg == "lluvia": fondo_calle(d, t); return
    if bg == "carretera":
        d.rectangle([0, 0, W, H], fill=(175, 215, 245)); d.rectangle([0, 1100, W, H], fill=(150, 200, 110))
        d.polygon([(0, 1250), (W, 1250), (W, 1520), (0, 1520)], fill=(90, 90, 100))
        for k in range(6): d.rectangle([((k * 220 - t * 900) % 1300) - 110, 1375, ((k * 220 - t * 900) % 1300) - 10, 1395], fill=(255, 230, 120))
        elipse(d, 860, 330, 90, 90, (255, 230, 120), 0); return
    if bg == "noche":
        d.rectangle([0, 0, W, H], fill=(30, 35, 70)); d.rectangle([0, 1350, W, H], fill=(45, 45, 70)); elipse(d, 820, 360, 90, 90, (245, 240, 200), 0)
        for k in range(25): d.ellipse([(k * 197) % W, (k * 131) % 1000, (k * 197) % W + 6, (k * 131) % 1000 + 6], fill=(255, 255, 230)); return
    if bg == "cocina": cocina_dia(d); return
    if bg == "recamara": fondo_recamara(d, t); return
    if bg == "patio": fondo_patio(d, t); return
    if bg == "sala": fondo_cuarto(d, t); return
    if bg == "bano": fondo_bano(d, t); return
    if bg == "nocturna": vision_nocturna(d, t); return
    if bg == "parque":
        d.rectangle([0, 0, W, H], fill=(175, 225, 250)); d.rectangle([0, 1200, W, H], fill=(140, 210, 120))
        for x in (120, 950): arbol(d, x, 1250, 0.9)
        poli(d, [(380, 1300), (720, 1300), (720, 1330), (380, 1330)], (170, 110, 70)); return
    if bg == "refugio":
        d.rectangle([0, 0, W, H], fill=(225, 230, 235)); d.rectangle([0, 1400, W, H], fill=(190, 195, 205))
        for k in range(3): jaula(d, 190 + 350 * k, 1380, 0.75)
        letrero(d, 540, 520, 1.0, "REFUGIO"); return
    if bg == "escuela":
        d.rectangle([0, 0, W, H], fill=(175, 215, 245)); d.rectangle([0, 1350, W, H], fill=(160, 160, 170))
        poli(d, [(90, 1350), (90, 650), (990, 650), (990, 1350)], (240, 190, 140))
        for k in range(4): poli(d, [(150 + 210 * k, 760), (290 + 210 * k, 760), (290 + 210 * k, 900), (150 + 210 * k, 900)], (180, 220, 250), 6)
        poli(d, [(450, 1350), (630, 1350), (630, 1080), (450, 1080)], (150, 90, 60)); letrero(d, 540, 590, 0.9, "ESCUELA"); return
    if bg == "vet":
        d.rectangle([0, 0, W, H], fill=(220, 245, 240)); d.rectangle([0, 1400, W, H], fill=(190, 220, 215))
        poli(d, [(200, 1400), (880, 1400), (880, 1250), (200, 1250)], (240, 240, 245)); letrero(d, 540, 560, 0.9, "VETERINARIO", (210, 250, 230)); return
    if bg == "salon":
        d.rectangle([0, 0, W, H], fill=(250, 235, 200)); d.rectangle([0, 1400, W, H], fill=(200, 160, 110))
        poli(d, [(150, 520), (930, 520), (930, 900), (150, 900)], (60, 110, 80)); return
    d.rectangle([0, 0, W, H], fill=(230, 230, 230))

# ---------- dibujar una toma ----------
def mover(it, lt, dur):
    *base, kw = it if isinstance(it[-1], dict) else (*it, {})
    x, y = base[1], base[2]; q = ease(lt / max(0.3, kw.get("en", dur)))
    return base, x + kw.get("dx", 0) * q, y + kw.get("dy", 0) * q + kw.get("brinco", 0) * -abs(math.sin(lt * 9)), kw

def toma(d, spec, lt, dur):
    fondo(d, spec.get("bg", "#e6e6e6"), lt)
    if "rayas" in spec.get("fx", ()): rayas_velocidad(d, lt)
    capas = [("o", it) for it in spec.get("o", ())] + [("p", it) for it in spec.get("p", ())] + [("o2", it) for it in spec.get("o2", ())]
    for tipo, it in capas:
        base, x, y, kw = mover(it, lt, dur); nom = base[0]; s = base[3]
        if kw.get("pop") is not None:
            k = pop(lt, kw["pop"]); s *= k
            if k <= 0.01: continue
        if tipo in ("o", "o2"): OBJ[nom](d, x, y, s, lt, *base[4:]); continue
        cara = base[4] if len(base) > 4 else "normal"
        if nom.startswith("perro"):
            v = nom.split(".")[1] if "." in nom else "cafe"; perro(d, x, y, s, cara, lt, cola=kw.get("cola", True), mojado=kw.get("mojado", False), **VAR[v])
        elif nom == "cachorro": cachorro(d, x, y, s, lt, int(x) % 3, z=kw.get("z", False))
        elif nom == "monstruo": monstruo(d, x, y, s, lt)
        else:
            br = base[5] if len(base) > 5 else ("abajo", "abajo"); br = (br, br) if isinstance(br, str) else br
            extra = {k: v for k, v in kw.items() if k not in ("dx", "dy", "en", "pop", "brinco")}
            if nom == "senora": senora(d, x, y, s, {"grita": "grita", "malo": "malvada", "enojado": "enojada", "feliz": "feliz", "triste": "triste", "miedo": "triste", "sorpresa": "normal", "sospecha": "normal", "normal": "normal"}.get(cara, "feliz"), br, lt)
            elif nom == "nina": nina(d, x, y, s, {"malo": "enojada", "enojado": "enojada", "triste": "sorpresa"}.get(cara, cara), br, lt, **extra)
            else: hombre(d, x, y, s, cara, br, lt, **extra)
    fx = spec.get("fx", ())
    if "chispas" in fx: chispas(d, lt, 10, (255, 240, 180))
    if "corazones" in fx:
        for k in range(6): corazon(d, 150 + k * 160, 1300 - ((lt * 280 + k * 150) % 800), 34 + 8 * (k % 3))
    if "lluvia" in fx:
        for k in range(60): rx = (k * 173 + 40) % W; ry = (k * 311 + lt * 2400) % (H + 200) - 100; d.line([(rx, ry), (rx - 14, ry + 60)], fill=(225, 235, 250), width=5)
    if "linterna" in fx: oscuro_linterna(d, *spec.get("luz", (540, 1300)), 70 + 330 * ease(lt / 0.4))

AMAR = (255, 214, 40)
def _lineas(d, txt, f, ancho):
    out, cur = [], ""
    for w in txt.split():
        if cur and d.textlength(cur + " " + w, font=f) > ancho: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return out + [cur]
def _pinta(d, y, linea, f, base, clave, sw):
    ws = linea.split(); esp = d.textlength(" ", font=f); x = W / 2 - d.textlength(linea, font=f) / 2
    for w in ws:
        lim = w.strip("¡!¿?.,…").lower(); col = AMAR if (any(c.isdigit() for c in w) or lim in clave) else base
        d.text((x, y), w, font=f, fill=col, anchor="lm", stroke_width=sw, stroke_fill=(20, 20, 25)); x += d.textlength(w, font=f) + esp
def badge(d, h, cap=""):
    if not h: return
    clave = set(h.get("clave", ()))
    if h.get("gancho"):
        f = ImageFont.truetype(FUENTE, 60); ls = _lineas(d, h["gancho"], f, 960)
        d.rectangle([0, 115, W, 140 + 74 * len(ls)], fill=(20, 20, 25))
        for i, l in enumerate(ls): _pinta(d, 165 + i * 74, l, f, (255, 255, 255), clave, 0)
        y0 = 140 + 74 * len(ls)
    else: y0 = 115
    if h.get("badge"):
        f = ImageFont.truetype(FUENTE, 44); w = d.textlength(h["badge"], font=f) / 2 + 30
        d.rounded_rectangle([W / 2 - w, y0 + 20, W / 2 + w, y0 + 84], 32, fill=(215, 40, 40), outline=(255, 255, 255), width=5); d.text((W / 2, y0 + 52), h["badge"], font=f, fill=(255, 255, 255), anchor="mm")
    if cap:
        f = C.F_CAP
        for i, l in enumerate(_lineas(d, cap, f, 900)): _pinta(d, y0 + 150 + i * 80, l, f, (215, 40, 40) if False else (255, 255, 255), clave, 10)

VOCES = {"f": "ef_dora", "m": "em_alex", "n": "em_santa"}

def render(h, out, tmp="trabajo_toon"):
    os.makedirs(tmp, exist_ok=True)
    from kokoro_onnx import Kokoro
    KK = os.path.expanduser("~/kokoro"); k = Kokoro(f"{KK}/kokoro.onnx", f"{KK}/voices.bin")
    SR = 24000; pista, segs, t = [], [], 0.0
    for it in h["tomas"]:
        voz, quien, spec = it[0], it[1], it[2]; dmin = spec.get("dur", 0.0)
        if voz: a, SR = k.create(voz, voice=VOCES[quien], speed=1.25, lang="es"); a = np.asarray(a, np.float32)
        else: a = np.zeros(1, np.float32)
        dur = max(len(a) / SR + 0.05, dmin * 0.75); segs.append((t, dur)); t += dur
        pista.append(np.concatenate([a, np.zeros(int(dur * SR) - len(a), np.float32)]))
    a = np.concatenate(pista)
    for t0, _ in segs:
        n = int(0.12 * SR); x = np.arange(n) / SR; i = int(t0 * SR)
        a[i:i + n] += 0.22 * np.random.default_rng(int(t0 * 10)).normal(0, 1, n).astype(np.float32)[:len(a[i:i + n])] * np.exp(-x * 40)[:len(a[i:i + n])]
    i = int(segs[-1][0] * SR); x = np.arange(min(int(1.2 * SR), len(a) - i)) / SR; a[i:i + len(x)] += 0.15 * np.sin(2 * np.pi * 523 * x) * np.exp(-x * 2)
    sf.write(f"{tmp}/{h['slug']}.wav", a / max(1e-6, np.abs(a).max()) * 0.9, SR)
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{tmp}/{h['slug']}.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(int(t * FPS)):
        tt = f / FPS; i = max(j for j, (t0, _) in enumerate(segs) if t0 <= tt + 1e-9); lt = tt - segs[i][0]
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); it = h["tomas"][i]
        toma(d, it[2], lt, segs[i][1]); (badge(d, h, it[3] if len(it) > 3 else (it[0] or "").upper()) if h.get("gancho") else (C.caption(d, it[3] if len(it) > 3 else (it[0] or "").upper()), badge(d, h)))
        if lt < 0.06: im = Image.blend(im, Image.new("RGB", (W, H), (255, 255, 255)), 0.35)
        pr.stdin.write(im.tobytes())
    pr.stdin.close(); pr.wait(); return t

def prev(h, out):
    n = len(h["tomas"]); tiles = []
    for it in h["tomas"]:
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); toma(d, it[2], 0.9, 1.5); (badge(d, h, it[3] if len(it) > 3 else (it[0] or "").upper()) if h.get("gancho") else (C.caption(d, it[3] if len(it) > 3 else (it[0] or "").upper()), badge(d, h))); tiles.append(im.resize((180, 320)))
    c = Image.new("RGB", (180 * 6, 320 * ((n + 5) // 6)))
    for k, im in enumerate(tiles): c.paste(im, ((k % 6) * 180, (k // 6) * 320))
    c.save(out)

if __name__ == "__main__":
    import importlib; mod = importlib.import_module(sys.argv[1].replace(".py", "")); H_ = {h["slug"]: h for h in mod.HISTORIAS}
    os.makedirs("final_toon", exist_ok=True)
    for slug in sys.argv[2].split(","):
        if "--prev" in sys.argv: prev(H_[slug], f"trabajo_toon_{slug}.png")
        else: print(slug, round(render(H_[slug], f"final_toon/{slug}.mp4"), 1), flush=True)
