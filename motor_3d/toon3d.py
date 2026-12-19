# Motor 3D oficial (Sculta) para las sagas de todo_sobre_tu_perro123.
# Uso: python3 toon3d.py sagas3d.py slug1,slug2 [--prev]
import math, os, subprocess, sys, importlib.util
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import toon
W, H, FPS, RF = 1080, 1920, 30, 10
SC = os.environ.get("SCULTA", "/tmp/sc/node_modules/.bin/sculta")
FUENTE = toon.FUENTE
K = (0.08, 0.08, 0.1)

class Esc:
    def __init__(s): s.L = []; s.n = 0
    def add(s, prim, col, x=0, y=0, z=0, ang=0, lx=0, ly=0, lz=0, pre="", emis=None):
        s.n += 1; nm = f"o{s.n}"
        e = f", emissive={tuple(emis)}, emissive_strength=2.0" if emis else ""
        s.L.append(f"{nm} = {prim}{pre} | move({lx:.3f},{ly:.3f},{lz:.3f}) | rot(0,0,{ang:.1f}) | move({x:.3f},{y:.3f},{z:.3f}) | mat('m{s.n}',color={tuple(round(c, 3) for c in col)}{e})")

def oscuro(c, f=0.7): return tuple(v * f for v in c)

# ---------------- personajes ----------------
def perro(E, x, y, z=0, s=0.6, ang=0, c=(0.85, 0.6, 0.3), c2=None, orejas="caidas", cara="normal", paso=None, cola=0.0, cab=0.0, manchas=False, collar=None, gordo=1.0, ojos=None):
    P = lambda v: v * s; A = dict(x=x, y=y, z=z, ang=ang)
    c2 = c2 or oscuro(c, 0.65)
    E.add(f"sphere({P(1.0)}) | scale({1.5*gordo:.2f},{0.9*gordo:.2f},0.9)", c, lz=P(1.25), **A)
    if manchas:
        for i, (mx, my, mz) in enumerate(((0.5, 0.6, 1.5), (-0.6, 0.55, 1.2), (-0.2, -0.65, 1.5), (0.7, -0.55, 1.1))):
            E.add(f"sphere({P(0.28)})", c2, lx=P(mx), ly=P(my), lz=P(mz), **A)
    for i, (dx, dy) in enumerate(((0.9, 0.45), (0.9, -0.45), (-0.9, 0.45), (-0.9, -0.45))):
        sw = 0 if paso is None else 28 * math.sin(paso + (0 if i in (0, 3) else math.pi))
        E.add(f"cyl({P(0.2)},{P(0.95)})", c, pre=f" | move(0,0,{-P(0.47):.3f}) | rot(0,{sw:.1f},0)", lx=P(dx), ly=P(dy), lz=P(0.95), **A)
    E.add(f"cyl({P(0.1)},{P(0.9)})", c, pre=f" | move(0,0,{P(0.45):.3f}) | rot({25*math.sin(cola):.1f},-35,0)", lx=-P(1.35), lz=P(1.5), **A)
    hz = P(2.15) + cab
    E.add(f"sphere({P(0.72)})", c, lx=P(1.45), lz=hz, **A)
    E.add(f"sphere({P(0.36)}) | scale(1.3,1,0.8)", (0.98, 0.9, 0.78), lx=P(2.05), lz=hz - P(0.18), **A)
    E.add(f"sphere({P(0.13)})", K, lx=P(2.47), lz=hz - P(0.08), **A)
    oz = {"cerrados": 0.15, "triste": 0.6}.get(cara, 1.0); osz = 1.35 if cara == "sorpresa" else 1.0
    for sy in (1, -1):
        if ojos: E.add(f"sphere({P(0.13*osz)}) | scale(1,1,{oz})", (0.97, 0.97, 0.97), lx=P(1.93), ly=sy * P(0.3), lz=hz + P(0.22), **A)
        E.add(f"sphere({P(0.12*osz)}) | scale(1,1,{oz})", ojos or K, lx=P(1.98), ly=sy * P(0.3), lz=hz + P(0.22), **A)
        if orejas == "paradas":
            E.add(f"cone({P(0.3)},{P(0.02)},{P(0.7)})", c2, pre=f" | rot({sy*-15},0,0)", lx=P(1.25), ly=sy * P(0.4), lz=hz + P(0.75), **A)
        else:
            caida = 1.5 if cara == "triste" else 1.3
            E.add(f"sphere({P(0.3)}) | scale(0.5,0.6,{caida})", c2, lx=P(1.3), ly=sy * P(0.62), lz=hz + P(0.05), **A)
    if cara == "enojado":
        for sy in (1, -1): E.add(f"box({P(0.08)},{P(0.32)},{P(0.08)}) | rot({sy*25},0,0)", K, lx=P(2.0), ly=sy * P(0.3), lz=hz + P(0.45), **A)
    if collar: E.add(f"torus({P(0.55)},{P(0.08)}) | rot(0,70,0)", collar, lx=P(1.0), lz=P(1.75), **A)

