"""Motor de videos largos (YouTube 16:9) para Todo sobre tu perro.

Uso:
  python3 largo/motor_largo.py voz    largo/guiones/NN_slug.txt      # genera la voz (Kokoro)
  python3 largo/motor_largo.py video  largo/guiones/NN_slug.txt fotos/CARPETA salida.mp4 [--prev]

Formato del guion (texto, una frase por linea):
  linea 1:  formato: documental | datos | mitos | antes | historia
  frase normal:            texto que se dice
  subtitulo distinto:      texto que se dice || texto que se lee
  tarjeta a pantalla:      @TEXTO GRANDE | texto chico @@ frase que se dice
     (en "mitos" una tarjeta que empieza con MITO sale roja y con REALIDAD verde)
Cada formato cambia voz, colores, letra, tarjetas, filtro de fotos y ritmo, para que
los videos del canal no se vean hechos con la misma plantilla.
"""
import glob, os, re, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageEnhance

W, H, FPS = 1920, 1080, 30
F = "/usr/share/fonts/truetype/google-fonts/"
def fnt(name, size):
    aqui = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fuentes", name)
    for p in [aqui, F + name, "/usr/share/fonts/truetype/dejavu/" + name, "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

ESTILOS = {
    "documental": dict(voz="em_alex", vel=0.92, pausa=0.45, bloque=9.0, zoom=(0.10, 2), filtro=None,
        sub=("Poppins-Bold.ttf", 58, "white", "black"), tarjeta=("#0d1b2a", "#ffd23f", "white", "Poppins-Bold.ttf")),
    "datos": dict(voz="ef_dora", vel=0.91, pausa=0.42, bloque=7.5, zoom=(0.14, 1), filtro="vivo",
        sub=("Poppins-Bold.ttf", 60, "#fff4d6", "#3b1f00"), tarjeta=("#ff7a00", "white", "#2b1500", "Poppins-Bold.ttf")),
    "mitos": dict(voz="em_santa", vel=0.88, pausa=0.45, bloque=8.5, zoom=(0.08, 2), filtro=None,
        sub=("Poppins-Bold.ttf", 58, "white", "black"), tarjeta=("#1f1f1f", "white", "#dddddd", "Poppins-Bold.ttf")),
    "antes": dict(voz="ef_dora", vel=0.88, pausa=0.48, bloque=9.5, zoom=(0.07, 3), filtro="suave",
        sub=("Poppins-Bold.ttf", 56, "#ffe45c", "black"), tarjeta=("#0f5257", "#ffe45c", "white", "Poppins-Bold.ttf")),
    "historia": dict(voz="em_alex", vel=0.88, pausa=0.55, bloque=10.5, zoom=(0.12, 1), filtro="antiguo",
        sub=("DejaVuSerif-Bold.ttf", 56, "#fff3dc", "#2a1a0a"), tarjeta=("#f1e3c6", "#5a3311", "#3a2a1a", "DejaVuSerif-Bold.ttf")),
}

def leer(guion):
    L = [l.rstrip("\n") for l in open(guion, encoding="utf-8") if l.strip()]
    formato = L[0].split(":", 1)[1].strip()
    frases = []
    for l in L[1:]:
        tarjeta = None
        if l.startswith("@"):
            t, l = l[1:].split("@@", 1); tarjeta = [x.strip() for x in t.split("|")]
        voz, sub = (l.split("||") + [None])[:2]
        voz = voz.strip(); sub = (sub or voz).strip()
        frases.append(dict(voz=voz, sub=sub, tarjeta=tarjeta))
    return formato, frases

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", p]).decode())

def hacer_voz(guion):
    from kokoro_onnx import Kokoro
    import soundfile as sf
    formato, frases = leer(guion); E = ESTILOS[formato]
    k = Kokoro(os.path.expanduser("~/kokoro/kokoro.onnx"), os.path.expanduser("~/kokoro/voices.bin"))
    d = guion[:-4] + "_audio"; os.makedirs(d, exist_ok=True)
    for i, f in enumerate(frases):
        p = f"{d}/f{i:03d}.wav"
        if os.path.exists(p): continue
        a, sr = k.create(f["voz"], voice=E["voz"], speed=E["vel"], lang="es-419")
        sf.write(p, a, sr)
    total = sum(dur(p) for p in glob.glob(d + "/*.wav")) + E["pausa"] * len(frases)
    print(f"{len(frases)} frases, {total/60:.2f} min")

def filtrar(im, filtro):
    if filtro == "vivo":
        im = ImageEnhance.Color(im).enhance(1.25); im = ImageEnhance.Contrast(im).enhance(1.08)
    elif filtro == "suave":
        im = ImageEnhance.Brightness(im).enhance(1.05); im = ImageEnhance.Color(im).enhance(0.92)
    elif filtro == "antiguo":
        g = ImageOps.grayscale(im); im = Image.merge("RGB", [g.point(lambda v: min(255, v * 1.07 + 18)),
            g.point(lambda v: v * 0.97 + 8), g.point(lambda v: v * 0.80)])
    return im

def fondo(foto, filtro, marco):
    im = filtrar(ImageOps.exif_transpose(Image.open(foto)).convert("RGB"), filtro)
    bg = ImageOps.fit(im, (W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.blend(bg, Image.new("RGB", (W, H)), 0.35)
    fg = im.copy(); fg.thumbnail((W, H))
    if fg.height < H:
        fg = fg.resize((int(fg.width * H / fg.height), H))
        if fg.width > W: fg = ImageOps.fit(fg, (W, H))
    x, y = (W - fg.width) // 2, (H - fg.height) // 2
    bg.paste(fg, (x, y))
    if marco and fg.width < W:  # borde fino en el estilo "antes"
        ImageDraw.Draw(bg).rectangle([x - 4, y, x + fg.width + 3, y + fg.height - 1], outline="#ffe45c", width=6)
    return bg

def tarjeta(formato, partes, path):
    bgc, c1, c2, fuente = ESTILOS[formato]["tarjeta"]
    grande = partes[0]; chico = partes[1] if len(partes) > 1 else ""
    if formato == "mitos":
        if grande.upper().startswith("MITO"): bgc, c1 = "#8b0e0e", "white"
        elif grande.upper().startswith("REALIDAD"): bgc, c1 = "#0b6b2f", "white"
    im = Image.new("RGB", (W, H), bgc); d = ImageDraw.Draw(im)
    if formato == "datos":
        d.ellipse([W / 2 - 330, H / 2 - 330, W / 2 + 330, H / 2 + 330], fill="#ff9a3c")
    if formato == "historia":
        d.rectangle([60, 60, W - 60, H - 60], outline=c2, width=4)
    size = 170 if len(grande) <= 10 else 120 if len(grande) <= 22 else 90
    f1 = fnt(fuente, size); lineas = textwrap.wrap(grande, 18 if size > 100 else 26)
    alto = len(lineas) * int(size * 1.15); y = H / 2 - alto / 2 - (60 if chico else 0)
    for ln in lineas:
        w = d.textlength(ln, font=f1); d.text(((W - w) / 2, y), ln, font=f1, fill=c1); y += int(size * 1.15)
    if chico:
        f2 = fnt(fuente, 60); y += 30
        for ln in textwrap.wrap(chico, 44):
            w = d.textlength(ln, font=f2); d.text(((W - w) / 2, y), ln, font=f2, fill=c2); y += 78
    im.save(path)

def trozos(t, n=34):
    out, cur = [], ""
    for w in t.split():
        if cur and len(cur) + 1 + len(w) > n: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return out + ([cur] if cur else [])

def subtitulo(formato, texto, path):
    fuente, size, color, borde = ESTILOS[formato]["sub"]
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = fnt(fuente, size)
    w = d.textlength(texto, font=f)
    if formato == "datos":
        d.rounded_rectangle([(W - w) / 2 - 28, H - 205, (W + w) / 2 + 28, H - 105], 24, fill=(255, 122, 0, 215))
        d.text(((W - w) / 2, H - 195), texto, font=f, fill="white")
    else:
        d.text(((W - w) / 2, H - 190), texto, font=f, fill=color, stroke_width=6, stroke_fill=borde)
    im.save(path)

def ahash(p):
    im = ImageOps.grayscale(Image.open(p)).resize((8, 8)); px = list(im.getdata()); m = sum(px) / 64
    return sum(1 << i for i, v in enumerate(px) if v > m)

def fotos_unicas(carpeta):
    vistas, out = [], []
    for p in sorted(glob.glob(carpeta + "/*.jpg")):
        h = ahash(p)
        if any(bin(h ^ x).count("1") <= 6 for x in vistas): continue
        vistas.append(h); out.append(p)
    return out

def hacer_video(guion, carpeta, salida, prev=False):
    formato, frases = leer(guion); E = ESTILOS[formato]
    adir = guion[:-4] + "_audio"
    audios = sorted(glob.glob(adir + "/f*.wav")); assert len(audios) == len(frases), "falta voz"
    fotos = fotos_unicas(carpeta); assert fotos, "sin fotos"
    tmp = guion[:-4] + "_tmp"; os.makedirs(tmp, exist_ok=True)
    # bloques: una tarjeta es su propio bloque; las demas frases se juntan hasta E["bloque"] s
    bloques, cur = [], []
    for f, a in zip(frases, audios):
        f = dict(f, audio=a, d=dur(a) + E["pausa"])
        if f["tarjeta"]:
            if cur: bloques.append(cur); cur = []
            bloques.append([f]); continue
        cur.append(f)
        if sum(x["d"] for x in cur) >= E["bloque"]: bloques.append(cur); cur = []
    if cur: bloques.append(cur)
    if prev: bloques = bloques[:4]
    partes, nf, ns, caps_cap, t_total = [], 0, 0, [], 0.0
    zoom_amt, zoom_cada = E["zoom"]
    for b, bl in enumerate(bloques):
        D = sum(x["d"] for x in bl); n = round(D * FPS); base = f"{tmp}/b{b:03d}.png"
        es_tarjeta = bl[0]["tarjeta"] is not None
        if es_tarjeta: caps_cap.append((t_total, " - ".join(bl[0]["tarjeta"])))
        t_total += n / FPS
        if es_tarjeta:
            tarjeta(formato, bl[0]["tarjeta"], base); con_zoom = formato in ("datos", "historia")
        else:
            fondo(fotos[nf % len(fotos)], E["filtro"], formato == "antes").save(base); nf += 1
            con_zoom = (nf % zoom_cada) != 0 or zoom_cada == 1
        caps, t0 = [], 0.0
        if not es_tarjeta:
            for x in bl:
                ts = trozos(x["sub"]); tot = sum(len(s) for s in ts); t = t0; voz = x["d"] - E["pausa"]
                for s in ts:
                    dt = voz * len(s) / tot; p = f"{tmp}/c{ns:04d}.png"; ns += 1
                    subtitulo(formato, s, p); caps.append((p, t, t + dt)); t += dt
                t0 += x["d"]
        if con_zoom:
            amt = zoom_amt if not es_tarjeta else 0.05
            z = f"1+{amt}*on/{n}" if (b % 2 == 0 or formato != "documental") else f"{1+amt}-{amt}*on/{n}"
            v0 = (f"[0:v]scale={W*2}:{H*2},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                  f":d={n}:s={W}x{H}:fps={FPS}")
            inp = ["-i", base]
        else:
            v0 = f"[0:v]loop=-1:1,trim=duration={D:.3f},setpts=N/{FPS}/TB"
            inp = ["-framerate", str(FPS), "-i", base]
        # transicion: fundido corto de entrada (historia y mitos), corte seco en los demas
        if formato in ("historia", "mitos") and b > 0: v0 += ",fade=t=in:st=0:d=0.35"
        flt = [v0 + ",format=yuv420p[v0]"]; last = "v0"
        for k, (p, a, e) in enumerate(caps):
            inp += ["-i", p]
            flt.append(f"[{last}][{k+1}:v]overlay=0:0:enable='between(t,{a:.3f},{e:.3f})'[v{k+1}]"); last = f"v{k+1}"
        seg = f"{tmp}/s{b:03d}.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(flt), "-map", f"[{last}]",
            "-frames:v", str(n), "-r", str(FPS), "-c:v", "libx264", "-crf", "23", "-preset", "veryfast",
            "-pix_fmt", "yuv420p", f"{tmp}/part.mp4"], check=True)
        os.replace(f"{tmp}/part.mp4", seg); partes.append((seg, bl))
    with open(f"{tmp}/list.txt", "w") as fh:
        for seg, _ in partes: fh.write(f"file '{os.path.abspath(seg)}'\n")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt",
        "-c", "copy", f"{tmp}/video.mp4"], check=True)
    with open(f"{tmp}/alist.txt", "w") as fh:
        i = 0
        for _, bl in partes:
            for x in bl:
                p = f"{tmp}/a{i:03d}.wav"; i += 1
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", x["audio"], "-af", "aresample=44100,apad",
                    "-t", f"{x['d']:.3f}", "-ac", "1", p], check=True)
                fh.write(f"file '{os.path.abspath(p)}'\n")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{tmp}/alist.txt",
        "-af", "loudnorm=I=-14", "-ar", "44100", f"{tmp}/voz.wav"], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{tmp}/video.mp4", "-i", f"{tmp}/voz.wav",
        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
        "-shortest", salida + ".part.mp4"], check=True)
    os.replace(salida + ".part.mp4", salida)
    with open(salida[:-4] + "_capitulos.txt", "w", encoding="utf-8") as fh:
        if not caps_cap or caps_cap[0][0] > 0: fh.write("0:00 Introducción\n")
        for t, txt in caps_cap: fh.write(f"{int(t//60)}:{int(t%60):02d} {txt}\n")
    print("listo", salida, f"{dur(salida)/60:.2f} min, {nf} fotos usadas de {len(fotos)}")

if __name__ == "__main__":
    if sys.argv[1] == "voz": hacer_voz(sys.argv[2])
    else: hacer_video(sys.argv[2], sys.argv[3], sys.argv[4], "--prev" in sys.argv)
