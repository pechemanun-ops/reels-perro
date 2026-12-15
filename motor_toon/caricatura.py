# Caricatura 2D plana (estilo "gooey"): contorno negro grueso, colores pastel, cortes rápidos.
# Historia original: la vecina "malvada" que en realidad adopta al perrito.
import math, os, subprocess, sys
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
K = (25, 20, 25)          # contorno
LW = 9                    # grosor de contorno
OUT = "final_hist/caricatura1.mp4"; TMP = "trabajo_car"; os.makedirs(TMP, exist_ok=True); os.makedirs("final_hist", exist_ok=True)
FUENTE = next((f for f in (os.path.join(os.path.dirname(os.path.abspath(__file__)), "Poppins-Bold.ttf"), "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf") if os.path.exists(f)), "DejaVuSans-Bold.ttf")
F_CAP = ImageFont.truetype(FUENTE, 66)

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def pop(t, t0=0.0, d=0.28):
    """Escala con rebote al aparecer."""
    q = (t - t0) / d
    if q <= 0: return 0.0
    if q >= 1: return 1.0
    return ease(q) * (1 + 0.35 * math.sin(q * math.pi))

# ---------- primitivas con contorno ----------
def elipse(d, cx, cy, rx, ry, col, lw=LW):
    lw = int(lw)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col, outline=K, width=lw)
def poli(d, pts, col, lw=LW):
    d.polygon(pts, fill=col); d.line(pts + [pts[0]], fill=K, width=lw, joint="curve")
    for x, y in pts: d.ellipse([x - lw / 2, y - lw / 2, x + lw / 2, y + lw / 2], fill=K)
def linea(d, pts, col=K, w=LW):
    w = max(1, int(w))
    d.line(pts, fill=col, width=w, joint="curve")
    for x, y in (pts[0], pts[-1]): d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col)
def brazo(d, x0, y0, x1, y1, col, grosor=34):
    linea(d, [(x0, y0), (x1, y1)], K, grosor + 2 * LW); linea(d, [(x0, y0), (x1, y1)], col, grosor)
    elipse(d, x1, y1, 26, 26, (250, 214, 186))

# ---------- personajes ----------
PIEL = (250, 214, 186); ABRIGO = (120, 190, 120); PELO = (205, 205, 215)
def senora(d, x, y, s=1.0, cara="enojada", brazos=("abajo", "abajo"), t=0.0, sombrilla=False):
    """Doña Chela: chongo gris, lentes, abrigo verde. (x, y) = pies."""
    S = lambda v: v * s
    # cuerpo (abrigo trapecio)
    poli(d, [(x - S(120), y - S(30)), (x + S(120), y - S(30)), (x + S(80), y - S(330)), (x - S(80), y - S(330))], ABRIGO)
    elipse(d, x - S(55), y - S(10), S(48), S(22), (90, 60, 50)); elipse(d, x + S(55), y - S(10), S(48), S(22), (90, 60, 50))
    for k in range(3): elipse(d, x, y - S(90 + 70 * k), S(9), S(9), (240, 230, 120), 5)
    # brazos
    hx, hy = x, y - S(300)
    for lado, pose in zip((-1, 1), brazos):
        sx, sy = x + lado * S(80), y - S(290)
        if pose == "abajo": ex, ey = sx + lado * S(40), sy + S(170)
        elif pose == "apunta": ex, ey = sx + lado * S(230), sy - S(40)
        elif pose == "arriba": ex, ey = sx + lado * S(90), sy - S(190) + S(12) * math.sin(t * 14)
        elif pose == "carga": ex, ey = sx + lado * S(60), sy + S(80)
        else: ex, ey = sx + lado * S(130), sy + S(40)
        brazo(d, sx, sy, ex, ey, ABRIGO, S(38))
    if sombrilla:
        sx, sy = x + S(210), y - S(420)
        linea(d, [(sx, sy), (sx, sy + S(260))], K, 10)
        poli(d, [(sx - S(190), sy + S(10)), (sx, sy - S(120)), (sx + S(190), sy + S(10))], (200, 60, 90))
    # cabeza
    cy = hy - S(120)
    elipse(d, x, cy - S(150), S(70), S(62), PELO)                      # chongo
    elipse(d, x, cy, S(120), S(125), PIEL)
    poli(d, [(x - S(125), cy - S(30)), (x - S(110), cy - S(110)), (x, cy - S(140)), (x + S(110), cy - S(110)), (x + S(125), cy - S(30)), (x, cy - S(80))], PELO)
    # lentes y ojos
    for lado in (-1, 1):
        ex = x + lado * S(48)
        elipse(d, ex, cy + S(5), S(38), S(38), (255, 255, 255), 7)
        if cara == "feliz": d.arc([ex - S(22), cy - S(10), ex + S(22), cy + S(20)], 200, 340, fill=K, width=8)
        else: elipse(d, ex + lado * -S(4), cy + S(10), S(11), S(13), K, 0)
        if cara in ("enojada", "malvada"):   # cejas en V
            linea(d, [(ex - lado * S(40), cy - S(26)), (ex + lado * S(30), cy - S(62))], K, 13)
    linea(d, [(x - S(10), cy + S(5)), (x + S(10), cy + S(5))], K, 6)
    # boca
    my = cy + S(70)
    if cara == "enojada": poli(d, [(x - S(45), my + S(10)), (x + S(45), my + S(10)), (x + S(25), my - S(18)), (x - S(25), my - S(18))], (150, 40, 50), 7)
    elif cara == "grita":
        a = S(38) + S(8) * abs(math.sin(t * 16)); elipse(d, x, my, S(46), a, (150, 40, 50), 7); elipse(d, x, my + a * 0.45, S(26), a * 0.35, (240, 110, 120), 0)
    elif cara == "malvada":
        d.chord([x - S(60), my - S(40), x + S(60), my + S(30)], 0, 180, fill=(150, 40, 50), outline=K, width=7)
        d.rectangle([x - S(48), my - S(5), x + S(48), my + S(8)], fill=(255, 255, 255))
    elif cara == "triste": d.arc([x - S(45), my - S(5), x + S(45), my + S(50)], 200, 340, fill=K, width=9)
    else: d.arc([x - S(50), my - S(40), x + S(50), my + S(20)], 20, 160, fill=K, width=9)
    d.ellipse([x - S(105), cy + S(35), x - S(65), cy + S(60)], fill=(245, 150, 150))
    d.ellipse([x + S(65), cy + S(35), x + S(105), cy + S(60)], fill=(245, 150, 150))
    return (x, cy)