PIEL = [(0.98, 0.84, 0.72), (0.86, 0.66, 0.5), (0.62, 0.43, 0.3)]
def persona(E, x, y, z=0, s=1.0, ang=0, tipo="h", ropa=(0.3, 0.5, 0.8), pant=(0.2, 0.22, 0.3), piel=0, pelo=(0.25, 0.15, 0.08),
            gorra=None, lentes=False, bigote=False, canas=False, cara="normal", brazos="abajo", paso=None, bata=False, corbata=None):
    P = lambda v: v * s; A = dict(x=x, y=y, z=z, ang=ang)
    pc = PIEL[piel] if isinstance(piel, int) else piel; pe = (0.75, 0.75, 0.78) if canas else pelo
    for i, sy in enumerate((1, -1)):
        sw = 0 if paso is None else 25 * math.sin(paso + i * math.pi)
        E.add(f"cyl({P(0.17)},{P(1.3)})", pant, pre=f" | move(0,0,{-P(0.65):.3f}) | rot(0,{sw:.1f},0)", ly=sy * P(0.22), lz=P(1.35), **A)
        E.add(f"sphere({P(0.2)}) | scale(1.5,1,0.6)", (0.15, 0.12, 0.12), pre=f" | move({P(0.1):.3f},0,{-P(1.3):.3f}) | rot(0,{sw:.1f},0)", ly=sy * P(0.22), lz=P(1.35), **A)
    if tipo in ("m", "s"):
        E.add(f"cone({P(0.95)},{P(0.48)},{P(1.6)})", ropa, lz=P(2.0), **A)
    else:
        E.add(f"cyl({P(0.52)},{P(1.45)})", (0.96, 0.96, 0.97) if bata else ropa, lz=P(2.05), **A)
        if corbata: E.add(f"box({P(0.05)},{P(0.14)},{P(0.8)})", corbata, lx=P(0.52), lz=P(2.3), **A)
    E.add(f"sphere({P(0.62)})", pc, lz=P(3.35), **A)
    E.add(f"sphere({P(0.66)}) | scale(1,1,0.7)", pe, lx=-P(0.1), lz=P(3.62), **A)
    if tipo in ("m", "s"):
        E.add(f"box({P(0.35)},{P(1.2)},{P(1.0)})", pe, lx=-P(0.4), lz=P(3.05), **A)
    if gorra:
        E.add(f"cyl({P(0.66)},{P(0.35)})", gorra, lz=P(3.85), **A)
        E.add(f"box({P(0.5)},{P(0.9)},{P(0.08)})", gorra, lx=P(0.6), lz=P(3.72), **A)
    E.add(f"sphere({P(0.09)})", oscuro(pc, 0.85), lx=P(0.62), lz=P(3.27), **A)
    oz = {"cerrados": 0.15, "sorpresa": 1.5, "grita": 1.4}.get(cara, 1.0)
    for sy in (1, -1):
        E.add(f"sphere({P(0.1)}) | scale(1,1,{oz})", K, lx=P(0.6), ly=sy * P(0.21), lz=P(3.42), **A)
        rx = {"enojado": 25, "malo": 30, "grita": 20, "triste": -25}.get(cara, 0)
        E.add(f"box({P(0.06)},{P(0.24)},{P(0.06)}) | rot({sy*rx},0,0)", pe, lx=P(0.58), ly=sy * P(0.21), lz=P(3.6), **A)
        if lentes: E.add(f"torus({P(0.15)},{P(0.03)}) | rot(0,90,0)", K, lx=P(0.68), ly=sy * P(0.21), lz=P(3.42), **A)
    if cara in ("sorpresa", "grita"):
        E.add(f"sphere({P(0.12)}) | scale(0.6,1,{1.6 if cara=='grita' else 1.1})", (0.45, 0.08, 0.1), lx=P(0.58), lz=P(3.1), **A)
    else:
        rot = {"feliz": 0, "triste": 180, "malo": 0, "enojado": 180}.get(cara, 0)
        w = 0.32 if cara in ("feliz", "malo") else 0.2
        E.add(f"box({P(0.05)},{P(w)},{P(0.07)})", (0.45, 0.1, 0.12), lx=P(0.6), lz=P(3.08), **A)
        if cara in ("feliz", "malo"):
            for sy in (1, -1): E.add(f"box({P(0.05)},{P(0.08)},{P(0.07)})", (0.45, 0.1, 0.12), lx=P(0.58), ly=sy * P(0.18), lz=P(3.14), **A)
        if cara in ("triste", "enojado"):
            for sy in (1, -1): E.add(f"box({P(0.05)},{P(0.08)},{P(0.07)})", (0.45, 0.1, 0.12), lx=P(0.58), ly=sy * P(0.14), lz=P(3.02), **A)
    if bigote: E.add(f"box({P(0.08)},{P(0.42)},{P(0.1)})", pe, lx=P(0.62), lz=P(3.17), **A)
    pose = {"abajo": (0, 12), "arriba": (0, 160), "frente": (-90, 0), "carga": (-75, 10), "apunta": (-90, 0), "jarra": (0, 40)}
    for i, sy in enumerate((1, -1)):
        ry, rx = pose.get(brazos if not (brazos == "apunta" and sy == -1) else "abajo", (0, 12))
        if paso is not None and brazos == "abajo": ry = -20 * math.sin(paso + i * math.pi)
        E.add(f"cyl({P(0.12)},{P(1.1)})", (0.96, 0.96, 0.97) if bata else ropa, pre=f" | move(0,0,{-P(0.55):.3f}) | rot({sy*rx},{ry},0)", ly=sy * P(0.6), lz=P(2.65), **A)

def monstruo(E, x, y, z=0, s=1.0, t=0.0, ang=0):
    P = lambda v: v * s; A = dict(x=x, y=y, z=z, ang=ang); col = (0.12, 0.1, 0.16)
    E.add(f"sphere({P(1.5)}) | scale(1,1,{0.9+0.05*math.sin(t*6):.3f})", col, lz=P(1.5), **A)
    for i in range(10):
        a = i * 36; E.add(f"cone({P(0.35)},{P(0.02)},{P(1.0)}) | rot(0,{-70},0) | rot(0,0,{a})", col, lz=P(1.6 + 0.4 * (i % 2)), **A)
    for sy in (1, -1):
        E.add(f"sphere({P(0.32)}) | scale(0.5,1,0.7)", (1, 0.85, 0.1), emis=(1, 0.8, 0.1), lx=P(1.25), ly=sy * P(0.55), lz=P(2.0), **A)
    for i in range(6):
        E.add(f"cone({P(0.12)},{P(0.01)},{P(0.35)}) | rot(180,0,0)", (0.95, 0.95, 0.9), lx=P(1.35), ly=P(-0.6 + i * 0.24), lz=P(1.35), **A)

