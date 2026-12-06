"""Video vertical 'La primera estrella verde' hecho 100% por código (sin fotos ni clips).
Uso:  python estrella_verde.py            -> salida/estrella_verde.mp4  (con voz si hay internet para edge-tts)
      python estrella_verde.py --prev     -> guarda cuadros de revisión en prev/ (no renderiza el video)
Requiere: numpy, pillow, scipy, ffmpeg  (y edge-tts para la voz)."""
import sys, os, math, subprocess, asyncio, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

W, H, FPS = 1080, 1920, 30
VOZ = "es-MX-JorgeNeural"
SEGS = [
    ("v1", "Hay un color que ninguna estrella tiene: el verde."),
    ("v2", "Las estrellas son rojas, naranjas, amarillas, blancas o azules. Nunca verdes."),
    ("v3a", "Y es raro, porque el Sol emite su máximo de luz justo en el verde azulado."),
    ("v3b", "Pero también emite rojo y azul. Tu ojo lo mezcla todo y lo ve blanco."),
    ("v4", "El verde sí existe en el cielo: nebulosas con oxígeno ionizado brillan a 500,7 nanómetros."),
    ("v5", "Pero una estrella verde no existe. ¿Qué misterio del cielo quieres ver ahora?"),
]
FUENTES = ["DejaVuSans-Bold.ttf", "/system/fonts/Roboto-Bold.ttf", "/system/fonts/DroidSans.ttf"]
def fuente(t):
    for f in FUENTES:
        try: return ImageFont.truetype(f, int(t))
        except Exception: pass
    return ImageFont.load_default(int(t))

# ------------------------------------------------------------ color real de la luz (física)
def _g(x, mu, s1, s2): return np.exp(-0.5 * ((x - mu) / np.where(x < mu, s1, s2)) ** 2)
def cmf(l):   # funciones de color CIE (aproximación multi-gaussiana de Wyman et al. 2013)
    x = 1.056*_g(l, 599.8, 37.9, 31.0) + 0.362*_g(l, 442.0, 16.0, 26.7) - 0.065*_g(l, 501.1, 20.4, 26.2)
    y = 0.821*_g(l, 568.8, 46.9, 40.5) + 0.286*_g(l, 530.9, 16.3, 31.1)
    z = 1.217*_g(l, 437.0, 11.8, 36.0) + 0.681*_g(l, 459.0, 26.0, 13.8)
    return x, y, z
M_RGB = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
def xyz_a_rgb(xyz):
    xyz = np.asarray(xyz, float); xyz = xyz / max(xyz.sum(), 1e-300)
    lin = np.clip(M_RGB @ xyz, 0, None); lin = lin / max(lin.max(), 1e-12)
    return tuple(int(255 * (12.92*c if c <= 0.0031308 else 1.055*c ** (1/2.4) - 0.055)) for c in lin)
def planck(l, T): return 1.0 / (l ** 5 * (np.exp(1.4388e7 / (l * T)) - 1.0))
def color_cuerpo_negro(T):
    l = np.arange(360.0, 831.0); x, y, z = cmf(l); p = planck(l, T)
    return xyz_a_rgb(np.array([(p*x).sum(), (p*y).sum(), (p*z).sum()]))
def color_espectral(lam):
    x, y, z = cmf(np.array([float(lam)])); return xyz_a_rgb(np.array([x[0], y[0], z[0]]))