CAFE = (196, 140, 90); CAFE2 = (150, 100, 60)
def perro(d, x, y, s=1.0, cara="miedo", t=0.0, mojado=False, cola=True, c1=None, c2=None, panza=(240, 220, 190), iris=None, orejas="caidas"):
    """Perrito. (x, y) = pies. c1 cuerpo, c2 orejas."""
    S = lambda v: v * s; CAFE = c1 or (196, 140, 90); CAFE2 = c2 or (150, 100, 60)
    tiembla = S(5) * math.sin(t * 60) if cara == "miedo" else 0; x += tiembla
    if cola:
        w = math.sin(t * (20 if cara == "feliz" else 3)) * (S(35) if cara == "feliz" else S(6))
        linea(d, [(x - S(120), y - S(130)), (x - S(170), y - S(190 if cara == "feliz" else 120) + w)], K, S(36)); linea(d, [(x - S(120), y - S(130)), (x - S(170), y - S(190 if cara == "feliz" else 120) + w)], CAFE, S(20))
    for dx in (-80, -40, 40, 80): elipse(d, x + S(dx), y - S(30), S(22), S(40), CAFE)
    elipse(d, x, y - S(110), S(135), S(85), CAFE)
    elipse(d, x + S(20), y - S(95), S(60), S(40), panza, 0)
    # cabeza
    hx, hy = x + S(90), y - S(230)
    if orejas == "paradas":
        for lado in (-1, 1): poli(d, [(hx + lado * S(30), hy - S(70)), (hx + lado * S(95), hy - S(60)), (hx + lado * S(80), hy - S(170))], CAFE2)
    elif orejas == "grandes":
        for lado in (-1, 1): poli(d, [(hx + lado * S(40), hy - S(50)), (hx + lado * S(140), hy - S(10)), (hx + lado * S(150), hy - S(160))], CAFE2)
    else: elipse(d, hx - S(85), hy + S(20), S(40), S(80), CAFE2); elipse(d, hx + S(85), hy + S(20), S(40), S(80), CAFE2)  # orejas
    elipse(d, hx, hy, S(105), S(95), CAFE)
    elipse(d, hx, hy + S(45), S(60), S(42), panza)
    elipse(d, hx, hy + S(25), S(22), S(15), K, 0)
    for lado in (-1, 1):
        ex = hx + lado * S(42)
        if cara == "feliz": d.arc([ex - S(24), hy - S(35), ex + S(24), hy + S(5)], 200, 340, fill=K, width=9)
        else:
            elipse(d, ex, hy - S(20), S(26), S(30), (255, 255, 255), 7)
            r = S(7) if cara == "miedo" else S(12)
            if iris: elipse(d, ex, hy - S(14), r + S(7), r + S(7), iris, 0)
            elipse(d, ex, hy - S(14), r, r, K, 0)
    if cara == "miedo":
        d.arc([hx - S(30), hy + S(55), hx + S(30), hy + S(80)], 200, 340, fill=K, width=7)
        elipse(d, hx + S(95), hy - S(70), S(12), S(18), (150, 210, 255), 4)   # gota de sudor
    else:
        d.chord([hx - S(35), hy + S(45), hx + S(35), hy + S(95)], 0, 180, fill=(150, 40, 50), outline=K, width=6)
        elipse(d, hx + S(8), hy + S(88), S(16), S(18), (240, 110, 120), 5)
    if mojado:
        for k in range(4): linea(d, [(x - S(100) + S(60) * k, y - S(180)), (x - S(100) + S(60) * k, y - S(150))], (150, 210, 255), 7)
    return (hx, hy)