# ---------------- objetos ----------------
def objeto(E, k, x, y, z=0, s=1.0, ang=0, t=0.0, col=None):
    A = dict(x=x, y=y, z=z, ang=ang); P = lambda v: v * s
    if k == "caja":
        E.add(f"box({P(2.2)},{P(1.8)},{P(1.4)}) | cut(box({P(1.9)},{P(1.5)},{P(1.4)}) | move(0,0,{P(0.25)}))", (0.72, 0.52, 0.3), lz=P(0.7), **A)
        E.add(f"box({P(1.1)},{P(1.8)},{P(0.08)}) | rot(0,-60,0)", (0.66, 0.46, 0.26), lx=-P(1.35), lz=P(1.75), **A)
    elif k == "carro":
        c = col or (0.75, 0.15, 0.15)
        E.add(f"box({P(3.4)},{P(1.7)},{P(0.9)})", c, lz=P(0.8), **A); E.add(f"box({P(1.9)},{P(1.6)},{P(0.75)})", (0.6, 0.78, 0.92), lx=-P(0.2), lz=P(1.6), **A)
        for dx, dy in ((1.15, 0.86), (-1.15, 0.86), (1.15, -0.86), (-1.15, -0.86)): E.add(f"cyl({P(0.4)},{P(0.3)},axis=y)", K, lx=P(dx), ly=P(dy), lz=P(0.4), **A)
    elif k == "trailer":
        c = col or (0.15, 0.35, 0.7)
        E.add(f"box({P(2.2)},{P(2.2)},{P(2.4)})", c, lx=P(3.2), lz=P(1.8), **A); E.add(f"box({P(0.1)},{P(1.8)},{P(1.0)})", (0.6, 0.78, 0.92), lx=P(4.3), lz=P(2.4), **A)
        E.add(f"box({P(6.0)},{P(2.3)},{P(2.8)})", (0.92, 0.92, 0.94), lx=-P(1.2), lz=P(2.1), **A)
        for dx in (3.4, 1.0, -2.6):
            for dy in (1.1, -1.1): E.add(f"cyl({P(0.55)},{P(0.35)},axis=y)", K, lx=P(dx), ly=P(dy), lz=P(0.55), **A)
        for dy in (0.7, -0.7): E.add(f"sphere({P(0.22)})", (1, 0.95, 0.7), emis=(1, 0.95, 0.6), lx=P(4.32), ly=P(dy), lz=P(1.0), **A)
    elif k == "ambulancia":
        E.add(f"box({P(4.0)},{P(2.0)},{P(2.2)})", (0.97, 0.97, 0.97), lz=P(1.5), **A); E.add(f"box({P(4.02)},{P(2.02)},{P(0.3)})", (0.85, 0.1, 0.1), lz=P(1.5), **A)
        E.add(f"box({P(0.5)},{P(0.8)},{P(0.3)})", (1, 0.1, 0.1) if math.sin(t * 12) > 0 else (0.2, 0.3, 1), emis=(1, 0.2, 0.2) if math.sin(t * 12) > 0 else (0.2, 0.3, 1), lz=P(2.75), **A)
        for dx, dy in ((1.3, 0.95), (-1.3, 0.95), (1.3, -0.95), (-1.3, -0.95)): E.add(f"cyl({P(0.45)},{P(0.3)},axis=y)", K, lx=P(dx), ly=P(dy), lz=P(0.45), **A)
    elif k == "paraguas":
        E.add(f"cone({P(2.0)},{P(0.05)},{P(0.8)})", col or (0.9, 0.15, 0.2), lz=0, **A); E.add(f"cyl({P(0.06)},{P(2.4)})", (0.2, 0.2, 0.2), lz=-P(1.1), **A)
    elif k == "boleto":
        E.add(f"box({P(1.2)},{P(0.7)},{P(0.04)}) | rot(0,-25,0)", (1, 0.85, 0.2), **A); E.add(f"box({P(0.9)},{P(0.12)},{P(0.05)}) | rot(0,-25,0)", (0.85, 0.15, 0.15), lz=P(0.05), **A)
    elif k == "hueso":
        E.add(f"cyl({P(0.12)},{P(1.0)},axis=x)", (0.97, 0.95, 0.88), **A)
        for dx in (0.5, -0.5):
            for dy in (0.13, -0.13): E.add(f"sphere({P(0.17)})", (0.97, 0.95, 0.88), lx=P(dx), ly=P(dy), **A)
    elif k == "plato":
        E.add(f"cyl({P(0.7)},{P(0.2)})", col or (0.3, 0.55, 0.9), lz=P(0.1), **A)
        for i in range(5): E.add(f"sphere({P(0.18)})", (0.55, 0.35, 0.2), lx=P(0.3 * math.cos(i * 1.3)), ly=P(0.3 * math.sin(i * 1.3)), lz=P(0.25), **A)
    elif k == "calzon":
        E.add(f"box({P(0.8)},{P(0.08)},{P(0.45)})", (0.97, 0.97, 0.97), **A)
        for i in (-1, 0, 1): E.add(f"sphere({P(0.08)})", (0.95, 0.4, 0.6), lx=P(i * 0.25), ly=-P(0.05), **A)
    elif k == "compu":
        E.add(f"box({P(1.4)},{P(1.0)},{P(0.08)})", (0.25, 0.25, 0.3), lz=P(0.04), **A)
        E.add(f"box({P(0.08)},{P(1.0)},{P(0.8)}) | rot(0,-12,0)", (0.25, 0.25, 0.3), lx=-P(0.7), lz=P(0.45), **A)
        E.add(f"box({P(0.02)},{P(0.9)},{P(0.68)}) | rot(0,-12,0)", (0.5, 0.75, 1), emis=(0.4, 0.7, 1), lx=-P(0.65), lz=P(0.46), **A)
    elif k == "jaula":
        E.add(f"box({P(2.4)},{P(1.8)},{P(0.1)})", (0.4, 0.4, 0.42), lz=P(0.05), **A); E.add(f"box({P(2.4)},{P(1.8)},{P(0.1)})", (0.4, 0.4, 0.42), lz=P(1.8), **A)
        for i in range(7):
            for sy in (0.9, -0.9): E.add(f"cyl({P(0.04)},{P(1.75)})", (0.45, 0.45, 0.48), lx=P(-1.2 + i * 0.4), ly=P(sy), lz=P(0.92), **A)
    elif k == "arbol":
        E.add(f"cyl({P(0.3)},{P(2.0)})", (0.45, 0.3, 0.18), lz=P(1.0), **A); E.add(f"sphere({P(1.3)})", col or (0.25, 0.6, 0.3), lz=P(2.7), **A)
    elif k == "pino":
        E.add(f"cyl({P(0.25)},{P(1.2)})", (0.45, 0.3, 0.18), lz=P(0.6), **A); E.add(f"cone({P(1.2)},{P(0.02)},{P(3.0)})", col or (0.15, 0.45, 0.25), lz=P(2.6), **A)
    elif k == "faros":
        r = 0.5 + 0.1 * math.sin(t * 8)
        for dy in (1.0, -1.0): E.add(f"sphere({P(r)})", (1, 0.97, 0.8), emis=(1, 0.95, 0.7), ly=P(dy), **A)
    elif k == "tina":
        E.add(f"box({P(3.0)},{P(1.8)},{P(1.2)}) | cut(box({P(2.7)},{P(1.5)},{P(1.2)}) | move(0,0,{P(0.2)}))", (0.97, 0.97, 0.99), lz=P(0.6), **A)
        for i in range(6): E.add(f"sphere({P(0.3)})", (0.85, 0.92, 1), lx=P(-1 + i * 0.4), ly=P(0.3 * math.sin(i)), lz=P(1.25), **A)
    elif k == "cama":
        E.add(f"box({P(3.0)},{P(2.2)},{P(0.7)})", (0.55, 0.38, 0.25), lz=P(0.35), **A)
        E.add(f"box({P(2.9)},{P(2.1)},{P(0.3)})", col or (0.4, 0.6, 0.9), lz=P(0.85), **A)
        E.add(f"sphere({P(0.5)}) | scale(0.6,1.4,0.4)", (0.97, 0.97, 0.97), lx=-P(1.1), lz=P(1.1), **A)
    elif k == "cojin":
        E.add(f"sphere({P(1.6)}) | scale(1.3,1,0.22)", col or (0.4, 0.6, 0.9), lz=P(0.3), **A)
    elif k == "casa":
        E.add(f"box({P(4.0)},{P(3.4)},{P(3.0)})", col or (0.95, 0.85, 0.6), lz=P(1.5), **A)
        E.add(f"box({P(3.0)},{P(3.6)},{P(3.0)}) | rot(0,45,0) | scale(1,1,0.6)", (0.7, 0.25, 0.2), lz=P(3.0), **A)
        E.add(f"box({P(0.1)},{P(1.0)},{P(1.8)})", (0.45, 0.28, 0.15), lx=P(2.0), lz=P(0.9), **A)
        for dy in (1.1, -1.1): E.add(f"box({P(0.1)},{P(0.8)},{P(0.8)})", (1, 0.9, 0.5), emis=(1, 0.85, 0.4), lx=P(2.0), ly=P(dy), lz=P(1.9), **A)
    elif k == "cabana":
        E.add(f"box({P(4.0)},{P(3.4)},{P(2.6)})", (0.5, 0.33, 0.2), lz=P(1.3), **A)
        E.add(f"box({P(3.0)},{P(3.6)},{P(3.0)}) | rot(0,45,0) | scale(1,1,0.55)", (0.3, 0.2, 0.12), lz=P(2.6), **A)
        E.add(f"box({P(0.1)},{P(1.0)},{P(1.8)})", (0.1, 0.07, 0.05), lx=P(2.0), lz=P(0.9), **A)
    elif k == "reja":
        for i in range(9): E.add(f"box({P(0.15)},{P(0.15)},{P(1.6)})", (0.95, 0.95, 0.95), ly=P(-4 + i), lz=P(0.8), **A)
        E.add(f"box({P(0.1)},{P(8.2)},{P(0.15)})", (0.95, 0.95, 0.95), lz=P(1.2), **A)
    elif k == "mesa":
        E.add(f"box({P(2.4)},{P(1.5)},{P(0.12)})", col or (0.6, 0.4, 0.25), lz=P(1.5), **A)
        for dx, dy in ((1, 0.6), (-1, 0.6), (1, -0.6), (-1, -0.6)): E.add(f"cyl({P(0.08)},{P(1.5)})", oscuro(col or (0.6, 0.4, 0.25)), lx=P(dx), ly=P(dy), lz=P(0.75), **A)
    elif k == "moto":
        c = col or (0.85, 0.1, 0.1)
        for dx in (0.9, -0.9): E.add(f"cyl({P(0.45)},{P(0.22)},axis=y)", K, lx=P(dx), lz=P(0.45), **A)
        E.add(f"box({P(1.6)},{P(0.45)},{P(0.5)})", c, lz=P(0.85), **A); E.add(f"box({P(0.8)},{P(0.5)},{P(0.18)})", K, lx=-P(0.3), lz=P(1.15), **A)
        E.add(f"cyl({P(0.05)},{P(0.9)},axis=y)", (0.7, 0.7, 0.72), lx=P(0.85), lz=P(1.35), **A)
        E.add(f"sphere({P(0.15)})", (1, 0.95, 0.7), emis=(1, 0.95, 0.6), lx=P(1.0), lz=P(1.05), **A)
    elif k == "fuego":
        for i in range(5):
            h = 1.2 + 0.35 * math.sin(t * 13 + i * 1.7)
            E.add(f"cone({P(0.45)},{P(0.02)},{P(h)})", (1, 0.45 + 0.1 * (i % 2), 0.05), emis=(1, 0.4, 0.05), lx=P(0.5 * math.cos(i * 1.3)), ly=P(0.5 * math.sin(i * 1.3)), lz=P(h / 2), **A)
        E.add(f"cone({P(0.3)},{P(0.02)},{P(0.9)})", (1, 0.9, 0.2), emis=(1, 0.85, 0.2), lz=P(0.45), **A)
    elif k == "pelota":
        E.add(f"sphere({P(0.35)})", col or (0.9, 0.1, 0.1), lz=P(0.35), **A)
    elif k == "foco":
        E.add(f"sphere({P(0.3)})", (1, 0.95, 0.7), emis=(1, 0.9, 0.6), lz=P(0.3), **A)

