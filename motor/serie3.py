"""Plantilla de la serie 'Todo sobre tu perro'. Uso: python serie.py N [--prev]
Usa el motor de estrella_verde.py / estrella_con_sonido.py y el border collie de perro_hd.py, sin modificarlos."""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageOps
import estrella_verde as base
from estrella_verde import W, H, fuente, glow, centrado, suav
import estrella_con_sonido as snd
from estrella_con_sonido import poner, pop, whoosh, campana, brillos, reverb, SR
import perro_v3 as perro_hd
import escena_v3 as ev
import zlib
import escenarios as esc
from contenido import VIDEOS

IDX = int(sys.argv[1]); V = VIDEOS[IDX]
base.SEGS[:] = [(f"s{i+1}", txt) for i, (txt, _, _) in enumerate(V["esc"])]
ORO, BL, VER = (255, 214, 10), (255, 255, 255), (90, 235, 150)
POSE0 = dict(bow=0.0, cola=40.0, wag=1.0, orejas=0.0, lengua=0.0, boca=0.0, pelo=0.0)

def _fondo():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); k = yy / H
    bg = np.array([18, 22, 48], np.float32) * (1 - k[..., None]) + np.array([60, 34, 52], np.float32) * k[..., None]
    d = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.46) / H) ** 2)
    return bg + np.exp(-d * 5)[..., None] * np.array([46, 32, 20], np.float32)
TEMA = esc.TEMA.get(V["slug"], "parque")
base.BG = esc.fondo(TEMA)
EMO = esc.grupos(esc.EMOJIS.get(V["slug"], "🐾"))

def etq(d, txt, x, y, tam, col, a):
    f = fuente(tam); d.text((x - f.getlength(txt) / 2, y), txt, font=f, fill=col + (int(255 * a),), stroke_width=4, stroke_fill=(8, 6, 14, int(255 * a)))

def pose_en(seg, t):
    i = max(j for j, s in enumerate(seg) if s["ini"] <= t + 1e-6) if t >= seg[0]["ini"] else 0
    p1 = {**POSE0, **V["esc"][i][2]}; p0 = {**POSE0, **V["esc"][i - 1][2]} if i else p1
    k = suav((t - seg[i]["ini"]) / 0.5)
    return i, {key: p0[key] + (p1[key] - p0[key]) * k for key in POSE0}

XS = [520, 640, 490, 610, 500, 590, 520]
PISO = 1095
RAZA_FIJA = {"bano": "border", "dalmatas": "dalmata", "galgo": "galgo", "basenji": "basenji", "cachorros": "dalmata", "olfato": "beagle", "oido": "husky",
             "temperatura": "chihuahua", "dientes": "labrador", "palabras": "border"}
ROTA = ["labrador", "beagle", "husky", "border", "chihuahua", "dalmata", "basenji"]
RAZA = V.get("raza") or RAZA_FIJA.get(V["slug"]) or ROTA[zlib.crc32(V["slug"].encode()) % len(ROTA)]
PALABRAS = [("plato", ("agua", "tomar", "beber", "lengua", "sabor", "papila")), ("olfatea", ("olf", "huel", "olor", "nariz", "oler", "rastro")),
            ("corre", ("corre", "rápid", "velocidad", "zoomies", "kilómetros", "loco")), ("pelota", ("pelota", "juega", "jugar", "jugu", "juego")),
            ("acaricia", ("acaric", "panza", "lame", "beso", "caricia", "te sigue", "ojitos", "humano", "dueño", "contigo", "conquist")),
            ("salta", ("salta", "brinca", "feliz", "emocion"))]
CICLO = ["acaricia", "pelota", "olfatea", "corre", "plato", "salta"]
def _acciones():
    out = ["entra"]; usados = set()
    for k, e in enumerate(V["esc"][1:], 1):
        if len(e) > 3 and e[3]: out.append(e[3]); continue
        txt = e[0].lower(); a = next((n for n, kw in PALABRAS if any(w in txt for w in kw) and n not in usados), None)
        if a is None and V["esc"][k][2].get("bow", 0) < 0.5 and V["esc"][k][2] is not POSE0:
            a = CICLO[(zlib.crc32(V["slug"].encode()) + k) % len(CICLO)]
            if a in usados: a = None
        out.append(a or "nada"); usados.add(a)
    return out
