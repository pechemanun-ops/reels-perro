import math, sys, subprocess, numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, "/home/claude/serie")
from toon3d import Esc, perro, persona, objeto, oscuro
SC = "/tmp/sc/node_modules/.bin/sculta"
ASF, ACE, PASTO = (0.28, 0.29, 0.33), (0.72, 0.72, 0.74), (0.42, 0.7, 0.36)

def casa(E, x, y, col, techo, ang=0, w=4.2, d=3.6, h=2.8):
    A = dict(x=x, y=y, ang=ang)
    E.add(f"box({w},{d},{h})", col, lz=h / 2, **A)
    E.add(f"box({w*0.75},{d+0.3},{w*0.75}) | rot(0,45,0) | scale(1,1,0.55)", techo, lz=h, **A)
    E.add(f"box(0.1,0.9,1.7)", (0.45, 0.28, 0.15), lx=w / 2, lz=0.85, **A)
    E.add("sphere(0.06)", (0.95, 0.8, 0.2), lx=w / 2 + 0.06, ly=0.3, lz=0.9, **A)
    for dy in (-1.15, 1.15):
        E.add("box(0.1,0.8,0.8)", (0.65, 0.85, 0.97), lx=w / 2, ly=dy, lz=1.7, **A)
        E.add("box(0.12,0.9,0.1)", (0.95, 0.95, 0.95), lx=w / 2, ly=dy, lz=1.7, **A)
        E.add("box(0.3,0.9,0.15)", (0.45, 0.3, 0.2), lx=w / 2 + 0.15, ly=dy, lz=1.2, **A)
        for k in range(3): E.add("sphere(0.1)", [(0.95, 0.3, 0.4), (1, 0.85, 0.2), (0.7, 0.4, 0.9)][k], lx=w / 2 + 0.2, ly=dy - 0.3 + k * 0.3, lz=1.35, **A)
    E.add(f"box(0.15,0.6,1.4)", oscuro(techo), lx=-w / 4, ly=d / 4, lz=h + 1.4, **A)
    E.add("box(1.6,0.9,0.05)", (0.8, 0.78, 0.75), lx=w / 2 + 0.8, lz=0.03, **A)

def cerca_jardin(E, x, y, largo, ang=0):
    n = int(largo / 0.5)
    for i in range(n): E.add("box(0.08,0.08,0.7)", (0.97, 0.97, 0.97), x=x, y=y, ang=ang, ly=-largo / 2 + i * 0.5, lz=0.35)
    E.add(f"box(0.06,{largo},0.08)", (0.97, 0.97, 0.97), x=x, y=y, ang=ang, lz=0.55)

def poste(E, x, y):
    E.add("cyl(0.08,3.6)", (0.2, 0.22, 0.25), x=x, y=y, lz=1.8)
    E.add("box(0.8,0.12,0.12)", (0.2, 0.22, 0.25), x=x + 0.35, y=y, lz=3.6)
    E.add("sphere(0.18)", (1, 0.95, 0.75), x=x + 0.7, y=y, lz=3.5, emis=(1, 0.9, 0.6))

def banca(E, x, y, ang=0):
    E.add("box(1.6,0.5,0.08)", (0.6, 0.38, 0.2), x=x, y=y, ang=ang, lz=0.5)
    E.add("box(1.6,0.08,0.45)", (0.6, 0.38, 0.2), x=x, y=y, ang=ang, ly=0.25, lz=0.8)
    for dx in (-0.65, 0.65): E.add("box(0.08,0.45,0.5)", (0.2, 0.2, 0.22), x=x, y=y, ang=ang, lx=dx, lz=0.25)

def flores(E, x, y, n=7, r=0.9):
    for k in range(n):
        a = k * 2.4; E.add("sphere(0.13)", [(0.95, 0.3, 0.4), (1, 0.85, 0.2), (0.7, 0.4, 0.9), (1, 0.55, 0.2)][k % 4], x=x + r * math.cos(a) * (k / n), y=y + r * math.sin(a) * (k / n), lz=0.15)

