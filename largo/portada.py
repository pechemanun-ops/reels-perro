"""Portada 1280x720 sin IA: foto a la derecha, texto grande a la izquierda.
Uso: python3 largo/portada.py foto.jpg "LINEA 1|LINEA 2" color salida.jpg
"""
import os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageEnhance

W, H = 1280, 720
foto, texto, color, salida = sys.argv[1:5]
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fuentes", "Poppins-Bold.ttf")

im = ImageOps.exif_transpose(Image.open(foto)).convert("RGB")
im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.25)).enhance(1.1)
base = ImageOps.fit(im, (W, H), centering=(0.5, 0.45))
# la foto se recorre a la derecha y la izquierda queda oscura para el texto
lienzo = Image.new("RGB", (W, H), "black")
foto_der = ImageOps.fit(im, (int(W * 0.62), H), centering=(0.5, 0.45))
fondo = base.filter(ImageFilter.GaussianBlur(25)); fondo = Image.blend(fondo, Image.new("RGB", (W, H)), 0.55)
lienzo.paste(fondo, (0, 0)); lienzo.paste(foto_der, (W - foto_der.width, 0))
grad = Image.new("L", (W, H), 0); g = ImageDraw.Draw(grad)
x0 = W - foto_der.width
for x in range(0, 260):
    g.line([(x0 + x, 0), (x0 + x, H)], fill=int(255 * (1 - x / 260)))
g.rectangle([0, 0, x0, H], fill=255)
lienzo = Image.composite(Image.blend(lienzo, Image.new("RGB", (W, H)), 0.55), lienzo, grad)
d = ImageDraw.Draw(lienzo)
lineas = texto.split("|")
size = 118
while True:
    f = ImageFont.truetype(F, size)
    if max(d.textlength(l, font=f) for l in lineas) <= 640 or size < 60: break
    size -= 4
alto = len(lineas) * int(size * 1.08); y = (H - alto) / 2
for i, l in enumerate(lineas):
    c = color if i == len(lineas) - 1 else "white"
    d.text((48, y), l, font=f, fill=c, stroke_width=10, stroke_fill="black"); y += int(size * 1.08)
d.rectangle([48, y + 14, 48 + 220, y + 30], fill=color)
lienzo.save(salida, quality=92)
print(salida, os.path.getsize(salida) // 1024, "KB")