# ---------- fondos ----------
def fondo_calle(d, t, lluvia=True):
    d.rectangle([0, 0, W, H], fill=(150, 165, 185) if lluvia else (175, 215, 245)); d.rectangle([0, 1320, W, H], fill=(110, 115, 130))
    for i, x in enumerate((60, 420, 780)):
        poli(d, [(x, 1320), (x, 520 + 60 * (i % 2)), (x + 300, 520 + 60 * (i % 2)), (x + 300, 1320)], (180, 175, 195))
        for r in range(3): poli(d, [(x + 60, 640 + r * 200), (x + 140, 640 + r * 200), (x + 140, 740 + r * 200), (x + 60, 740 + r * 200)], (110, 130, 170), 6)
    elipse(d, 300, 1560, 240, 40, (130, 150, 180), 5)                                   # charco
    for k in range(60 if lluvia else 0):                                                # lluvia
        rx = (k * 173 + 40) % W; ry = (k * 311 + t * 2400) % (H + 200) - 100
        d.line([(rx, ry), (rx - 14, ry + 60)], fill=(225, 235, 250), width=5)

def fondo_plano(d, col):
    d.rectangle([0, 0, W, H], fill=col)

def fondo_cuarto(d, t):
    d.rectangle([0, 0, W, H], fill=(245, 200, 215)); d.rectangle([0, 1380, W, H], fill=(225, 165, 185))
    poli(d, [(640, 1380), (640, 700), (1000, 700), (1000, 1380)], (200, 120, 120))       # chimenea
    poli(d, [(700, 1380), (700, 980), (940, 980), (940, 1380)], (90, 50, 60))
    for k in range(3):
        h = 120 + 30 * math.sin(t * 12 + k * 2)
        poli(d, [(730 + 60 * k, 1370), (790 + 60 * k, 1370), (760 + 60 * k, 1370 - h)], (255, 170, 60), 5)
    poli(d, [(90, 560), (430, 560), (430, 900), (90, 900)], (180, 220, 255))                # ventana
    linea(d, [(260, 560), (260, 900)]); linea(d, [(90, 730), (430, 730)])

def fondo_bano(d, t):
    d.rectangle([0, 0, W, H], fill=(190, 230, 240))
    for y in range(0, 1400, 120):
        for x in range(0, W, 120): d.rectangle([x, y, x + 118, y + 118], outline=(165, 210, 225), width=4)
    d.rectangle([0, 1400, W, H], fill=(150, 200, 215))

def chispas(d, t, n=10, col=(255, 255, 255)):
    for k in range(n):
        x = (k * 397 + 80) % W; y = 300 + (k * 211) % 1100; r = 18 + 12 * math.sin(t * 8 + k)
        if r > 10: d.polygon([(x, y - r), (x + r * 0.3, y - r * 0.3), (x + r, y), (x + r * 0.3, y + r * 0.3), (x, y + r), (x - r * 0.3, y + r * 0.3), (x - r, y), (x - r * 0.3, y - r * 0.3)], fill=col)