# ---------------- lugares ----------------
DET = os.environ.get("ESCENARIOS", "/home/claude/barrio")
def lugar(E, nombre, noche=False, cam="iso", t=0.0):
    """Devuelve (color de fondo arriba, color de fondo abajo)."""
    if DET not in sys.path: sys.path.insert(0, DET)
    if nombre in ("sala", "sala2"):
        import cuartos; cuartos.sala(E, t, gente=False, alt=(nombre == "sala2"))
        return ((0.12, 0.12, 0.25), (0.22, 0.2, 0.3)) if noche else ((0.98, 0.9, 0.78), (0.95, 0.8, 0.65))
    if nombre == "cocina":
        import cocina; cocina.cocina(E, t, gente=False)
        return ((0.12, 0.12, 0.25), (0.22, 0.2, 0.3)) if noche else ((0.98, 0.9, 0.78), (0.95, 0.8, 0.65))
    if nombre == "bano":
        import cuartos; cuartos.bano(E, t, gente=False); return ((0.85, 0.95, 1), (0.7, 0.85, 0.95))
    if nombre == "recamara":
        import cuartos; cuartos.recamara(E, t, gente=False)
        return ((0.05, 0.06, 0.14), (0.1, 0.12, 0.22)) if noche else ((0.85, 0.88, 1), (0.75, 0.75, 0.95))
    if nombre == "calle":
        import barrio; barrio.barrio(E, t, gente=False)
        return ((0.06, 0.08, 0.18), (0.15, 0.18, 0.3)) if noche else ((0.45, 0.7, 0.98), (0.9, 0.95, 1.0))
    if nombre == "fachada":
        import barrio; barrio.fachada(E, t, noche)
        return ((0.06, 0.08, 0.18), (0.15, 0.18, 0.3)) if noche else ((0.45, 0.7, 0.98), (0.9, 0.95, 1.0))
    ven = (0.95, 0.85, 0.45) if noche else (0.65, 0.82, 0.95)
    vem = (1, 0.85, 0.4) if noche else None
    def piso(c, w=11, d=8): E.add(f"box({w},{d},0.2)", c, lz=-0.1)
    def pared(c, w=11, d=8, h=6): E.add(f"box({w},0.3,{h})", c, y=d / 2, lz=h / 2); E.add(f"box(0.3,{d},{h})", oscuro(c, 0.9), x=-w / 2, lz=h / 2)
    def ventana(x, y, z=3.2, w=1.6):
        E.add(f"box({w},0.1,{w})", ven, x=x, y=y - 0.17, lz=z, emis=vem)
    if nombre == "calle":
        piso((0.3, 0.32, 0.36)); E.add("box(11,1.4,0.3)", (0.6, 0.6, 0.62), y=3.2, lz=0.15)
        E.add("box(11,0.3,6)", (0.55, 0.42, 0.45), y=4.1, lz=3)
        for i in range(4): ventana(-3.9 + i * 2.6, 4.1)
        E.add("cyl(0.1,5)", (0.25, 0.25, 0.28), x=4.5, y=2.7, lz=2.5); E.add("sphere(0.3)", (1, 0.95, 0.7), emis=(1, 0.9, 0.6) if noche else None, x=4.5, y=2.7, lz=5.1)
        for i in range(5): E.add("box(1.2,0.2,0.03)", (0.95, 0.85, 0.3), x=-4 + i * 2.2, y=-1.5, lz=0.01)
        return ((0.08, 0.1, 0.2), (0.15, 0.18, 0.3)) if noche else ((0.55, 0.75, 0.95), (0.85, 0.92, 1))
    if nombre == "carretera":
        piso((0.35, 0.65, 0.35), 12, 9); E.add("box(12,3.4,0.22)", (0.25, 0.26, 0.3), lz=-0.08)
        for i in range(5): E.add("box(1.4,0.18,0.03)", (0.98, 0.98, 0.98), x=-5 + i * 2.5, lz=0.05)
        for i in range(4): objeto(E, "pino", -4.5 + i * 3, 3.5, s=0.9)
        return ((0.08, 0.1, 0.2), (0.18, 0.2, 0.32)) if noche else ((0.5, 0.72, 0.95), (0.95, 0.85, 0.7))
    if nombre in ("sala", "sala2"):
        c = (0.96, 0.86, 0.7) if nombre == "sala" else (0.78, 0.86, 0.72)
        piso((0.62, 0.45, 0.3)); pared(c)
        E.add("box(3.6,1.4,1.0)", (0.75, 0.25, 0.3) if nombre == "sala" else (0.35, 0.45, 0.6), x=-1.5, y=3.0, lz=0.5)
        E.add("box(3.6,0.5,1.4)", (0.75, 0.25, 0.3) if nombre == "sala" else (0.35, 0.45, 0.6), x=-1.5, y=3.6, lz=1.2)
        ventana(2.5, 4.0); E.add("box(2.2,0.2,0.1)", (0.5, 0.3, 0.2), x=2.5, y=3.8, lz=4.1)
        E.add("cyl(0.08,3.2)", (0.3, 0.3, 0.3), x=4.6, y=3.4, lz=1.6); E.add("cone(0.6,0.3,0.6)", (0.98, 0.9, 0.7), emis=(1, 0.9, 0.6) if noche else None, x=4.6, y=3.4, lz=3.3)
        return ((0.25, 0.2, 0.3), (0.35, 0.28, 0.35)) if noche else ((0.98, 0.9, 0.78), (1, 0.96, 0.88))
    if nombre == "cocina":
        piso((0.9, 0.9, 0.92)); pared((0.7, 0.88, 0.85))
        E.add("box(6,1.3,1.8)", (0.95, 0.95, 0.97), x=-1, y=3.3, lz=0.9); E.add("box(6,1.4,0.15)", (0.4, 0.4, 0.45), x=-1, y=3.3, lz=1.85)
        E.add("box(1.6,1.4,3.8)", (0.9, 0.9, 0.95), x=3.8, y=3.2, lz=1.9); ventana(-1, 4.0, 3.6)
        return ((0.1, 0.12, 0.2), (0.2, 0.22, 0.3)) if noche else ((0.85, 0.95, 0.95), (0.95, 1, 1))
    if nombre == "recamara":
        piso((0.55, 0.45, 0.6)); pared((0.6, 0.65, 0.95) if not noche else (0.25, 0.28, 0.45))
        objeto(E, "cama", -2.5, 1.8, s=1.0, col=(0.95, 0.5, 0.5)); ventana(2.5, 4.0)
        if noche: E.add("sphere(0.4)", (1, 1, 0.85), emis=(1, 1, 0.8), x=2.5, y=3.85, lz=3.4)
        return ((0.05, 0.06, 0.14), (0.1, 0.12, 0.22)) if noche else ((0.85, 0.88, 1), (0.95, 0.96, 1))
    if nombre == "patio":
        piso((0.4, 0.7, 0.35)); objeto(E, "reja", 0, 0, ang=90, x=0) if False else None
        for i in range(12): E.add("box(0.15,0.15,1.6)", (0.95, 0.95, 0.95), x=-5.4 + i, y=3.8, lz=0.8)
        E.add("box(11,0.1,0.15)", (0.95, 0.95, 0.95), y=3.8, lz=1.2); objeto(E, "arbol", -4, 2.5); objeto(E, "arbol", 4, 2.8, col=(0.3, 0.65, 0.3))
        return ((0.06, 0.08, 0.18), (0.12, 0.16, 0.28)) if noche else ((0.55, 0.8, 1), (0.85, 0.95, 1))
    if nombre == "vet":
        piso((0.85, 0.9, 0.9)); pared((0.8, 0.95, 0.92))
        objeto(E, "mesa", 0.5, 1.5, col=(0.75, 0.78, 0.82)); E.add("box(2,1.0,3.2)", (0.97, 0.97, 0.97), x=-3.5, y=3.3, lz=1.6)
        E.add("box(0.6,0.12,0.6)", (0.85, 0.15, 0.15), x=2.5, y=3.82, lz=4.0); E.add("box(0.2,0.13,0.6)", (0.97, 0.97, 0.97), x=2.5, y=3.8, lz=4.0); E.add("box(0.6,0.13,0.2)", (0.97, 0.97, 0.97), x=2.5, y=3.8, lz=4.0)
        return ((0.8, 0.95, 0.95), (0.95, 1, 1))
    if nombre == "oficina":
        piso((0.5, 0.52, 0.58)); pared((0.88, 0.88, 0.92))
        objeto(E, "mesa", 0, 1.8, col=(0.35, 0.3, 0.28)); objeto(E, "compu", 0.3, 1.8, z=1.56, ang=180)
        E.add("cyl(0.4,0.8)", (0.6, 0.4, 0.3), x=-4, y=3.2, lz=0.4); E.add("sphere(0.8)", (0.25, 0.6, 0.3), x=-4, y=3.2, lz=1.5)
        ventana(3, 4.0); return ((0.75, 0.8, 0.9), (0.9, 0.92, 0.96))
    if nombre == "banco":
        piso((0.9, 0.88, 0.82)); pared((0.75, 0.8, 0.7))
        E.add("box(7,1.2,1.6)", (0.5, 0.35, 0.25), y=2.6, lz=0.8); E.add("box(7,0.1,1.4)", (0.7, 0.85, 0.95), y=2.6, lz=2.3)
        for i in range(3): E.add("cyl(0.35,5.5)", (0.95, 0.93, 0.88), x=-4.6 + i * 4.6, y=3.6, lz=2.75)
        return ((0.9, 0.88, 0.75), (0.98, 0.96, 0.88))
    if nombre == "bosque":
        piso((0.3, 0.5, 0.25), 12, 9)
        for i, (px, py) in enumerate(((-4.5, 3), (-2, 3.6), (1, 3.2), (3.8, 3.7), (-5, -1.5), (5, 0.5), (4.6, -3))): objeto(E, "pino", px, py, s=0.9 + 0.15 * (i % 3))
        return ((0.05, 0.08, 0.12), (0.12, 0.18, 0.2)) if noche else ((0.6, 0.8, 0.7), (0.8, 0.9, 0.8))
    if nombre == "cabana":
        piso((0.3, 0.45, 0.25), 12, 9); objeto(E, "cabana", 0, 2.2)
        for px, py in ((-4.5, 3), (4.5, 3.4), (-5, -2), (5, -1)): objeto(E, "pino", px, py)
        return ((0.12, 0.12, 0.2), (0.25, 0.25, 0.3))
    if nombre == "interior":
        piso((0.35, 0.25, 0.18)); pared((0.4, 0.28, 0.2))
        objeto(E, "mesa", -2.5, 2.5, col=(0.35, 0.25, 0.15)); E.add("sphere(0.25)", (1, 0.8, 0.4), emis=(1, 0.7, 0.3), x=-2.5, y=2.5, lz=1.85)
        return ((0.05, 0.04, 0.05), (0.12, 0.09, 0.08))
    if nombre == "fachada":
        piso((0.4, 0.68, 0.35)); objeto(E, "casa", 0, 2.0, col=(0.95, 0.85, 0.6) if not noche else (0.6, 0.55, 0.45))
        E.add("box(4,1.4,0.05)", (0.75, 0.72, 0.7), x=3.5, lz=0.03)
        return ((0.06, 0.08, 0.18), (0.12, 0.16, 0.28)) if noche else ((0.55, 0.8, 1), (0.85, 0.95, 1))
    if nombre == "hospital":
        piso((0.8, 0.82, 0.85)); E.add("box(11,0.3,7)", (0.95, 0.95, 0.97), y=4, lz=3.5)
        for i in range(4): ventana(-3.9 + i * 2.6, 4.0, 4.5)
        E.add("box(1.6,0.12,1.6)", (0.85, 0.15, 0.15), x=0, y=3.82, lz=6.0); E.add("box(0.5,0.13,1.3)", (0.97, 0.97, 0.97), y=3.8, lz=6.0); E.add("box(1.3,0.13,0.5)", (0.97, 0.97, 0.97), y=3.8, lz=6.0)
        return ((0.6, 0.78, 0.95), (0.88, 0.94, 1))
    if nombre == "bano":
        piso((0.85, 0.92, 0.98)); pared((0.75, 0.88, 0.95)); objeto(E, "tina", -1, 2.2)
        return ((0.85, 0.95, 1), (0.95, 0.98, 1))
    raise ValueError(nombre)