def edificio(E, x, y, col, pisos=4, w=4.5, d=4.0):
    h = pisos * 1.5; E.add(f"box({w},{d},{h})", col, x=x, y=y, lz=h / 2)
    E.add(f"box({w+0.2},{d+0.2},0.25)", oscuro(col, 0.7), x=x, y=y, lz=h + 0.12)
    for p in range(pisos):
        for j in range(3):
            E.add("box(0.1,0.8,0.9)", (0.6, 0.8, 0.95), x=x + w / 2, y=y - 1.2 + j * 1.2, lz=1.0 + p * 1.5)
            E.add("box(0.8,0.1,0.9)", (0.6, 0.8, 0.95), x=x - 1.4 + j * 1.4, y=y - d / 2, lz=1.0 + p * 1.5)
    E.add("box(0.6,1.0,0.3)", (0.4, 0.42, 0.45), x=x - 1, y=y + 1, lz=h + 0.4)

def tienda(E, x, y):
    E.add("box(4.5,4.0,3.2)", (0.98, 0.92, 0.8), x=x, y=y, lz=1.6)
    for i in range(8): E.add("box(0.9,0.5,0.1) | rot(0,-25,0)", (0.85, 0.15, 0.2) if i % 2 == 0 else (0.98, 0.98, 0.98), x=x + 2.55, y=y - 1.75 + i * 0.5, lz=2.4)
    E.add("box(0.1,2.6,1.4)", (0.65, 0.85, 0.97), x=x + 2.26, y=y - 0.5, lz=1.0)
    E.add("box(0.1,0.9,1.9)", (0.35, 0.25, 0.18), x=x + 2.26, y=y + 1.4, lz=0.95)
    E.add("box(0.12,3.2,0.6)", (0.2, 0.45, 0.8), x=x + 2.27, y=y, lz=3.4)
    for k in range(3): E.add("cyl(0.3,0.5)", [(0.95, 0.5, 0.2), (0.3, 0.7, 0.3), (0.95, 0.8, 0.2)][k], x=x + 2.9, y=y - 1.2 + k * 0.7, lz=0.25)

def vet(E, x, y):
    E.add("box(4.5,4.0,3.0)", (0.88, 0.97, 0.95), x=x, y=y, lz=1.5)
    E.add("box(0.1,2.0,1.4)", (0.65, 0.85, 0.97), x=x + 2.26, y=y - 0.6, lz=1.1)
    E.add("box(0.1,0.9,1.9)", (0.3, 0.55, 0.6), x=x + 2.26, y=y + 1.3, lz=0.95)
    E.add("box(0.14,1.0,0.3)", (0.85, 0.15, 0.15), x=x + 2.28, y=y, lz=2.6); E.add("box(0.15,0.3,1.0)", (0.85, 0.15, 0.15), x=x + 2.28, y=y, lz=2.6)
    E.add("cyl(0.25,0.15,axis=x)", (0.95, 0.7, 0.4), x=x + 2.3, y=y - 1.5, lz=2.6)

def fuente(E, x, y):
    E.add("cyl(1.4,0.5)", (0.75, 0.75, 0.78), x=x, y=y, lz=0.25); E.add("cyl(1.2,0.1)", (0.4, 0.7, 0.95), x=x, y=y, lz=0.48)
    E.add("cyl(0.2,1.3)", (0.75, 0.75, 0.78), x=x, y=y, lz=1.0); E.add("cyl(0.6,0.15)", (0.75, 0.75, 0.78), x=x, y=y, lz=1.6)
    E.add("sphere(0.35) | scale(1,1,0.6)", (0.6, 0.85, 1), x=x, y=y, lz=1.8, emis=(0.4, 0.7, 1))

