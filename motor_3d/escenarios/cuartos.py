import math, sys, subprocess
sys.path.insert(0, "/home/claude/serie")
from toon3d import Esc, perro, persona, objeto, oscuro
SC = "/tmp/sc/node_modules/.bin/sculta"
BLA, ACE, MAD = (0.97, 0.97, 0.97), (0.75, 0.77, 0.8), (0.62, 0.42, 0.26)

def cuarto_base(E, piso, pared1, pared2, tabla=True):
    for i in range(12):
        E.add("box(1,10,0.1)", piso if i % 2 else oscuro(piso, 0.92), x=-5.5 + i, lz=-0.05) if tabla else None
    E.add("box(12,0.3,6)", pared1, y=5.15, lz=3); E.add("box(0.3,10.3,6)", pared2, x=-6.15, lz=3)
    E.add("box(12,0.32,0.3)", BLA, y=5.12, lz=0.15); E.add("box(0.32,10.3,0.3)", BLA, x=-6.12, lz=0.15)

def ventana(E, x, y, eje="y", cort=(0.95, 0.45, 0.4)):
    if eje == "y":
        E.add("box(0.1,2.4,1.8)", (0.65, 0.85, 0.98), x=x, y=y, lz=3.4, emis=(0.5, 0.75, 0.95)); E.add("box(0.12,0.08,1.8)", BLA, x=x + 0.02, y=y, lz=3.4); E.add("box(0.12,2.4,0.08)", BLA, x=x + 0.02, y=y, lz=3.4)
        for d in (-1.5, 1.5): E.add("box(0.15,0.6,2.4)", cort, x=x + 0.1, y=y + d, lz=3.3)
    else:
        E.add("box(2.4,0.1,1.8)", (0.65, 0.85, 0.98), x=x, y=y, lz=3.4, emis=(0.5, 0.75, 0.95)); E.add("box(0.08,0.12,1.8)", BLA, x=x, y=y - 0.02, lz=3.4); E.add("box(2.4,0.12,0.08)", BLA, x=x, y=y - 0.02, lz=3.4)
        for d in (-1.5, 1.5): E.add("box(0.6,0.15,2.4)", cort, x=x + d, y=y - 0.1, lz=3.3)

def cuadro(E, x, y, col, eje="y"):
    if eje == "y": E.add("box(0.06,1.4,1.0)", (0.3, 0.2, 0.12), x=x, y=y, lz=3.6); E.add("box(0.07,1.2,0.8)", col, x=x + 0.01, y=y, lz=3.6)
    else: E.add("box(1.4,0.06,1.0)", (0.3, 0.2, 0.12), x=x, y=y, lz=3.6); E.add("box(1.2,0.07,0.8)", col, x=x, y=y - 0.01, lz=3.6)

def planta(E, x, y, s=1.0):
    E.add(f"cyl({0.35*s},{0.6*s})", (0.75, 0.4, 0.25), x=x, y=y, lz=0.3 * s)
    for k in range(5): E.add(f"sphere({0.35*s})", (0.25, 0.6 - 0.05 * k, 0.3), x=x + 0.25 * s * math.cos(k * 1.3), y=y + 0.25 * s * math.sin(k * 1.3), lz=(0.9 + 0.15 * k) * s)