# ---------------- render de una toma ----------------
def escena3d(spec, q, lt):
    """spec: lugar, noche, cam ('iso'|'front'|'cerca'|'medio'), a: lista de actores."""
    E = Esc(); cam = spec.get("cam", "iso")
    pos = []
    if cam in ("cerca", "medio"):
        fondo = lugar(Esc(), spec["lugar"], spec.get("noche", False))
        fc = spec.get("piso", (0.5, 0.5, 0.5))
        if cam == "medio": E.add("box(7,5,0.15)", fc, lz=-0.08)
    else:
        fondo = lugar(E, spec["lugar"], spec.get("noche", False), t=lt)
    for it in spec.get("a", []):
        k, x, y = it[0], it[1], it[2]; kw = dict(it[3]) if len(it) > 3 else {}
        dx, dy, dz = kw.pop("dx", 0), kw.pop("dy", 0), kw.pop("dz", 0)
        x += dx * q; y += dy * q; z = kw.pop("z", 0) + dz * q
        if kw.pop("brinco", 0): z += abs(math.sin(lt * 9)) * kw.get("s", 0.6) * 0.8
        if kw.pop("tiembla", 0): x += 0.05 * math.sin(lt * 50)
        if kw.pop("camina", 0): kw["paso"] = lt * 11
        if k in ("perro", "persona", "monstruo") or not pos: pos.append((x, y, z + (1.6 if k == "persona" else 0.9) * kw.get("s", 1.0 if k != "perro" else 0.6)))
        if k == "perro":
            if kw.pop("mueve", 1): kw.setdefault("cola", lt * 14)
            perro(E, x, y, z, **kw)
        elif k == "persona": persona(E, x, y, z, **kw)
        elif k == "monstruo": monstruo(E, x, y, z, t=lt, **kw)
        else: objeto(E, k, x, y, z, t=lt, **kw)
    view = spec.get("vista", "iso" if cam != "frente" else "front")
    return E.L, view, fondo, pos