def barrio(E, t, gente=True):
    E.add("box(34,34,0.2)", PASTO, lz=-0.1)
    E.add("box(34,4.4,0.04)", ASF, lz=0.01); E.add("box(4.4,34,0.04)", ASF, lz=0.012)
    for s in (-1, 1):
        E.add("box(34,0.9,0.18)", ACE, y=s * 2.65, lz=0.09); E.add("box(0.9,34,0.18)", ACE, x=s * 2.65, lz=0.09)
    for i in range(-16, 17, 2):
        if abs(i) > 3:
            E.add("box(1.1,0.15,0.02)", (0.97, 0.85, 0.2), x=i, lz=0.04); E.add("box(0.15,1.1,0.02)", (0.97, 0.85, 0.2), y=i, lz=0.04)
    for k in range(6):
        for s in (-1, 1):
            E.add("box(0.35,1.6,0.02)", (0.97, 0.97, 0.97), x=s * 3.3, y=-1.6 + k * 0.62 + 0.04, lz=0.045) if False else None
            E.add("box(1.0,0.35,0.02)", (0.97, 0.97, 0.97), x=-1.6 + k * 0.64, y=s * 3.0, lz=0.045)
            E.add("box(0.35,1.0,0.02)", (0.97, 0.97, 0.97), x=s * 3.0, y=-1.6 + k * 0.64, lz=0.046)
    for px, py in ((3.4, 3.4), (-3.4, 3.4), (3.4, -3.4), (-3.4, -3.4), (9, 3.4), (-9, 3.4), (9, -3.4), (-9, -3.4), (3.4, 10), (-3.4, 10), (3.4, -10), (-3.4, -10)): poste(E, px, py)
    # Q1: casas
    for i, col in enumerate(((0.98, 0.85, 0.55), (0.65, 0.8, 0.95), (0.95, 0.65, 0.65))):
        casa(E, 6 + i * 5.2, 7.5, col, (0.65, 0.25, 0.2) if i != 1 else (0.3, 0.3, 0.45), ang=-90)
        cerca_jardin(E, 6 + i * 5.2, 4.6, 4.2, ang=90); flores(E, 4.6 + i * 5.2, 5.2)
    objeto(E, "arbol", 14.5, 12, s=1.1); objeto(E, "arbol", 5, 13, s=0.9, col=(0.3, 0.6, 0.3)); E.add("box(0.3,0.25,0.25)", (0.2, 0.4, 0.8), x=8.2, y=4.3, lz=1.0); E.add("cyl(0.04,0.9)", (0.3, 0.3, 0.3), x=8.2, y=4.3, lz=0.45)
    # Q2: tienda y edificios
    tienda(E, -7, 6.5); edificio(E, -13, 7, (0.75, 0.55, 0.45), 5); edificio(E, -7.5, 13, (0.55, 0.6, 0.75), 6); edificio(E, -13.5, 13.5, (0.85, 0.8, 0.6), 3)
    # Q3: parque
    E.add("box(13,13,0.06)", (0.35, 0.65, 0.3), x=-10, y=-10, lz=0.03)
    E.add("box(12,1.0,0.07)", (0.85, 0.78, 0.62), x=-10, y=-10, lz=0.04); E.add("box(1.0,12,0.07)", (0.85, 0.78, 0.62), x=-10, y=-10, lz=0.041)
    fuente(E, -10, -10)
    for bx, by, a in ((-6.5, -9, 0), (-13.5, -11, 180), (-11, -6.5, 90)): banca(E, bx, by, a)
    for tx, ty in ((-6, -6), (-14, -6), (-6, -14), (-14, -14), (-15, -10), (-10, -15)): objeto(E, "arbol", tx, ty, s=1.0 + 0.2 * ((tx + ty) % 2))
    for tx, ty in ((-16, -16), (-4.5, -16), (-16, -4.5)): objeto(E, "pino", tx, ty)
    flores(E, -7.5, -12.5, 10, 1.3); flores(E, -12.5, -7.5, 10, 1.3)
    # Q4: veterinaria + estacionamiento
    vet(E, 7, -7)
    E.add("box(9,7,0.05)", (0.35, 0.36, 0.4), x=12, y=-13, lz=0.03)
    for i in range(4): E.add("box(0.12,2.4,0.02)", (0.95, 0.95, 0.95), x=9 + i * 2.2, y=-12, lz=0.06)
    objeto(E, "carro", 10.1, -12.2, ang=90, s=0.8, col=(0.2, 0.5, 0.85)); objeto(E, "carro", 12.3, -12.2, ang=90, s=0.8, col=(0.95, 0.75, 0.2)); objeto(E, "carro", 14.5, -12.2, ang=90, s=0.8, col=(0.3, 0.7, 0.4))
    objeto(E, "arbol", 16, -6, s=0.9); objeto(E, "pino", 5, -15)
    E.add("box(2.4,0.8,0.08)", (0.3, 0.5, 0.75), x=12, y=-3.6, lz=2.2); E.add("cyl(0.05,2.2)", (0.3, 0.3, 0.3), x=11, y=-3.6, lz=1.1); E.add("cyl(0.05,2.2)", (0.3, 0.3, 0.3), x=13, y=-3.6, lz=1.1)
    banca(E, 12, -3.6, 0)
    # movimiento
    objeto(E, "carro", -14 + 18 * t, -1.1, s=0.8, col=(0.85, 0.15, 0.15))
    objeto(E, "carro", 1.1, 14 - 14 * t, ang=-90, s=0.8, col=(0.95, 0.95, 0.97))
    if not gente: return
    perro(E, -6 + 3.0 * t, 2.65, z=0.18, s=0.35, c=(0.85, 0.6, 0.3), paso=t * 22, cola=t * 30)
    persona(E, -7.2 + 3.0 * t, 2.75, z=0.18, s=0.42, ropa=(0.25, 0.55, 0.55), tipo="m", pelo=(0.55, 0.3, 0.12), paso=t * 20, cara="feliz")
    persona(E, -8.5, -9.0, s=0.42, ropa=(0.95, 0.6, 0.2), cara="feliz", brazos="abajo", ang=-30)
    perro(E, -9.5, -12.5, s=0.3, c=(0.97, 0.97, 0.97), c2=(0.1, 0.1, 0.1), manchas=True, ang=-45, cola=t * 30, paso=t * 25)
    persona(E, 7.5, -3.4, z=0.18, s=0.42, ropa=(0.75, 0.2, 0.15), gorra=(0.15, 0.35, 0.7), bigote=True, piel=1, ang=-90, paso=t * 18)
    perro(E, 10.4, -4.5, z=0.03, s=0.3, c=(0.6, 0.62, 0.68), c2=(0.3, 0.32, 0.38), orejas="paradas", ang=-30, cola=t * 30)