def corazon(d, x, y, r, col=(240, 80, 110)):
    poli(d, [(x, y + r), (x - r, y), (x - r * 0.95, y - r * 0.55), (x - r * 0.5, y - r * 0.85), (x, y - r * 0.4), (x + r * 0.5, y - r * 0.85), (x + r * 0.95, y - r * 0.55), (x + r, y)], col, 7)

def rayas_velocidad(d, t, cx=W / 2, cy=H / 2):
    for k in range(18):
        a = k * 2 * math.pi / 18 + t * 0.3; r0 = 620 + 60 * math.sin(t * 30 + k)
        d.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + 1400 * math.cos(a), cy + 1400 * math.sin(a))], fill=(255, 255, 255), width=10)

# ---------- tomas ----------
# (voz, texto en pantalla, función de dibujo, duración mínima). voz=None -> toma muda.
def t_calle(d, t):
    fondo_calle(d, t); senora(d, 300, 1500, 0.95, "enojada", ("apunta", "abajo"), t, sombrilla=False); perro(d, 800, 1520, 0.8, "miedo", t, mojado=True)
    elipse(d, 960, 1380, 70, 120, (110, 120, 120))                                       # bote de basura
def t_cara_senora(d, t):
    fondo_plano(d, (210, 90, 90)); rayas_velocidad(d, t); senora(d, 540, 2300, 2.3, "grita", ("abajo", "abajo"), t)
def t_cara_perro(d, t):
    fondo_plano(d, (150, 165, 185)); perro(d, 420, 2050, 2.6, "miedo", t, mojado=True)
def t_lo_carga(d, t):
    fondo_calle(d, t); q = ease(t / 0.4)
    senora(d, 470, 1500, 1.0, "malvada", ("carga", "carga"), t); perro(d, 500, 1500 - 220 * q, 0.7, "miedo", t, cola=False)
def t_malvada(d, t):
    fondo_plano(d, (70, 40, 80)); senora(d, 540, 2350, 2.4, "malvada", ("abajo", "abajo"), t)
def t_casa(d, t):
    fondo_cuarto(d, t); s = pop(t, 0.0); elipse(d, 380, 1450, 260 * s, 70 * s, (130, 200, 230)); perro(d, 380, 1430, 0.85 * max(s, 0.01), "feliz", t); chispas(d, t)
def t_esponja(d, t):
    fondo_plano(d, (90, 60, 120)); senora(d, 540, 2350, 2.2, "malvada", ("abajo", "arriba"), t)
    s = pop(t, 0.1); poli(d, [(800, 700), (1000, 650 - 20 * s), (1020, 820), (820, 870)], (255, 220, 80)) if s > 0 else None
def t_bano(d, t):
    fondo_bano(d, t); poli(d, [(140, 1100), (940, 1100), (880, 1500), (200, 1500)], (255, 255, 255))
    perro(d, 560, 1330, 1.1, "feliz", t, cola=False)
    for k in range(16):                                                                   # burbujas
        x = 170 + (k * 53) % 760; y = 1110 - ((t * 260 + k * 90) % 700); r = 26 + (k % 4) * 10
        elipse(d, x, y, r, r, (235, 250, 255), 6)
    poli(d, [(140, 1100), (940, 1100), (900, 1160), (180, 1160)], (255, 255, 255))
def t_comida(d, t):
    fondo_plano(d, (255, 230, 150)); s = pop(t, 0.0)
    elipse(d, 540, 1150, 300 * s, 90 * s, (230, 90, 90)); elipse(d, 540, 1110, 250 * s, 60 * s, (200, 60, 60))
    for k in range(4): elipse(d, 420 + 80 * k, 1070 - 30 * (k % 2), 70 * s, 45 * s, (240, 180, 110))   # pollo
    chispas(d, t, 8)
def t_nunca(d, t):
    fondo_plano(d, (200, 60, 60)); rayas_velocidad(d, t); senora(d, 540, 2300, 2.3, "grita", ("abajo", "abajo"), t)
def t_abrazo(d, t):
    fondo_plano(d, (250, 190, 210)); senora(d, 520, 1750, 1.4, "feliz", ("carga", "carga"), t); perro(d, 560, 1400, 0.85, "feliz", t)
    for k in range(6):
        y = 1300 - ((t * 300 + k * 160) % 900); corazon(d, 150 + k * 160, y, 40 + 8 * (k % 3))
    s = pop(t, 0.5); d.rounded_rectangle([540 - 330 * s, 230, 540 + 330 * s, 230 + 130 * s], 30, fill=(255, 255, 255), outline=K, width=8) if s > 0.05 else None
    if s > 0.6: tx = "ADOPTADO"; d.text((540, 230 + 65 * s), tx, font=ImageFont.truetype(FUENTE, int(90 * s)), fill=(220, 60, 80), anchor="mm")