ACC = _acciones()
def _xf(i):
    a = ACC[i] if i < len(ACC) else "nada"
    return 470 if a in ("acaricia", "saluda") else 520 if a == "pelota" else XS[i % len(XS)]
def posicion(t, seg):
    i = max(j for j, s in enumerate(seg) if s["ini"] <= t + 1e-6); lt = t - seg[i]["ini"]; a = ACC[i]
    x0, x1 = (_xf(i - 1) if i else 520), _xf(i)
    if a == "corre" and lt < 2.6:
        ruta = [x0, 860, 250, x1]; j = min(2, int(lt / 0.85)); k = suav((lt - j * 0.85) / 0.85)
        xa, xb = ruta[j], ruta[j + 1]; return xa + (xb - xa) * k, 1.7, xb < xa
    if a == "pelota":
        k = min(1.0, max(0.0, (lt - 0.55) / 0.9)); return x0 + (x1 - x0) * suav(k), (1.3 if 0 < k < 1 else 0.0), True
    k = min(1.0, max(0.0, (lt - 0.05) / 0.9)); andando = 0.0 < k < 1.0 and x0 != x1
    if a == "olfatea" and not andando: return x1 + 40 * math.sin(lt * 1.3), 0.35, False
    return x0 + (x1 - x0) * suav(k), (1.0 if andando else 0.0), (andando and x1 < x0)
def _old_posicion(t, seg):
    """Dónde está el perro: entra caminando y en cada escena camina a otro lugar (volteando hacia donde va)."""
    if t < 0.9: return -260 + 780 * suav(t / 0.9), 1.0, False
    i = max(j for j, s in enumerate(seg) if s["ini"] <= t + 1e-6)
    x0 = XS[(i - 1) % len(XS)] if i else 520; x1 = XS[i % len(XS)] if i else 520
    lt = t - seg[i]["ini"]; k = min(1.0, max(0.0, (lt - 0.05) / 0.9))
    andando = 0.0 < k < 1.0 and x0 != x1
    return x0 + (x1 - x0) * suav(k), (1.0 if andando else 0.0), (andando and x1 < x0)

def partir(txt, f, ancho):
    out, cur = [], ""
    for w in txt.split():
        p = (cur + " " + w).strip()
        if f.getlength(p) > ancho and cur: out.append(cur); cur = w
        else: cur = p
    return out + [cur]