def sala(E, t, gente=True, alt=False):
    cuarto_base(E, (0.7, 0.5, 0.32), (0.85, 0.9, 0.78) if not alt else (0.96, 0.86, 0.7), (0.8, 0.86, 0.74) if not alt else (0.92, 0.8, 0.66))
    E.add("box(7,5.5,0.04)", (0.35, 0.45, 0.65), x=0.3, y=0.6, lz=0.02)
    # sillón grande
    c = (0.8, 0.3, 0.3) if not alt else (0.3, 0.42, 0.65)
    E.add("box(4.6,1.5,0.8)", c, x=0, y=3.9, lz=0.6); E.add("box(4.6,0.5,1.4)", oscuro(c, 0.9), x=0, y=4.6, lz=1.2)
    for dx in (-2.5, 2.5): E.add("box(0.45,1.6,1.1)", oscuro(c, 0.9), x=dx, y=3.95, lz=0.75)
    for dx in (-1.1, 0, 1.1): E.add("box(1.05,1.3,0.25)", oscuro(c, 1.1) if False else (0.88, 0.38, 0.38) if not alt else (0.38, 0.5, 0.75), x=dx, y=3.85, lz=1.1)
    for dx, cc in ((-1.6, (0.95, 0.85, 0.3)), (1.6, (0.4, 0.7, 0.9))): E.add("box(0.7,0.25,0.7) | rot(10,0,0)", cc, x=dx, y=4.2, lz=1.5)
    # sillón individual
    E.add("box(1.6,1.6,0.8)", (0.35, 0.55, 0.45), x=4.4, y=0.5, lz=0.6); E.add("box(0.45,1.6,1.4)", (0.3, 0.48, 0.4), x=5.0, y=0.5, lz=1.2)
    # mesa de centro
    E.add("box(2.8,1.4,0.15)", MAD, x=0.2, y=2.3, lz=0.9); 
    for dx, dy in ((1.2, 0.55), (-1.2, 0.55), (1.2, -0.55), (-1.2, -0.55)): E.add("box(0.12,0.12,0.85)", oscuro(MAD), x=0.2 + dx, y=2.3 + dy, lz=0.42)
    E.add("cyl(0.15,0.25)", BLA, x=-0.5, y=2.3, lz=1.1); E.add("box(0.7,0.5,0.1)", (0.3, 0.5, 0.8), x=0.6, y=2.4, lz=1.02); E.add("box(0.6,0.4,0.1)", (0.9, 0.3, 0.3), x=0.65, y=2.38, lz=1.1)
    # mueble de TV + TV
    E.add("box(0.9,3.6,1.0)", (0.3, 0.25, 0.22), x=-5.4, y=0.6, lz=0.5)
    E.add("box(0.15,3.0,1.8)", (0.1, 0.1, 0.12), x=-5.6, y=0.6, lz=2.1); E.add("box(0.02,2.8,1.6)", (0.3, 0.55, 0.9), x=-5.51, y=0.6, lz=2.1, emis=(0.3, 0.5 + 0.2 * math.sin(t * 8), 0.9))
    for k in range(3): E.add("box(0.3,0.5,0.6)", [(0.9, 0.5, 0.2), (0.3, 0.6, 0.9), (0.9, 0.85, 0.3)][k], x=5.2, y=-0.8 + k * 0.6, lz=0.7) if False else None
    # librero
    E.add("box(2.4,0.8,4.2)", (0.45, 0.32, 0.22), x=-3.8, y=4.6, lz=2.1)
    for z in range(4):
        for k in range(5): E.add(f"box(0.3,0.5,{0.6+0.1*(k%2)})", [(0.9, 0.3, 0.3), (0.3, 0.5, 0.9), (0.95, 0.8, 0.2), (0.3, 0.7, 0.4), (0.6, 0.4, 0.8)][(k + z) % 5], x=-4.7 + k * 0.4, y=4.15, lz=0.6 + z * 1.0)
    # lámpara de pie, planta, cuadros, ventana, reloj
    E.add("cyl(0.3,0.08)", (0.2, 0.2, 0.2), x=3.4, y=4.4, lz=0.04); E.add("cyl(0.05,3.2)", (0.2, 0.2, 0.2), x=3.4, y=4.4, lz=1.6); E.add("cone(0.6,0.35,0.7)", (0.98, 0.9, 0.7), x=3.4, y=4.4, lz=3.4, emis=(1, 0.9, 0.6))
    planta(E, 4.8, 4.3); planta(E, -5.3, -3.8, 0.8)
    cuadro(E, 0, 5.0, (0.95, 0.6, 0.3), "x"); cuadro(E, 1.8, 5.0, (0.4, 0.7, 0.9), "x"); ventana(E, -5.98, -2.8, "y", (0.95, 0.85, 0.4))
    # personaje + perro
    if not gente: return
    persona(E, 1.8, 2.4, s=0.8, ang=-150, tipo="h", ropa=(0.3, 0.5, 0.8), piel=0, cara="feliz", brazos="abajo")
    perro(E, -1.8 + 1.2 * t, -0.9, s=0.45, ang=0, c=(0.97, 0.97, 0.97), c2=(0.1, 0.1, 0.1), manchas=True, cola=t * 35, paso=t * 22, cara="feliz")
    objeto(E, "hueso", -2.5, -2.0, z=0.1, s=0.5)