_PROY = {}
def proyeccion(nombre, noche, tmp):
    key = (nombre, noche)
    if key in _PROY: return _PROY[key]
    E = Esc(); lugar(E, nombre, noche)
    pts = [(0, 0, 0), (4, 0, 0), (0, 4, 0), (0, 0, 4)]
    cols = [(1, 0, 1), (0, 1, 1), (1, 1, 0), (1, 0.5, 0)]
    for (px, py, pz), c in zip(pts, cols): E.L.append(f"mk{px}{py}{pz} = sphere(0.35) | move({px},{py},{pz + 0.5}) | mat('mk{px}{py}{pz}',color={c}, emissive={c}, emissive_strength=6.0)")
    open(tmp, "w").write("\n".join(E.L))
    subprocess.run([SC, "eval", "--scene", "--no-strict", "--render", tmp + ".png", "--view", "iso", "--size", "2048", tmp], capture_output=True, text=True)
    a = np.asarray(Image.open(tmp + ".png").convert("RGB")).astype(int); res = []
    for c in cols:
        tgt = np.array(c) * 255; d = np.abs(a - tgt).sum(2); ys, xs = np.nonzero(d < 90)
        if len(xs) < 5: ys, xs = np.unravel_index(np.argsort(d, None)[:40], d.shape)
        res.append((xs.mean(), ys.mean()))
    O = np.array(res[0]); X = (np.array(res[1]) - O) / 4; Y = (np.array(res[2]) - O) / 4; Z = (np.array(res[3]) - O) / 4
    O = O - Z * 0.5; _PROY[key] = (O, X, Y, Z); return _PROY[key]

