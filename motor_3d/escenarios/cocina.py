import math, sys, subprocess
sys.path.insert(0, "/home/claude/serie")
from toon3d import Esc, perro, persona, objeto, oscuro
SC = "/tmp/sc/node_modules/.bin/sculta"
MAD, BLA, ACE = (0.62, 0.42, 0.26), (0.97, 0.97, 0.97), (0.75, 0.77, 0.8)

def cocina(E, t, gente=True):
    for i in range(12):
        for j in range(10):
            E.add("box(1,1,0.1)", (0.92, 0.9, 0.86) if (i + j) % 2 else (0.55, 0.32, 0.25), x=-5.5 + i, y=-4.5 + j, lz=-0.05)
    E.add("box(12,0.3,6)", (0.98, 0.93, 0.8), y=5.15, lz=3); E.add("box(0.3,10.3,6)", (0.95, 0.88, 0.75), x=-6.15, lz=3)
    for i in range(24):
        for j in range(3): E.add("box(0.48,0.05,0.48)", (0.55, 0.8, 0.85) if (i + j) % 2 else BLA, x=-5.75 + i * 0.5, y=4.98, lz=2.25 + j * 0.5)
    # muebles bajos + barra en L
    E.add("box(9,1.3,2.0)", (0.35, 0.55, 0.65), x=-1.5, y=4.35, lz=1.0); E.add("box(9.2,1.45,0.15)", (0.25, 0.25, 0.28), x=-1.5, y=4.3, lz=2.07)
    for i in range(7):
        E.add("box(0.05,1.0,1.4)", oscuro((0.35, 0.55, 0.65), 0.85), x=-5.6 + i * 1.3, y=3.68, lz=1.0) if False else E.add("box(1.15,0.05,1.5)", (0.4, 0.6, 0.7), x=-5.4 + i * 1.3, y=3.68, lz=0.95)
        E.add("box(0.4,0.08,0.08)", ACE, x=-5.4 + i * 1.3, y=3.63, lz=1.55)
    E.add("box(1.3,4.5,2.0)", (0.35, 0.55, 0.65), x=-5.35, y=1.1, lz=1.0); E.add("box(1.45,4.6,0.15)", (0.25, 0.25, 0.28), x=-5.3, y=1.1, lz=2.07)
    # muebles altos
    for i in range(5):
        E.add("box(1.25,0.7,1.4)", BLA, x=-4.9 + i * 1.3, y=4.65, lz=4.2); E.add("box(0.08,0.08,0.4)", ACE, x=-4.5 + i * 1.3, y=4.28, lz=3.8)
    # fregadero + llave
    E.add("box(1.4,0.9,0.3) | cut(box(1.2,0.7,0.3) | move(0,0,0.1))", ACE, x=-2.5, y=4.3, lz=2.0)
    E.add("cyl(0.06,0.7)", ACE, x=-2.5, y=4.7, lz=2.5); E.add("cyl(0.05,0.5,axis=y)", ACE, x=-2.5, y=4.5, lz=2.82)
    E.add("sphere(0.08)", (0.5, 0.8, 1), x=-2.5, y=4.28, lz=2.6 - 0.4 * ((t * 3) % 1), emis=(0.4, 0.7, 1))
    # estufa
    E.add("box(1.6,1.3,2.1)", (0.2, 0.2, 0.22), x=0.8, y=4.35, lz=1.05); E.add("box(1.2,0.05,0.8)", (0.15, 0.15, 0.15), x=0.8, y=3.68, lz=0.9)
    E.add("box(1.0,0.06,0.5)", (1, 0.55, 0.2), x=0.8, y=3.66, lz=0.9, emis=(1, 0.4, 0.1))
    for dx, dy in ((-0.4, -0.3), (0.4, -0.3), (-0.4, 0.3), (0.4, 0.3)): E.add("torus(0.22,0.05)", (0.3, 0.3, 0.3), x=0.8 + dx, y=4.35 + dy, lz=2.15)
    E.add("cyl(0.35,0.45)", ACE, x=0.4, y=4.05, lz=2.4); E.add("cyl(0.36,0.05)", (0.5, 0.5, 0.55), x=0.4, y=4.05, lz=2.65)
    for k in range(3): E.add("sphere(0.12)", (0.95, 0.95, 0.97), x=0.4 + 0.1 * math.sin(t * 6 + k), y=4.05, lz=2.9 + k * 0.3 + 0.2 * t)
    E.add("cyl(0.45,0.12)", (0.15, 0.15, 0.15), x=1.2, y=4.65, lz=2.2); E.add("cyl(0.04,0.6,axis=y)", (0.15, 0.15, 0.15), x=1.2, y=4.0, lz=2.22)
    E.add("box(1.6,1.0,0.6)", ACE, x=0.8, y=4.6, lz=4.6); E.add("box(0.6,0.6,1.0)", ACE, x=0.8, y=4.8, lz=5.3)
    # refri
    E.add("box(1.5,1.4,4.2)", (0.85, 0.87, 0.9), x=3.4, y=4.4, lz=2.1); E.add("box(1.5,0.05,0.04)", (0.5, 0.5, 0.55), x=3.4, y=3.69, lz=2.9)
    for z in (2.0, 3.6): E.add("box(0.08,0.08,0.7)", ACE, x=2.85, y=3.62, lz=z)
    for k, c in enumerate(((0.95, 0.3, 0.3), (0.3, 0.6, 0.95), (0.95, 0.85, 0.2))): E.add("box(0.25,0.03,0.25)", c, x=3.2 + k * 0.35, y=3.68, lz=3.3 - k * 0.2)
    # microondas, licuadora, frutero
    E.add("box(1.1,0.7,0.65)", (0.25, 0.25, 0.28), x=-4.1, y=4.4, lz=2.48); E.add("box(0.7,0.03,0.45)", (0.2, 0.3, 0.35), x=-4.25, y=4.04, lz=2.48, emis=(0.2, 0.4, 0.5))
    E.add("cyl(0.2,0.6)", (0.85, 0.2, 0.2), x=-5.3, y=0.2, lz=2.45); E.add("cone(0.25,0.15,0.6)", (0.8, 0.9, 1), x=-5.3, y=0.2, lz=2.95)
    E.add("sphere(0.5) | scale(1,1,0.35)", (0.95, 0.95, 0.9), x=-5.3, y=2.0, lz=2.25)
    for k, c in enumerate(((0.95, 0.2, 0.2), (1, 0.8, 0.1), (0.3, 0.75, 0.25), (1, 0.5, 0.1))): E.add("sphere(0.18)", c, x=-5.3 + 0.2 * math.cos(k * 1.6), y=2.0 + 0.2 * math.sin(k * 1.6), lz=2.42)
    # ventana con cortinas
    E.add("box(0.1,2.6,1.8)", (0.65, 0.85, 0.98), x=-6.0, y=0.8, lz=3.6, emis=(0.5, 0.75, 0.95))
    E.add("box(0.12,0.08,1.8)", BLA, x=-5.98, y=0.8, lz=3.6); E.add("box(0.12,2.6,0.08)", BLA, x=-5.98, y=0.8, lz=3.6)
    for dy in (-0.9, 2.5): E.add("box(0.15,0.7,2.2)", (0.95, 0.45, 0.4), x=-5.9, y=dy, lz=3.5)
    E.add("cyl(0.3,0.4)", (0.75, 0.4, 0.25), x=-5.3, y=-0.6, lz=2.35); E.add("sphere(0.45)", (0.25, 0.6, 0.3), x=-5.3, y=-0.6, lz=2.85)
    # reloj y repisa
    E.add("cyl(0.45,0.08,axis=y)", BLA, x=4.6, y=5.0, lz=4.6); E.add("torus(0.45,0.05) | rot(90,0,0)", (0.2, 0.2, 0.2), x=4.6, y=4.98, lz=4.6)
    E.add("box(0.05,0.03,0.35) | rot(0,{:.1f},0)".format(t * 360), (0.1, 0.1, 0.1), x=4.6, y=4.92, lz=4.6)
    E.add("box(2.0,0.5,0.08)", MAD, x=-5.8, y=-2.5, lz=3.8, ang=90)
    for k in range(4): E.add("cyl(0.15,0.4)", [(0.9, 0.5, 0.2), (0.3, 0.6, 0.9), (0.9, 0.85, 0.3), (0.5, 0.8, 0.4)][k], x=-5.8, y=-3.2 + k * 0.45, lz=4.05)
    # lámpara colgante
    E.add("cyl(0.02,1.6)", (0.2, 0.2, 0.2), x=3.0, y=-2.2, lz=5.2); E.add("cone(0.7,0.2,0.5)", (0.95, 0.75, 0.3), x=3.0, y=-2.2, lz=4.2); E.add("sphere(0.2)", (1, 0.95, 0.75), x=3.0, y=-2.2, lz=4.0, emis=(1, 0.9, 0.6))
    # mesa, sillas, tapete
    E.add("cyl(2.4,0.04)", (0.85, 0.35, 0.3), x=3.0, y=-2.2, lz=0.02)
    E.add("cyl(1.3,0.12)", MAD, x=3.0, y=-2.2, lz=1.55); E.add("cyl(0.15,1.5)", oscuro(MAD), x=3.0, y=-2.2, lz=0.78); E.add("cyl(0.6,0.08)", oscuro(MAD), x=3.0, y=-2.2, lz=0.04)
    for a in (0, 90, 180, 270):
        cx, cy = 3.0 + 1.7 * math.cos(math.radians(a)), -2.2 + 1.7 * math.sin(math.radians(a))
        E.add("box(0.9,0.9,0.1)", (0.95, 0.85, 0.6), x=cx, y=cy, lz=0.95); E.add("box(0.1,0.9,1.0) | move(0.45,0,0)", (0.95, 0.85, 0.6), x=cx, y=cy, ang=a, lz=1.45)
        for dx, dy in ((0.35, 0.35), (-0.35, 0.35), (0.35, -0.35), (-0.35, -0.35)): E.add("cyl(0.05,0.9)", oscuro(MAD), x=cx + dx, y=cy + dy, lz=0.45)
    for k in range(3): E.add("cyl(0.35,0.05)", BLA, x=3.0 + 0.7 * math.cos(k * 2.1), y=-2.2 + 0.7 * math.sin(k * 2.1), lz=1.64)
    E.add("cyl(0.12,0.3)", (0.6, 0.85, 1), x=3.0, y=-2.2, lz=1.76)
    # bote de basura, plato del perro, perro, persona
    E.add("cyl(0.35,0.9)", ACE, x=4.6, y=2.0, lz=0.45); E.add("cyl(0.37,0.06)", (0.5, 0.5, 0.55), x=4.6, y=2.0, lz=0.93)
    if not gente: return
    objeto(E, "plato", -3.5, 1.5, s=0.45, col=(0.95, 0.35, 0.35)); E.add("box(0.1,0.6,0.25)", BLA, x=-3.5, y=2.05, lz=0.5) if False else None
    perro(E, -2.4 + 0.6 * t, 1.6, s=0.45, ang=180, c=(0.85, 0.6, 0.3), cola=t * 35, paso=t * 20, cara="feliz")
    persona(E, 0.8, 2.7, s=0.95, ang=90, tipo="m", ropa=(0.95, 0.6, 0.2), piel=1, pelo=(0.1, 0.08, 0.06), brazos="frente")
    E.add("box(1.0,0.06,1.3)", BLA, x=0.8, y=2.35, lz=2.3) if False else None

def render(t, out):
    E = Esc(); cocina(E, t); open("c.sculta", "w").write("\n".join(E.L))
    r = subprocess.run([SC, "eval", "--scene", "--no-strict", "--render", out, "--view", "iso", "--size", "2048", "c.sculta"], capture_output=True, text=True)
    if r.returncode not in (0, 3): raise SystemExit(r.stdout[-1500:] + r.stderr[-800:])
    return len(E.L)

if __name__ == "__main__":
    import time; s = time.time(); print(render(0.5, "c_prueba.png"), "piezas", round(time.time() - s, 1), "s")