def bano(E, t, gente=True):
    for i in range(12):
        for j in range(10): E.add("box(1,1,0.1)", (0.88, 0.93, 0.97) if (i + j) % 2 else (0.7, 0.82, 0.92), x=-5.5 + i, y=-4.5 + j, lz=-0.05)
    E.add("box(12,0.3,6)", (0.97, 0.97, 0.98), y=5.15, lz=3); E.add("box(0.3,10.3,6)", (0.94, 0.95, 0.97), x=-6.15, lz=3)
    for i in range(24):
        for j in range(5): E.add("box(0.48,0.05,0.48)", (0.45, 0.75, 0.8) if (i + j) % 2 else BLA, x=-5.75 + i * 0.5, y=4.98, lz=0.25 + j * 0.5)
    for i in range(20):
        for j in range(5): E.add("box(0.05,0.48,0.48)", (0.45, 0.75, 0.8) if (i + j) % 2 else BLA, x=-5.98, y=-4.75 + i * 0.5, lz=0.25 + j * 0.5)
    # tina con espuma y cortina
    E.add("box(4.2,2.2,1.3) | cut(box(3.9,1.9,1.3) | move(0,0,0.2))", BLA, x=-3.8, y=3.8, lz=0.65); E.add("box(3.9,1.9,0.05)", (0.55, 0.8, 1), x=-3.8, y=3.8, lz=1.05, emis=(0.3, 0.5, 0.7))
    for k in range(9): E.add(f"sphere({0.28+0.08*(k%3)})", BLA, x=-5.3 + k * 0.38, y=3.6 + 0.3 * math.sin(k * 1.7), lz=1.2 + 0.05 * math.sin(t * 6 + k))
    E.add("cyl(0.04,4.2,axis=x)", ACE, x=-3.8, y=2.7, lz=4.0)
    for k in range(6): E.add("box(0.6,0.06,2.8)", (0.95, 0.75, 0.85) if k % 2 else (0.85, 0.55, 0.75), x=-1.95 - k * 0.12, y=2.7, lz=2.6) if k < 2 else None
    E.add("cyl(0.05,0.9)", ACE, x=-5.8, y=3.8, lz=3.3); E.add("cyl(0.2,0.1)", ACE, x=-5.6, y=3.8, lz=3.75)
    for k in range(4): E.add("sphere(0.07)", (0.6, 0.85, 1), x=-5.6, y=3.8, lz=3.6 - ((t * 2.5 + k * 0.25) % 1) * 2.4, emis=(0.4, 0.7, 1))
    # pato de hule
    E.add("sphere(0.22)", (1, 0.85, 0.1), x=-3.0, y=3.6, lz=1.25); E.add("sphere(0.14)", (1, 0.85, 0.1), x=-2.85, y=3.6, lz=1.5); E.add("cone(0.06,0.01,0.15) | rot(0,90,0)", (1, 0.5, 0.1), x=-2.68, y=3.6, lz=1.48)
    # lavabo + espejo + gabinete
    E.add("box(1.8,1.2,1.6)", (0.4, 0.3, 0.25), x=1.5, y=4.4, lz=0.8); E.add("box(2.0,1.3,0.12)", BLA, x=1.5, y=4.4, lz=1.66)
    E.add("sphere(0.45) | scale(1.2,1,0.35)", BLA, x=1.5, y=4.3, lz=1.8); E.add("cyl(0.05,0.4)", ACE, x=1.5, y=4.85, lz=1.95)
    E.add("box(1.8,0.08,2.0)", (0.75, 0.9, 1), x=1.5, y=4.95, lz=3.4, emis=(0.4, 0.5, 0.6)); E.add("box(2.0,0.06,2.2)", (0.85, 0.7, 0.3), x=1.5, y=4.98, lz=3.4)
    E.add("cyl(0.12,0.35)", (0.4, 0.8, 0.6), x=0.9, y=4.3, lz=1.9); E.add("cyl(0.08,0.4)", (0.95, 0.5, 0.6), x=2.1, y=4.4, lz=1.92)
    # excusado
    E.add("cyl(0.45,0.8) | scale(1.3,1,1)", BLA, x=4.4, y=3.6, lz=0.4); E.add("box(0.6,1.1,1.0)", BLA, x=4.4, y=4.6, lz=1.2) if False else E.add("box(1.1,0.6,1.0)", BLA, x=4.4, y=4.6, lz=1.25)
    E.add("cyl(0.47,0.08) | scale(1.3,1,1)", (0.92, 0.92, 0.95), x=4.4, y=3.6, lz=0.84)
    # toallero, tapete, papel, planta
    E.add("cyl(0.04,1.6,axis=y)", ACE, x=-5.9, y=-1.0, lz=2.8); E.add("box(0.1,1.3,1.4)", (0.95, 0.45, 0.4), x=-5.85, y=-1.0, lz=2.2); E.add("box(0.1,1.3,1.2)", (0.4, 0.65, 0.9), x=-5.85, y=-2.6, lz=2.3) if False else None
    E.add("cyl(1.0,0.05) | scale(1.5,1,1)", (0.6, 0.85, 0.6), x=1.5, y=2.6, lz=0.03)
    E.add("cyl(0.2,0.25,axis=y)", BLA, x=5.6, y=3.0, lz=1.0)
    planta(E, 5.3, 4.5, 0.6)
    if not gente: return
    perro(E, 0.5, 0.5, s=0.5, ang=-30, c=(0.95, 0.75, 0.35), cara="feliz", cola=t * 35, mojado=True) if False else perro(E, 0.5 - 0.6 * t, 0.5, s=0.5, ang=-30, c=(0.95, 0.75, 0.35), cara="feliz", cola=t * 35, paso=t * 20)
    for k in range(6): E.add("sphere(0.12)", (0.85, 0.95, 1), x=0.5 + 0.8 * math.cos(k + t * 4), y=0.5 + 0.8 * math.sin(k + t * 4), lz=1.8 + 0.3 * k * t)