def render3d(code, view, out, tmp, size=1080):
    open(tmp, "w").write("\n".join(code))
    r = subprocess.run([SC, "eval", "--scene", "--no-strict", "--render", out, "--view", view, "--size", str(size), tmp], capture_output=True, text=True)
    if r.returncode not in (0, 3): raise SystemExit(r.stdout[-1500:] + r.stderr[-800:])
    a = np.asarray(Image.open(out).convert("RGB")).copy()
    bg = np.maximum(a[:, 2:6].astype(int).mean(1), a[:, -6:-2].astype(int).mean(1))[:, None, :]
    a[:int(40 * size / 1080), :int(160 * size / 1080)] = bg[:int(40 * size / 1080)].astype(np.uint8); d = np.abs(a.astype(int) - bg).sum(2)
    m = Image.fromarray(((d > 16) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))
    return Image.fromarray(a), m

def degradado(c1, c2):
    g = np.linspace(0, 1, H)[:, None, None]; a = (np.array(c1)[None, None] * (1 - g) + np.array(c2)[None, None] * g) * 255
    return Image.fromarray(np.repeat(a, W, 1).astype(np.uint8))

def cartel(img, txt, q, col=(255, 255, 255), fg=(215, 40, 40)):
    d = ImageDraw.Draw(img); sc = min(1, 0.3 + q * 4) * (1 + 0.15 * math.sin(min(1, q * 4) * math.pi))
    fs = 110
    while fs > 40 and d.textlength(txt, font=ImageFont.truetype(FUENTE, fs)) > 860: fs -= 6
    f = ImageFont.truetype(FUENTE, max(8, int(fs * sc))); w = d.textlength(txt, font=f) / 2 + 50 * sc; cy = 1180
    d.rounded_rectangle([W / 2 - w, cy - 90 * sc, W / 2 + w, cy + 90 * sc], int(30 * sc), fill=col, outline=(20, 20, 25), width=max(2, int(10 * sc)))
    d.text((W / 2, cy), txt, font=f, fill=fg, anchor="mm")

def fx2d(img, fx, lt, k):
    d = ImageDraw.Draw(img)
    if "lluvia" in fx:
        for j in range(90):
            rx = (j * 173 + 40) % W; ry = (j * 311 + lt * 2600) % (H + 200) - 100
            d.line([(rx, ry), (rx - 16, ry + 70)], fill=(200, 215, 240), width=4)
    if "rayas" in fx:
        for j in range(26):
            a = j / 26 * 2 * math.pi + k; r0 = 560 + 60 * math.sin(lt * 20 + j)
            d.line([(W / 2 + math.cos(a) * r0, 1100 + math.sin(a) * r0 * 1.2), (W / 2 + math.cos(a) * 900, 1100 + math.sin(a) * 1100)], fill=(255, 255, 255), width=6)
    if "corazones" in fx:
        for j in range(7): toon.corazon(d, 120 + j * 140, 1650 - ((lt * 260 + j * 170) % 900), 30 + 8 * (j % 3))
    if "chispas" in fx: toon.chispas(d, lt, 12, (255, 235, 120))
    if "nocturna" in fx:
        a = np.asarray(img).astype(np.float32); g = a.mean(2, keepdims=True)
        a = np.concatenate([g * 0.35, g * 1.15, g * 0.4], 2); img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)
        if int(lt * 2) % 2 == 0: d.ellipse([60, 560, 100, 600], fill=(230, 30, 30))
        d.text((120, 580), "REC 03:00 AM", font=ImageFont.truetype(FUENTE, 46), fill=(240, 240, 240), anchor="lm")
    if "linterna" in fx:
        a = np.asarray(img).astype(np.float32); yy, xx = np.mgrid[0:H, 0:W]
        cx, cy = W / 2 + 120 * math.sin(lt * 2), 1150 + 60 * math.cos(lt * 3)
        m = np.clip(1.25 - np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / 420, 0.08, 1)[..., None]
        img = Image.fromarray((a * m).astype(np.uint8))
    if "rojo" in fx: img = Image.blend(img, Image.new("RGB", (W, H), (255, 60, 60)), 0.25)
    return img

def cargar(ruta):
    sp = importlib.util.spec_from_file_location("hist3d", ruta); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