TOMAS = [
    ("¡Tú! ¡Ven acá!", "¡TÚ! ¡VEN ACÁ!", t_calle, 0.0),
    (None, "", t_cara_perro, 0.6),
    ("¡Te vienes conmigo!", "¡TE VIENES CONMIGO!", t_lo_carga, 0.0),
    ("¡Y te voy a encerrar!", "¡Y TE VOY A ENCERRAR!", t_malvada, 0.0),
    ("En una casa calientita.", "...EN UNA CASA CALIENTITA", t_casa, 0.9),
    ("¡Y te voy a castigar!", "¡Y TE VOY A CASTIGAR!", t_esponja, 0.0),
    ("Con baños de burbujas.", "...CON BAÑOS DE BURBUJAS", t_bano, 0.9),
    ("¡Y comerás pollo todos los días!", "¡Y COMERÁS POLLO TODOS LOS DÍAS!", t_comida, 0.0),
    ("¡Y nunca, nunca te dejaré ir!", "¡Y NUNCA, NUNCA TE DEJARÉ IR!", t_nunca, 0.0),
    ("Porque ahora eres mi familia.", "PORQUE AHORA ERES MI FAMILIA", t_abrazo, 1.6),
]

def caption(d, txt):
    if not txt: return
    words = txt.split(); lines = []; cur = ""
    for w in words:
        if d.textlength((cur + " " + w).strip(), font=F_CAP) > 900: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur)
    for i, l in enumerate(lines):
        d.text((W / 2, 300 + i * 80), l, font=F_CAP, fill=(215, 40, 40), anchor="mm", stroke_width=10, stroke_fill=(255, 255, 255))

def voz():
    from kokoro_onnx import Kokoro
    KK = os.path.expanduser("~/kokoro"); k = Kokoro(f"{KK}/kokoro.onnx", f"{KK}/voices.bin")
    pista, segs, t = [], [], 0.0; SR = 24000
    for v, cap, fn, dmin in TOMAS:
        if v: a, SR = k.create(v, voice="ef_dora", speed=1.12, lang="es"); a = np.asarray(a, np.float32)
        else: a = np.zeros(1, np.float32)
        dur = max(len(a) / SR + 0.12, dmin); segs.append((t, dur)); t += dur
        pad = np.zeros(int(dur * SR) - len(a), np.float32); pista.append(np.concatenate([a, pad]))
    a = np.concatenate(pista)
    for t0, _ in segs:  # golpe de corte
        n = int(0.12 * SR); x = np.arange(n) / SR; i = int(t0 * SR)
        a[i:i + n] += 0.25 * np.random.default_rng(int(t0 * 10)).normal(0, 1, n).astype(np.float32) * np.exp(-x * 40)
    i = int(segs[-1][0] * SR); x = np.arange(int(1.2 * SR)) / SR                         # "aww" musical
    a[i:i + len(x)] += 0.15 * np.sin(2 * np.pi * 523 * x) * np.exp(-x * 2)
    sf.write(f"{TMP}/voz.wav", a / max(1e-6, np.abs(a).max()) * 0.9, SR)
    return segs, t

def main():
    segs, total = voz()
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{TMP}/voz.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-shortest", OUT], stdin=subprocess.PIPE)
    for f in range(int(total * FPS)):
        t = f / FPS; i = max(j for j, (t0, _) in enumerate(segs) if t0 <= t + 1e-9); lt = t - segs[i][0]
        im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
        TOMAS[i][2](d, lt); caption(d, TOMAS[i][1])
        if lt < 0.06: im = Image.blend(im, Image.new("RGB", (W, H), (255, 255, 255)), 0.35)  # destello de corte
        pr.stdin.write(im.tobytes())
    pr.stdin.close(); pr.wait(); print("LISTO", round(total, 1))

if __name__ == "__main__":
    if "--prev" in sys.argv:
        tiles = []
        for v, cap, fn, dmin in TOMAS:
            im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); fn(d, 0.5); caption(d, cap); tiles.append(im.resize((216, 384)))
        c = Image.new("RGB", (216 * 5, 384 * 2))
        for k, im in enumerate(tiles): c.paste(im, ((k % 5) * 216, (k // 5) * 384))
        c.save(f"{TMP}/prev.png")
    else: main()