# ------------------------------------------------------------ fondo y estrellas
rng = np.random.default_rng(7)
def _fondo():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W/2) / W) ** 2 + ((yy - H*0.42) / H) ** 2)
    base = np.stack([6 + 10*np.exp(-d*4), 8 + 12*np.exp(-d*4), 20 + 30*np.exp(-d*3.5)], -1)
    n = ndi.gaussian_filter(rng.random((H // 8, W // 8)), 9); n = (n - n.min()) / (n.max() - n.min())
    n = np.array(Image.fromarray((n * 255).astype("uint8")).resize((W, H), Image.BICUBIC), dtype=np.float32) / 255
    base += (n[..., None] ** 2.2) * np.array([26, 10, 40], np.float32)
    return base.astype(np.float32)
BG = _fondo()
NS = 650
SX, SY = rng.random(NS) * W, rng.random(NS) * H
SZ = 0.25 + 0.75 * rng.random(NS); SB = 0.25 + 0.75 * rng.random(NS) ** 2
SP, SF = rng.random(NS) * 6.28, 1 + 3 * rng.random(NS)
STINT = np.array([color_cuerpo_negro(T) for T in (3500, 5000, 7000, 12000, 20000)], np.float32)[rng.integers(0, 5, NS)] / 255

def estrellas(fr, t, a):
    x = ((SX - 7 * SZ * t) % W).astype(int); y = ((SY + 16 * SZ * t) % H).astype(int)
    b = (SB * (0.65 + 0.35 * np.sin(SP + SF * t)) * a * 330)[:, None] * STINT
    np.add.at(fr, (y, x), b)
    g = SZ > 0.45
    for dx, dy in ((1, 0), (0, 1), (1, 1), (-1, 0), (0, -1)):
        np.add.at(fr, ((y[g] + dy) % H, (x[g] + dx) % W), b[g] * (0.9 if dx >= 0 and dy >= 0 else 0.35))

def glow(fr, cx, cy, r, col, k, f=5.0):
    x0, x1, y0, y1 = max(0, int(cx - r)), min(W, int(cx + r)), max(0, int(cy - r)), min(H, int(cy + r))
    if x1 <= x0 or y1 <= y0 or k <= 0: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    v = np.exp(-f * d * d) * (d < 1) * k
    fr[y0:y1, x0:x1] += v[..., None] * np.array(col, np.float32)

# ------------------------------------------------------------ nebulosa planetaria (procedural)
def _nebulosa(S=720):
    u, v = np.meshgrid(np.linspace(-1, 1, S), np.linspace(-1, 1, S)); v = v * 1.08
    r = np.sqrt(u ** 2 + v ** 2)
    def ruido(s):
        n = ndi.gaussian_filter(rng.random((S, S)), s); return (n - n.min()) / (n.max() - n.min())
    n1, n2 = ruido(16), ruido(6)
    anillo = np.exp(-((r - 0.50) / 0.13) ** 2) * (0.35 + 1.1 * n1) * (0.8 + 0.4 * n2)
    interior = np.exp(-(r / 0.38) ** 2) * 0.28
    halo = np.exp(-((r - 0.80) / 0.16) ** 2) * (0.15 + 0.7 * n2) * 0.5
    verde = np.array([40, 255, 190], np.float32); rojo = np.array([255, 70, 60], np.float32)
    im = anillo[..., None] * verde + interior[..., None] * np.array([150, 255, 230], np.float32) + halo[..., None] * rojo
    return np.clip(im, 0, 255).astype(np.uint8)
NEB = Image.fromarray(_nebulosa())

# ------------------------------------------------------------ gráfica de luz del Sol (se dibuja una vez)
T_SOL = 5772
CX0, CX1, CY0, CY1 = 90, 990, 440, 960
L0, L1 = 350.0, 850.0
def _grafica():
    im = Image.new("RGBA", (CX1 - CX0, CY1 - CY0), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lam = np.linspace(L0, L1, CX1 - CX0); p = planck(lam, T_SOL); p = p / p.max()
    ww, hh = im.size
    for i, (l, h) in enumerate(zip(lam, p)):
        col = color_espectral(l) if 390 <= l <= 740 else (95, 100, 120)
        d.line([(i, hh), (i, hh - h * (hh - 40))], fill=col + (255,))
    return im
GRAF = _grafica()
LAM_PICO = 2.898e6 / T_SOL      # ley de Wien, en nm

# ------------------------------------------------------------ tiempos
def calcular_tiempos(durs_voz=None):
    seg = []; t = 0.0
    for i, (vid, txt) in enumerate(SEGS):
        n = len(txt.split())
        hab = durs_voz[i] if durs_voz else n / 2.7
        dur = max(2.4, hab + 0.5)
        seg.append(dict(id=vid, texto=txt, ini=t, fin=t + dur, hab=hab)); t += dur
    vis = {}
    for s in seg:
        v = s["id"][:2]; a = vis.setdefault(v, [s["ini"], s["fin"]]); a[0] = min(a[0], s["ini"]); a[1] = max(a[1], s["fin"])
    return seg, vis, t

def suav(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

# ------------------------------------------------------------ subtítulos palabra por palabra
FS = 70
def subtitulo(draw, s, t):
    pal = s["texto"].split(); n = len(pal)
    w = np.array([len(p) + 2.0 for p in pal]); w = w / w.sum()
    ini = s["ini"] + 0.1; fin = ini + s["hab"]; p = min(max((t - ini) / max(fin - ini, 0.1), 0), 0.9999)
    k = int(np.searchsorted(np.cumsum(w), p, side="right")); k = min(k, n - 1)
    # trozos de máx. 5 palabras
    ini_c = (k // 5) * 5; trozo = pal[ini_c:ini_c + 5]; f = fuente(FS)
    lineas, act = [], []
    for j, pw in enumerate(trozo):
        prueba = " ".join([q for q, _ in act] + [pw])
        if f.getlength(prueba) <= W - 160 or not act: act.append((pw, ini_c + j))
        else: lineas.append(act); act = [(pw, ini_c + j)]
    if act: lineas.append(act)
    y = 1440 - len(lineas) * 50; sp = f.getlength(" ")
    for lin in lineas:
        tot = sum(f.getlength(q) for q, _ in lin) + sp * (len(lin) - 1); x = (W - tot) / 2
        for q, idx in lin:
            wq = f.getlength(q)
            if idx == k: draw.rounded_rectangle([x - 14, y - 6, x + wq + 14, y + FS + 22], radius=22, fill=(45, 110, 245, 255))
            draw.text((x, y), q, font=f, fill=(255, 255, 255, 255), stroke_width=5 if idx != k else 0, stroke_fill=(0, 0, 10, 255))
            x += wq + sp
        y += int(FS * 1.35)

def centrado(draw, txt, y, tam, col, ancho=W - 100, a=255):
    f = fuente(tam); lin = []; act = ""
    for p in txt.replace("\n", " \n ").split(" "):
        if p == "\n": lin.append(act); act = ""; continue
        pr = (act + " " + p).strip()
        if f.getlength(pr) <= ancho: act = pr
        else: lin.append(act); act = p
    lin.append(act)
    for l in lin:
        draw.text(((W - f.getlength(l)) / 2, y), l, font=f, fill=col + (a,), stroke_width=4, stroke_fill=(0, 0, 10, a)); y += int(tam * 1.2)
    return y

# ------------------------------------------------------------ escenas visuales
FILAS = [("Roja", 3000), ("Naranja", 4200), ("Amarilla", 5200), ("Blanca", 7500), ("Azul", 20000)]
COLF = [color_cuerpo_negro(T) for _, T in FILAS]
C_SOL = color_cuerpo_negro(T_SOL)

def v1(fr, d, t, dur, a, ex):
    p = t / dur
    centrado(d, "¿Existe la primera\nestrella verde?", 330, 88, (255, 255, 255), a=int(255 * a))
    parp = 0.55 + 0.25 * math.sin(t * 9) + 0.15 * math.sin(t * 23)
    k = parp * (1 - suav((p - 0.55) / 0.35))
    glow(fr, 540, 960, 340, (60, 255, 120), a * k * 0.9); glow(fr, 540, 960, 120, (200, 255, 215), a * k)
    if p > 0.6: centrado(d, "no existe", 1180, 70, (255, 120, 110), a=int(255 * a * suav((p - 0.6) / 0.15)))

def v2(fr, d, t, dur, a, ex):
    centrado(d, "Colores de las estrellas", 270, 70, (255, 255, 255), a=int(255 * a))
    for i, ((nom, T), col) in enumerate(zip(FILAS, COLF)):
        y = 440 + i * 150; q = a * suav((t - 0.25 - i * 0.55) / 0.5)
        if q <= 0: continue
        glow(fr, 230, y, 130, col, q * 0.95); glow(fr, 230, y, 46, (255, 255, 255), q)
        d.text((380, y - 48), nom, font=fuente(62), fill=(255, 255, 255, int(255 * q)), stroke_width=3, stroke_fill=(0, 0, 10, int(255 * q)))
        d.text((380, y + 18), f"{T:,} K".replace(",", "."), font=fuente(38), fill=(190, 200, 225, int(255 * q)))
    q = a * suav((t - 0.25 - 5 * 0.55 - 0.3) / 0.5)
    if q > 0:
        y = 440 + 5 * 150; c = (70, 255, 130, int(255 * q))
        for k in range(14): d.arc([230 - 52, y - 52, 230 + 52, y + 52], k * 25.7, k * 25.7 + 14, fill=c, width=6)
        d.line([(205, y - 25), (255, y + 25)], fill=(255, 90, 80, int(255 * q)), width=9); d.line([(255, y - 25), (205, y + 25)], fill=(255, 90, 80, int(255 * q)), width=9)
        d.text((380, y - 30), "Verde: ninguna", font=fuente(56), fill=(120, 255, 160, int(255 * q)), stroke_width=3, stroke_fill=(0, 0, 10, int(255 * q)))

def v3(fr, d, t, dur, a, ex):
    t_b = ex["ini_v3b"]
    centrado(d, "Luz del Sol (5.772 K)", 270, 68, (255, 255, 255), a=int(255 * a))
    prog = suav(t / max(t_b * 0.9, 1)); ancho = int(GRAF.width * prog)
    if ancho > 0:
        g = GRAF.crop((0, 0, ancho, GRAF.height)).copy()
        if a < 1: g.putalpha(g.getchannel("A").point(lambda v: int(v * a)))
        d._image.alpha_composite(g, (CX0, CY0))
    d.line([(CX0, CY1), (CX1, CY1)], fill=(235, 240, 255, int(255 * a)), width=4)
    for lam in (400, 500, 600, 700, 800):
        x = CX0 + (lam - L0) / (L1 - L0) * (CX1 - CX0)
        d.line([(x, CY1), (x, CY1 + 14)], fill=(235, 240, 255, int(255 * a)), width=4)
        f = fuente(34); s = f"{lam}"; d.text((x - f.getlength(s) / 2, CY1 + 20), s, font=f, fill=(200, 210, 235, int(255 * a)))
    d.text((CX1 - 70, CY1 + 62), "nm", font=fuente(34), fill=(200, 210, 235, int(255 * a)))
    xp = CX0 + (LAM_PICO - L0) / (L1 - L0) * (CX1 - CX0)
    if prog >= (LAM_PICO - L0) / (L1 - L0):
        q = int(255 * a * suav((prog - (LAM_PICO - L0) / (L1 - L0)) / 0.1))
        for yy in range(CY0 + 10, CY1, 22): d.line([(xp, yy), (xp, yy + 11)], fill=(255, 255, 255, q), width=4)
        centrado(d, "pico ≈ 500 nm (verde azulado)", CY0 - 80, 44, (255, 255, 255), a=q)
    if t >= t_b:
        q = a * suav((t - t_b - 0.3) / 0.6)
        d.text((110, 1105), "Tu ojo ve:", font=fuente(60), fill=(255, 255, 255, int(255 * q)), stroke_width=3, stroke_fill=(0, 0, 10, int(255 * q)))
        glow(fr, 640, 1135, 150, C_SOL, q * 0.8); glow(fr, 640, 1135, 78, tuple(min(255, c + 30) for c in C_SOL), q * 1.2, f=2.2)
        d.text((770, 1105), "blanco", font=fuente(60), fill=(255, 255, 255, int(255 * q)), stroke_width=3, stroke_fill=(0, 0, 10, int(255 * q)))

def v4(fr, d, t, dur, a, ex):
    centrado(d, "Nebulosa planetaria", 270, 78, (255, 255, 255), a=int(255 * a))
    s = int(760 * (1 + 0.025 * math.sin(t * 0.9)) * (0.92 + 0.08 * suav(t / 1.2)))
    im = NEB.resize((s, s), Image.BICUBIC).rotate(t * 2.2, resample=Image.BICUBIC)
    arr = np.asarray(im, np.float32) * a * suav(t / 0.8)
    cx, cy = 540, 790; x0, y0 = cx - s // 2, cy - s // 2
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + s), min(H, y0 + s)
    fr[ya:yb, xa:xb] += arr[ya - y0:yb - y0, xa - x0:xb - x0]
    glow(fr, cx, cy, 160, (190, 215, 255), a * 0.9); glow(fr, cx, cy, 36, (255, 255, 255), a * 1.4)
    q = a * suav((t - 1.2) / 0.8)
    if q > 0:
        centrado(d, "[O III] · 500,7 nm", 1190, 60, (90, 255, 200), a=int(255 * q))

def v5(fr, d, t, dur, a, ex):
    p = t / dur
    centrado(d, "Ninguna estrella conocida\nse ve verde", 330, 70, (255, 255, 255), a=int(255 * a))
    cols = COLF + [None]
    for i, col in enumerate(cols):
        x = 160 + i * 152; y = 760; q = a * suav((t - 0.3 - i * 0.25) / 0.4)
        if q <= 0: continue
        if col: glow(fr, x, y, 80, col, q * 0.95); glow(fr, x, y, 26, (255, 255, 255), q)
        else:
            c = (70, 255, 130, int(255 * q))
            for k in range(12): d.arc([x - 34, y - 34, x + 34, y + 34], k * 30, k * 30 + 17, fill=c, width=5)
            d.line([(x - 16, y - 16), (x + 16, y + 16)], fill=(255, 90, 80, int(255 * q)), width=7); d.line([(x + 16, y - 16), (x - 16, y + 16)], fill=(255, 90, 80, int(255 * q)), width=7)
    if p > 0.45: centrado(d, "¿Qué misterio del cielo\nquieres ver ahora?", 1010, 74, (255, 214, 10), a=int(255 * a * suav((p - 0.45) / 0.2)))

ESCENAS = {"v1": v1, "v2": v2, "v3": v3, "v4": v4, "v5": v5}

def hacer_frame(t, seg, vis, total):
    fr = BG.copy(); estrellas(fr, t, 1.0)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    for vid, (ini, fin) in vis.items():
        if ini - 0.01 <= t <= fin + 0.01:
            lt = t - ini; dur = fin - ini
            a = min(1.0, lt / 0.45) * min(1.0, (dur - lt) / 0.45) if vid != "v1" else min(1.0, (dur - lt) / 0.45)
            a = max(a, 0.0)
            ex = {"ini_v3b": next((s["ini"] for s in seg if s["id"] == "v3b"), 0) - ini}
            ESCENAS[vid](fr, d, lt, dur, a, ex)
    for s in seg:
        if s["ini"] <= t < s["fin"]: subtitulo(d, s, t)
    base = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert("RGBA")
    return np.asarray(Image.alpha_composite(base, capa).convert("RGB"))

# ------------------------------------------------------------ voz (opcional) y render
def generar_voz():
    try:
        import edge_tts
    except ImportError:
        print("edge-tts no está instalado: video sin voz."); return None
    os.makedirs("audio", exist_ok=True); durs = []
    try:
        for i, (_, txt) in enumerate(SEGS):
            ruta = f"audio/seg{i}.mp3"
            asyncio.run(edge_tts.Communicate(txt, VOZ).save(ruta))
            r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ruta], capture_output=True, text=True)
            durs.append(float(r.stdout.strip()))
        return durs
    except Exception as e:
        print(f"NO SE PUDO GENERAR LA VOZ ({type(e).__name__}): se hace el video sin voz."); return None

def main():
    prev = "--prev" in sys.argv
    durs = None if prev else generar_voz()
    seg, vis, total = calcular_tiempos(durs)
    print(f"Duración: {total:.1f} s", "(con voz)" if durs else "(sin voz)")
    if prev:
        os.makedirs("prev", exist_ok=True)
        pts = {"v1_ini": seg[0]["ini"] + 1.2, "v2_lleno": seg[1]["fin"] - 0.4, "v3_pico": seg[2]["fin"] - 0.3, "v3_fin": seg[3]["fin"] - 0.4,
               "v4_medio": seg[4]["ini"] + 3.0, "v5_fin": seg[5]["fin"] - 0.4}
        for n, t in pts.items(): Image.fromarray(hacer_frame(t, seg, vis, total)).save(f"prev/{n}.png")
        print("Cuadros en prev/"); return
    os.makedirs("salida", exist_ok=True)
    tmp = "salida/_parcial.mp4"; n = int(total * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(hacer_frame(i / FPS, seg, vis, total).tobytes())
        if i % 150 == 0: print(f"cuadro {i}/{n}", flush=True)
    ff.stdin.close(); ff.wait()
    if ff.returncode != 0: sys.exit("Falló ffmpeg al renderizar.")
    final = "salida/estrella_verde.mp4"
    if durs:
        lista = []
        for i, s in enumerate(seg):
            wav = f"audio/seg{i}.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"audio/seg{i}.mp3", "-ar", "44100", "-ac", "1", "-af", f"adelay=100,apad=whole_dur={s['fin'] - s['ini']:.3f}", "-t", f"{s['fin'] - s['ini']:.3f}", wav], check=True)
            lista.append(f"file '{os.path.abspath(wav)}'")
        open("audio/lista.txt", "w").write("\n".join(lista))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "audio/lista.txt", "-c", "copy", "audio/todo.wav"], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", "audio/todo.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", final], check=True)
        os.remove(tmp)
    else:
        os.replace(tmp, final)
    print("LISTO:", final)

if __name__ == "__main__": main()