def hacer_frame(t, seg, vis, total):
    fr = base.BG.copy()
    if TEMA == "noche": base.estrellas(fr, t, 0.9)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    i, ps = pose_en(seg, t); lt = t - seg[i]["ini"]; fin = total - t
    a_out = min(1.0, fin / 0.5)
    esc.animar(fr, capa, TEMA, t, V["slug"], glow)
    etq(d, "TODO SOBRE TU PERRO", 540, 150, 40, ORO, a_out)
    centrado(d, V["titulo"], 230, 78, BL, a=int(255 * a_out))
    # perro (con un leve rebote) y luz detrás
    if ps["lengua"] > 0.01: ps["lengua"] *= 0.6 + 0.4 * abs(math.sin(t * 6))
    xd, andar, mira_izq = posicion(t, seg); a = ACC[i]
    dur = seg[i]["fin"] - seg[i]["ini"]; ent = suav(lt / 0.5) * min(1.0, (dur - lt) / 0.4) * a_out
    salto = 45 * math.sin(math.pi * min(1, max(0, (lt - 0.25) / 0.45))) if V["esc"][i][1] else 0
    if a == "salta": salto = max(salto, 110 * abs(math.sin(lt * 4.2)) * min(1, lt / 0.6))
    if a == "plato" and andar == 0: ps.update(bow=0.8 * ent, lengua=1.0 * ent, cola=55, wag=1.4)
    if a == "olfatea": ps.update(bow=max(ps["bow"], 0.6 * ent), wag=1.2)
    if a in ("acaricia", "saluda"): ps.update(orejas=max(ps["orejas"], 0.5), cola=60, wag=1.8, lengua=max(ps["lengua"], 0.5))
    if a in ("pelota", "corre"): ps.update(boca=max(ps["boca"], 0.4), wag=1.6, cola=55)
    yd = 860 + 6 * math.sin(t * 2.2) - salto
    if a == "plato" and andar == 0: ev.plato(d, xd + 300, PISO, t, ent)
    if a == "pelota":
        tl = (lt - 0.15) / 0.85
        if tl < 1: bx, by = 900 - 650 * max(0, tl), PISO - 34 - 380 * math.sin(math.pi * max(0, min(1, tl))) - 300 * (1 - min(1, max(0, tl)))
        else: bx, by = 250, PISO - 34 - 60 * abs(math.sin((lt - 1.0) * 5)) * math.exp(-(lt - 1.0) * 1.5)
        if lt > 0.15: ev.pelota(d, bx, by, 34, a_out, giro=lt * 400)
    if mira_izq:
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cab = perro_hd.perro(tmp, W - xd, yd, 150, t, alpha=int(255 * a_out), andar=andar, nod=1.0, raza=RAZA, **ps)[0]
        capa.alpha_composite(ImageOps.mirror(tmp)); cab = (W - cab[0], cab[1])
    else:
        cab = perro_hd.perro(capa, xd, yd, 150, t, alpha=int(255 * a_out), andar=andar, nod=1.0, raza=RAZA, **ps)[0]
    if a == "olfatea": ev.olor(d, cab[0] + (-140 if mira_izq else 0), PISO - 60, t, ent)
    if a == "corre" and andar > 1:
        for k in range(4): d.ellipse([xd - 230 - 40 * k, PISO - 30 - 8 * k, xd - 170 - 40 * k, PISO + 5 - 8 * k], fill=(210, 190, 150, int(90 * a_out / (k + 1))))
    if a in ("acaricia", "pelota", "saluda"):
        hx = 990 + 380 * (1 - ent)
        acc_h = "acaricia" if (a == "acaricia" and andar == 0 and lt > 1.0) else "lanza" if a == "pelota" else "saluda" if a == "saluda" or (a == "acaricia" and lt <= 1.0) else "parado"
        ev.humano(capa, hx, PISO, t, acc_h, objetivo=(cab[0] - 20, cab[1] - 55), alpha=ent, k_lanzar=min(1, max(0, lt / 0.25)))
    # colores (solo en el video de la vista)
    if V.get("colores") and i >= 2:
        q = suav((lt - 0.3) / 0.4) * a_out
        cols = [("azul", (60, 110, 255), (70, 110, 230)), ("amarillo", (250, 220, 40), (225, 205, 80)),
                ("rojo", (230, 50, 40), (120, 110, 70)), ("verde", (40, 180, 70), (170, 160, 110))]
        for j, (nom, c_h, c_p) in enumerate(cols):
            x = 165 + j * 250; y = 480
            d.rounded_rectangle([x - 95, y, x - 5, y + 70], radius=14, fill=c_h + (int(255 * q),))
            d.rounded_rectangle([x + 5, y, x + 95, y + 70], radius=14, fill=c_p + (int(255 * q),))
            etq(d, nom, x, y + 78, 30, BL, q)
        etq(d, "tú  |  tu perro (aprox.)", 540, 440, 30, (210, 210, 225), q)
    # tarjeta del dato
    card = V["esc"][i][1]
    if i == 0 and card:
        q = min(1.0, (seg[0]["fin"] - t) / 0.3) * a_out; pop_ = 1.0 + 0.25 * max(0.0, 1 - t / 0.25)
        f = fuente(int(104 * pop_)); lineas = partir(card, f, 980)
        for k, ln in enumerate(lineas):
            y = 395 + k * 115 * pop_
            d.text((540 - f.getlength(ln) / 2, y), ln, font=f, fill=(255, 214, 10, int(255 * q)), stroke_width=10, stroke_fill=(15, 12, 20, int(255 * q)))
        card = None
    if card:
        q = suav((lt - 0.25) / 0.35) * min(1.0, (seg[i]["fin"] - t) / 0.3) * a_out
        if q > 0:
            f = fuente(58); w = f.getlength(card) + 80; s = 0.9 + 0.1 * q
            x0, y0 = 540 - w / 2 * s, 1150; d.rounded_rectangle([x0, y0, x0 + w * s, y0 + 100], radius=50, fill=(255, 214, 10, int(240 * q)))
            d.text((540 - f.getlength(card) / 2, y0 + 18), card, font=f, fill=(20, 16, 24, int(255 * q)))
            esc.pegar_emoji(capa, EMO[i % len(EMO)], x0 - 45, y0 + 50, 110 * s, q, rot=10 * math.sin(t * 4))
    # cierre
    if i == len(seg) - 1 and lt > 0.4:
        q = suav((lt - 0.4) / 0.4) * a_out
        if V["cta"] == "apapacho":
            d.rounded_rectangle([140, 1640, 940, 1740], radius=50, fill=(37, 211, 102, int(255 * q)))
            etq(d, "APAPACHO · Escríbenos", 540, 1660, 50, BL, q)
        else:
            etq(d, "Síguenos para más datos de perros", 540, 1665, 44, ORO, q)
    # avance y fuente
    for j in range(len(seg)):
        c = ORO if j <= i else (90, 90, 110)
        d.ellipse([540 - 70 + j * 35 - 8, 1770 - 8, 540 - 70 + j * 35 + 8, 1770 + 8], fill=c + (int(220 * a_out),))
    f = fuente(28); src = "Fuente: " + V["fuente"]; d.text(((W - f.getlength(src)) / 2, 1810), src, font=f, fill=(235, 235, 240, int(230 * a_out)), stroke_width=3, stroke_fill=(10, 10, 14, int(200 * a_out)))
    for s in seg:
        if s["ini"] <= t < s["fin"]: base.subtitulo(d, s, t)
    fondo = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).convert("RGBA")
    img = Image.alpha_composite(fondo, capa).convert("RGB")
    if t < 0.6:
        z = 1.0 + 0.14 * (1 - suav(t / 0.6)); cw, ch = int(W / z), int(H / z)
        img = img.crop(((W - cw) // 2, (H - ch) // 2 - 60, (W - cw) // 2 + cw, (H - ch) // 2 - 60 + ch)).resize((W, H), Image.BILINEAR)
    return np.asarray(img)
base.hacer_frame = hacer_frame

def efectos(seg, vis, total):
    p = np.zeros(int(total * SR) + SR)
    poner(p, pop(420, 0.9), 0.0); poner(p, whoosh(0.5, 0.5), 0.0); poner(p, campana(784, 2.0, 0.35), 0.05); poner(p, brillos(1.0, 0.25, 1700), 0.1)
    for k, s in enumerate(seg):
        if k: poner(p, whoosh(0.9, 0.4), s["ini"] - 0.45)
        if V["esc"][k][1]: poner(p, pop(500 + 90 * k, 0.45), s["ini"] + 0.3)
    fin = seg[-1]["ini"]
    for k, f in enumerate((523, 659, 784, 1046)): poner(p, campana(f, 2.5, 0.28), fin + 0.5 + k * 0.12)
    return reverb(p)
snd.efectos = efectos

def voz_kokoro():
    from kokoro_onnx import Kokoro; import soundfile as sf
    KK = os.path.expanduser("~/kokoro"); k = Kokoro(f"{KK}/kokoro.onnx", f"{KK}/voices.bin")
    os.makedirs("audio", exist_ok=True); durs = []
    for i, (_, txt) in enumerate(base.SEGS):
        a, sr = k.create(txt, voice="em_alex", speed=1.12, lang="es"); sf.write(f"audio/seg{i}.wav", a, sr)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"audio/seg{i}.wav", "-b:a", "192k", f"audio/seg{i}.mp3"], check=True)
        durs.append(len(a) / sr)
    return durs

