"""Escenarios animados para la serie: parque, casa y noche, más emojis flotantes."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
SUELO = 1095
TEMA = {"bano": "casa", "olfato": "parque", "cabeza": "casa", "orejas": "parque", "jadeo": "parque", "revolcarse": "parque",
        "pasto": "parque", "dormir": "noche", "lamer": "casa", "colores": "parque", "panza": "casa", "calor": "parque",
        "palabras": "casa", "anios": "casa", "regano": "casa", "vueltas": "noche", "sentarse": "parque", "patear": "parque",
        "toxicos": "casa", "nariz": "casa", "cola": "parque", "ojitos": "casa", "bostezo": "noche", "bigotes": "parque", "lista": "parque", "suenos": "noche", "ojosnoche": "noche", "dientes": "casa", "temperatura": "casa", "galgo": "parque", "basenji": "parque", "oido": "parque", "parpado": "casa", "dalmatas": "casa", "agua": "casa", "zoomies": "casa", "sabores": "casa", "superpoderes": "parque", "diferencias": "casa", "cosasquehago": "noche", "cachorros": "casa"}
EMOJIS = {"bano": "🚽🐾❤️", "olfato": "👃🦴🌸", "cabeza": "❓🎾🧸", "orejas": "👂🐾❗", "jadeo": "🥵💧☀️", "revolcarse": "🌿🤢🐾",
          "pasto": "🌿🍃🐾", "dormir": "😴💤🌙", "lamer": "👅❤️🐾", "colores": "🎨🎾🌈", "panza": "🐾❤️✋", "calor": "🌡️🥵💧",
          "palabras": "💬🧠🎾", "anios": "🎂⏳🐶", "regano": "😔🦴❤️", "vueltas": "🌀🐺💤", "sentarse": "🦴⭐🐾", "patear": "🐾📩🌱",
          "toxicos": "🍫🍇🧅", "nariz": "👃✨🐾", "cola": "🌀🎾😂", "ojitos": "🥺❤️🐾", "bostezo": "🥱💤😴", "bigotes": "✂️🚫🐾", "lista": "🤯🐾❓", "suenos": "😴💭🌙", "ojosnoche": "👀🌙✨", "dientes": "🦷🐶😁", "temperatura": "🌡️🐶❤️", "galgo": "💨🏃🐕", "basenji": "🎶🐶🌍", "oido": "👂🔊🐾", "parpado": "👁️🐶✨", "dalmatas": "⚪⚫🐾", "agua": "💧👅🐶", "zoomies": "🌀💨😂", "sabores": "👅🍖🐶", "superpoderes": "🦸👃👂", "diferencias": "🧍🐶🆚", "cosasquehago": "😴💦🌀", "cachorros": "🍼🐶❤️"}

import re
def grupos(s): return re.findall(r".\ufe0f?", s)
_EF = None
for p in ("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "/system/fonts/NotoColorEmoji.ttf"):
    if os.path.exists(p): _EF = p; break
_cache = {}
def emoji(ch, tam):
    """Imagen RGBA de un emoji (None si no hay fuente de emojis)."""
    if _EF is None: return None
    k = (ch, int(tam))
    if k not in _cache:
        f = ImageFont.truetype(_EF, 109); im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
        bb = im.getbbox() or (0, 0, 1, 1); im = im.crop(bb)
        s = tam / max(im.size); _cache[k] = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    return _cache[k]

def pegar_emoji(capa, ch, cx, cy, tam, alpha=1.0, rot=0.0):
    im = emoji(ch, tam)
    if im is None or alpha <= 0.01: return
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    capa.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def _grad(top, bot, y0=0, y1=H):
    k = np.clip((np.arange(H, dtype=np.float32) - y0) / max(1, y1 - y0), 0, 1)[:, None, None]
    return np.broadcast_to(np.array(top, np.float32) * (1 - k) + np.array(bot, np.float32) * k, (H, W, 3)).copy()

def fondo(tema):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    if tema == "parque":
        a = _grad((92, 170, 230), (200, 236, 250), 0, SUELO)
        im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
        d.ellipse([-300, 880, 700, 1400], fill=(120, 190, 100)); d.ellipse([400, 900, 1500, 1450], fill=(105, 180, 90))
        d.rectangle([0, SUELO, W, H], fill=(86, 160, 70))
        for x, s in ((90, 1.0), (1000, 1.15)):
            d.rectangle([x - 18 * s, 820, x + 18 * s, SUELO + 10], fill=(110, 75, 45))
            for dx, dy, r in ((0, -80, 120), (-70, -10, 95), (70, -10, 95)):
                d.ellipse([x + dx * s - r * s, 820 + dy * s - r * s, x + dx * s + r * s, 820 + dy * s + r * s], fill=(60, 140, 60))
        d.rectangle([0, SUELO + 260, W, H], fill=(72, 140, 58))
    elif tema == "casa":
        a = _grad((243, 220, 186), (226, 196, 154), 0, SUELO)
        im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
        d.rectangle([110, 470, 430, 800], fill=(250, 245, 235)); d.rectangle([128, 488, 412, 782], fill=(150, 205, 240))
        d.line([(270, 488), (270, 782)], fill=(250, 245, 235), width=12); d.line([(128, 635), (412, 635)], fill=(250, 245, 235), width=12)
        d.rectangle([760, 520, 980, 690], fill=(120, 80, 50)); d.rectangle([776, 536, 964, 674], fill=(250, 200, 120))
        d.ellipse([820, 570, 920, 650], fill=(240, 150, 90))
        d.rectangle([0, SUELO, W, H], fill=(170, 110, 65))
        for y in range(SUELO, H, 70): d.line([(0, y), (W, y)], fill=(140, 88, 50), width=4)
        for k, y in enumerate(range(SUELO, H, 70)):
            for x in range((k % 2) * 180, W, 360): d.line([(x, y), (x, y + 70)], fill=(140, 88, 50), width=4)
        d.ellipse([170, SUELO - 20, 910, SUELO + 110], fill=(190, 70, 70)); d.ellipse([210, SUELO - 5, 870, SUELO + 95], fill=(215, 95, 85))
    else:  # noche
        a = _grad((10, 14, 40), (40, 40, 90), 0, SUELO)
        im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
        d.ellipse([-300, 900, 700, 1400], fill=(25, 45, 45)); d.ellipse([400, 920, 1500, 1450], fill=(20, 38, 40))
        d.rectangle([0, SUELO, W, H], fill=(18, 40, 32))
    arr = np.asarray(im, np.float32)
    # banda oscura arriba para que el título se lea siempre
    k = np.clip(1 - np.arange(H, dtype=np.float32) / 430, 0, 1)[:, None, None] ** 1.5
    arr = arr * (1 - 0.6 * k)
    return arr

_rng = np.random.default_rng(21)
NUBES = [(_rng.uniform(0, W), _rng.uniform(430, 640), _rng.uniform(0.7, 1.3), _rng.uniform(8, 18)) for _ in range(4)]
PASTO = [(_rng.uniform(0, W), _rng.uniform(26, 50), _rng.uniform(0, 6.28)) for _ in range(170)]
MOTAS = [(_rng.uniform(0, W), _rng.uniform(420, 1080), _rng.uniform(0, 6.28), _rng.uniform(8, 20)) for _ in range(40)]
FLOT = [(_rng.uniform(80, W - 80), _rng.uniform(0, 1), _rng.uniform(0, 6.28), _rng.uniform(55, 85)) for _ in range(7)]

def animar(fr, capa, tema, t, slug, glow):
    d = ImageDraw.Draw(capa)
    if tema == "parque":
        glow(fr, 930, 470, 240, (255, 230, 150), 0.9); glow(fr, 930, 470, 70, (255, 250, 220), 1.4, f=2.0)
        for x0, y, s, v in NUBES:
            x = (x0 + v * t) % (W + 400) - 200
            for dx, dy, r in ((0, 0, 60), (55, -25, 55), (110, 0, 60), (55, 15, 55)):
                d.ellipse([x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s], fill=(255, 255, 255, 215))
        for x, h, ph in PASTO:
            sw = 8 * math.sin(t * 2.2 + ph + x * 0.01)
            d.line([(x, SUELO + 6), (x + sw, SUELO - h)], fill=(60, 140, 55, 255), width=5)
    elif tema == "casa":
        glow(fr, 270, 635, 260, (255, 240, 200), 0.45)
        for x0, y0, ph, v in MOTAS:
            x = x0 + 20 * math.sin(t * 0.6 + ph); y = y0 - (v * t) % 600
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 250, 230, 120))
    else:
        glow(fr, 930, 470, 200, (200, 210, 255), 0.6); glow(fr, 930, 470, 70, (245, 245, 255), 1.5, f=1.5)
        for x0, y0, ph, v in MOTAS:
            x = x0 + 30 * math.sin(t * 0.5 + ph); y = 700 + (y0 - 420) * 0.6 + 20 * math.cos(t * 0.7 + ph)
            k = 0.5 + 0.5 * math.sin(t * 3 + ph)
            glow(fr, x, y, 16, (220, 255, 120), 0.8 * k)
    # emojis que flotan detrás del perro
    em = grupos(EMOJIS.get(slug, "🐾"))
    for j, (x0, y0, ph, tam) in enumerate(FLOT):
        ch = em[j % len(em)]
        p = (y0 + t * 0.05) % 1.0
        y = 1050 - p * 640; x = x0 + 30 * math.sin(t * 1.3 + ph)
        a = math.sin(math.pi * p) * 0.85
        pegar_emoji(capa, ch, x, y, tam, a, rot=12 * math.sin(t * 1.1 + ph))