def render(h, out, prev=False, tag="a"):
    from kokoro_onnx import Kokoro
    KK = os.path.expanduser("~/kokoro"); kk = Kokoro(f"{KK}/kokoro.onnx", f"{KK}/voices.bin")
    SR = 24000; pista, segs, t0 = [], [], 0.0; clips = []
    for it in h["tomas"]:
        txt, q = it[0], it[1]
        if txt:
            a, SR = kk.create(txt, voice=toon.VOCES[q], speed=h.get("vel", 1.12), lang="es"); a = np.asarray(a, np.float32)
        else: a = np.zeros(1, np.float32)
        clips.append(a)
    bases = [max(len(a) / SR + 0.1, it[2].get("dur", 1.0)) for a, it in zip(clips, h["tomas"])]
    extra = max(0.0, min(0.7, (h.get("meta", 25.0) - sum(bases)) / len(bases)))
    for a, b in zip(clips, bases):
        dur = b + extra; segs.append((t0, dur)); t0 += dur
        pista.append(np.concatenate([a, np.zeros(int(dur * SR) - len(a), np.float32)]))
    voz = np.concatenate(pista); n = len(voz); rng = np.random.default_rng(3); mix = voz.copy()
    for (s0, du), it in zip(segs, h["tomas"]):
        i = int(s0 * SR); m = min(int(0.09 * SR), n - i)
        mix[i:i + m] += 0.16 * rng.normal(0, 1, m).astype(np.float32) * np.exp(-np.arange(m) / SR * 45)
        if "lluvia" in it[2].get("fx", ()):
            j = min(int(du * SR), n - i); mix[i:i + j] += np.convolve(rng.normal(0, 1, j), np.ones(6) / 6, "same").astype(np.float32) * 0.04
    s0 = segs[-1][0]; i = int(s0 * SR); x = np.arange(min(int(1.2 * SR), n - i)) / SR
    mix[i:i + len(x)] += 0.08 * np.sin(2 * np.pi * 523 * x) * np.exp(-x * 2.5)
    wav = f"audio_{tag}.wav"; sf.write(wav, mix / max(1e-6, np.abs(mix).max()) * 0.9, SR)
    if prev:
        hojas = []
        for k, ((s0, du), it) in enumerate(zip(segs, h["tomas"])):
            hojas.append(cuadro(h, it, 0.6, du * 0.6, k, tag).resize((270, 480)))
        c = Image.new("RGB", (270 * len(hojas), 480))
        for k, im in enumerate(hojas): c.paste(im, (270 * k, 0))
        c.save(out); return t0
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", out], stdin=subprocess.PIPE)
    last = None; lastk = -1
    for f in range(int(t0 * FPS)):
        tt = f / FPS; k = max(j for j, (s0, _) in enumerate(segs) if s0 <= tt + 1e-9); lt = tt - segs[k][0]
        q = min(1, lt / segs[k][1])
        if f % (FPS // RF) == 0 or last is None or k != lastk:
            b = base(h, h["tomas"][k], q, lt, k, tag); last = True; lastk = k
        fr = componer(h, h["tomas"][k], b, q, lt, k)
        if lt < 0.07: fr = Image.blend(fr, Image.new("RGB", (W, H), (255, 255, 255)), 0.35)
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait(); return t0

GRANDE = ("sala", "sala2", "cocina", "bano", "recamara", "calle", "fachada", "carretera", "patio", "vet", "oficina", "banco", "bosque", "cabana", "interior", "hospital")
def base(h, it, q, lt, k, tag):
    spec = it[2]; cam = spec.get("cam", "iso")
    code, view, fondo, pos = escena3d(spec, q, lt)
    if cam == "iso" and spec["lugar"] in GRANDE:
        img, mask = render3d(code, "iso", f"f_{tag}.png", f"t_{tag}.sculta", 2048)
        S = img.size[0]; bg = degradado(*fondo).resize((S, S)); bg.paste(img, (0, 0), mask)
        O, X, Y, Z = proyeccion(spec["lugar"], spec.get("noche", False), f"p_{tag}.sculta")
        if pos: fx_, fy_ = np.mean([O + X * p[0] + Y * p[1] + Z * p[2] for p in pos], 0)
        else: fx_, fy_ = O + Z * 1.0
        return dict(tipo="grande", img=bg, foco=(fx_, fy_), fondo=fondo)
    img, mask = render3d(code, view, f"f_{tag}.png", f"t_{tag}.sculta")
    return dict(tipo="chico", img=img, mask=mask, fondo=fondo)

def componer(h, it, b, q, lt, k):
    spec = it[2]; sh = spec.get("sacude", 0)
    off = (int(sh * 14 * math.sin(lt * 60)), int(sh * 10 * math.cos(lt * 47)))
    if b["tipo"] == "grande":
        img = b["img"]; S = img.size[0]; zoom = {"calle": 0.22, "fachada": 0.42}.get(spec["lugar"], 0.56)
        cw = S * zoom * (1.06 - 0.12 * q) / (1 + spec.get("empuje", 0.0) * q); ch = cw * H / W
        fx_, fy_ = b["foco"]; cx = fx_ + off[0] * cw / W; cy = fy_ - ch * 0.08 + off[1] * cw / W
        cx = min(max(cx, cw / 2), S - cw / 2); cy = min(max(cy, ch / 2), S - ch / 2) if ch < S else S / 2
        fr = img.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((W, H), Image.BILINEAR)
        if spec.get("noche") and spec["lugar"] in ("sala", "sala2", "cocina", "recamara", "bano"):
            fr = Image.blend(fr, Image.new("RGB", (W, H), (10, 15, 45)), 0.45)
    else:
        fr = degradado(*b["fondo"]); img, mask = b["img"], b["mask"]
        cam = spec.get("cam", "iso"); zd = {"cerca": 1.55, "medio": 1.15}.get(cam, 1.3)
        zm = spec.get("zoom", zd) * (1 + spec.get("empuje", 0.0) * q) * (1 + 0.06 * q)
        sz = int(1080 * zm); img = img.resize((sz, sz)); mask = mask.resize((sz, sz))
        y0 = 470 if cam == "cerca" else 560 + (1080 - sz) // 2
        fr.paste(img, ((W - sz) // 2 + off[0], y0 + off[1]), mask)
    fr = fx2d(fr, spec.get("fx", ()), lt, k)
    if spec.get("txt"): cartel(fr, spec["txt"], q)
    d = ImageDraw.Draw(fr); toon.badge(d, h, it[3] if len(it) > 3 else (it[0] or "").upper())
    return fr

def cuadro(h, it, q, lt, k, tag):
    return componer(h, it, base(h, it, q, lt, k, tag), q, lt, k)

if __name__ == "__main__":
    mod = cargar(sys.argv[1]); slugs = sys.argv[2].split(","); prev = "--prev" in sys.argv
    os.makedirs("final_3d", exist_ok=True)
    for h in mod.HISTORIAS:
        if h["slug"] in slugs:
            out = f"final_3d/prev_{h['slug']}.jpg" if prev else f"final_3d/{h['slug']}.mp4"
            d = render(h, out, prev, tag=h["slug"]); print(h["slug"], round(d, 1), flush=True)