def render(t, out, size=2400):
    E = Esc(); barrio(E, t); open("b.sculta", "w").write("\n".join(E.L))
    r = subprocess.run([SC, "eval", "--scene", "--no-strict", "--render", out, "--view", "iso", "--size", str(size), "b.sculta"], capture_output=True, text=True)
    if r.returncode not in (0, 3): raise SystemExit(r.stdout[-1500:] + r.stderr[-800:])
    return len(E.L)

if __name__ == "__main__":
    import time; s = time.time(); n = render(0.5, "prueba.png"); print(n, "piezas", round(time.time() - s, 1), "s")

def fachada(E, t, noche=False):
    E.add("box(16,11,0.2)", PASTO, lz=-0.1); E.add("box(16,2.0,0.05)", ASF, y=-4.3, lz=0.02); E.add("box(16,0.9,0.16)", ACE, y=-2.9, lz=0.08)
    casa(E, 0, 2.2, (0.98, 0.85, 0.55) if not noche else (0.7, 0.62, 0.45), (0.65, 0.25, 0.2), ang=0, w=4.6, d=4.0, h=3.0)
    casa(E, -6.2, 2.6, (0.65, 0.8, 0.95), (0.3, 0.3, 0.45), ang=0); casa(E, 6.2, 2.6, (0.95, 0.65, 0.65), (0.6, 0.2, 0.2), ang=0)
    cerca_jardin(E, 3.6, 0.0, 3.0); cerca_jardin(E, -3.6, 0.0, 3.0); flores(E, 2.8, -0.8, 8, 0.8); flores(E, 2.8, 4.6, 6, 0.7)
    poste(E, 4.5, -2.6); poste(E, -4.5, -2.6); objeto(E, "arbol", -3.6, 4.5); objeto(E, "arbol", 3.8, 5.0, col=(0.3, 0.65, 0.3))
    E.add("box(0.3,0.25,0.25)", (0.2, 0.4, 0.8), x=3.0, y=-2.2, lz=1.0); E.add("cyl(0.04,0.9)", (0.3, 0.3, 0.3), x=3.0, y=-2.2, lz=0.45)
    objeto(E, "carro", -5.0, -4.3, s=0.8, col=(0.3, 0.6, 0.85))