def main():
    trab = f"trabajo3/{IDX:02d}_{V['slug']}"; os.makedirs(trab, exist_ok=True); os.chdir(trab)
    if "--prev" in sys.argv:
        seg, vis, total = base.calcular_tiempos()
        ims = [Image.fromarray(hacer_frame(s["ini"] + (s["fin"] - s["ini"]) * 0.7, seg, vis, total)).resize((270, 480)) for s in seg]
        c = Image.new("RGB", (270 * len(ims), 480)); [c.paste(im, (j * 270, 0)) for j, im in enumerate(ims)]; c.save("prev.png"); print(os.path.abspath("prev.png")); return
    durs = voz_kokoro(); seg, vis, total = base.calcular_tiempos(durs)
    os.makedirs("salida", exist_ok=True); snd.mezclar(seg, vis, total, True)
    n = int(total * base.FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(base.FPS), "-i", "-",
                           "-i", "audio/mezcla.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                           "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest",
                           f"../../final3/{IDX + 1:02d}_{V['slug']}.mp4"], stdin=subprocess.PIPE)
    for k in range(n): ff.stdin.write(hacer_frame(k / base.FPS, seg, vis, total).tobytes())
    ff.stdin.close(); ff.wait(); print("LISTO", IDX + 1, V["slug"], f"{total:.1f}s", "rc", ff.returncode)

if __name__ == "__main__": main()