def recamara(E, t, gente=True):
    cuarto_base(E, (0.65, 0.48, 0.35), (0.75, 0.72, 0.95), (0.7, 0.68, 0.9))
    E.add("cyl(2.2,0.04) | scale(1.3,1,1)", (0.95, 0.85, 0.55), x=0.5, y=0.5, lz=0.02)
    # cama matrimonial
    E.add("box(3.6,4.6,0.8)", (0.5, 0.33, 0.22), x=-1.5, y=2.6, lz=0.4); E.add("box(3.6,0.3,2.4)", (0.45, 0.3, 0.2), x=-1.5, y=4.95, lz=1.2)
    E.add("box(3.5,4.4,0.45)", BLA, x=-1.5, y=2.6, lz=1.0); E.add("box(3.6,3.0,0.25)", (0.35, 0.55, 0.85), x=-1.5, y=1.9, lz=1.3)
    for dx in (-0.8, 0.8): E.add("sphere(0.5) | scale(1.3,0.8,0.4)", BLA, x=-1.5 + dx, y=4.3, lz=1.4)
    E.add("box(3.62,0.5,0.27)", (0.95, 0.85, 0.3), x=-1.5, y=0.6, lz=1.32)
    # burós con lámparas
    for dx in (-4.0, 1.0):
        E.add("box(1.2,1.0,1.2)", (0.45, 0.3, 0.2), x=dx, y=4.4, lz=0.6); E.add("cyl(0.12,0.6)", (0.85, 0.7, 0.3), x=dx, y=4.4, lz=1.5); E.add("cone(0.45,0.25,0.5)", (0.98, 0.92, 0.75), x=dx, y=4.4, lz=2.05, emis=(1, 0.9, 0.6))
    # ropero
    E.add("box(1.4,3.6,4.4)", (0.55, 0.38, 0.26), x=-5.3, y=-1.6, lz=2.2); E.add("box(0.05,0.05,4.2)", (0.35, 0.22, 0.15), x=-4.58, y=-1.6, lz=2.2)
    for dy in (-1.8, -1.4): E.add("sphere(0.08)", (0.9, 0.8, 0.3), x=-4.56, y=dy, lz=2.2)
    # escritorio + silla + lámpara + laptop
    E.add("box(2.6,1.2,0.12)", BLA, x=3.6, y=4.4, lz=1.6)
    for dx in (-1.2, 1.2): E.add("box(0.1,1.1,1.6)", BLA, x=3.6 + dx, y=4.4, lz=0.8)
    objeto(E, "compu", 3.6, 4.4, z=1.66, s=0.8, ang=90) if False else objeto(E, "compu", 3.6, 4.3, z=1.66, s=0.75, ang=-90)
    E.add("box(0.9,0.9,0.12)", (0.25, 0.25, 0.3), x=3.6, y=3.2, lz=1.0); E.add("box(0.9,0.12,1.0)", (0.25, 0.25, 0.3), x=3.6, y=2.8, lz=1.6); E.add("cyl(0.06,0.9)", ACE, x=3.6, y=3.2, lz=0.5)
    # ventana con luna, cuadros, repisa con juguetes, tapete, plantas
    ventana(E, -5.98, 2.8, "y", (0.45, 0.4, 0.75)); cuadro(E, 3.6, 5.0, (0.95, 0.75, 0.3), "x")
    E.add("box(2.4,0.5,0.1)", MAD, x=-1.5, y=4.85, lz=3.9) if False else None
    for k, c in enumerate(((0.95, 0.4, 0.4), (0.4, 0.7, 0.95), (0.95, 0.85, 0.3))): E.add("sphere(0.25)", c, x=5.2, y=-0.5 + k * 0.6, lz=0.25)
    planta(E, 5.3, 2.0, 0.8)
    # perro durmiendo en la cama + niño
    if not gente: return
    perro(E, -1.6, 1.4, z=1.25, s=0.45, ang=-60, c=(0.6, 0.62, 0.68), c2=(0.3, 0.32, 0.38), orejas="paradas", cara="cerrados", cola=t * 12)
    for k in range(3): E.add(f"box(0.25,0.05,0.25)", (0.4, 0.5, 0.95), x=-0.6 + 0.15 * k + 0.3 * t, y=1.0, lz=3.0 + k * 0.45 + 0.3 * t, emis=(0.3, 0.4, 0.9))
    persona(E, 2.0, -0.5, s=0.75, ang=-45, tipo="h", ropa=(0.95, 0.75, 0.2), pant=(0.2, 0.3, 0.6), piel=2, pelo=(0.05, 0.05, 0.05), cara="feliz", brazos="abajo", paso=t * 15)

def render(fn, t, out):
    E = Esc(); fn(E, t); open(f"x_{fn.__name__}.sculta", "w").write("\n".join(E.L))
    r = subprocess.run([SC, "eval", "--scene", "--no-strict", "--render", out, "--view", "iso", "--size", "2048", f"x_{fn.__name__}.sculta"], capture_output=True, text=True)
    if r.returncode not in (0, 3): raise SystemExit(r.stdout[-1500:] + r.stderr[-800:])
    return len(E.L)
