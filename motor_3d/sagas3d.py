# Sagas 3D (formato oficial). Cada saga tiene personajes propios: no se repite el mismo personaje entre sagas.
B = lambda n: f"PARTE {n}"
# --- personajes ---
RAMIRO = dict(tipo="h", ropa=(0.2, 0.6, 0.35), pant=(0.25, 0.25, 0.35), piel=1, bigote=True, pelo=(0.1, 0.08, 0.06))
CHELA = dict(tipo="s", ropa=(0.55, 0.25, 0.6), canas=True, lentes=True, piel=0)
VETE = dict(tipo="h", bata=True, pant=(0.3, 0.6, 0.6), piel=2, lentes=True, pelo=(0.05, 0.05, 0.05))
CHATO = dict(c=(0.8, 0.55, 0.3))
TONO = dict(tipo="h", s=0.75, ropa=(0.95, 0.75, 0.2), pant=(0.2, 0.3, 0.6), piel=2, pelo=(0.05, 0.05, 0.05))
PAPA = dict(tipo="h", ropa=(0.4, 0.4, 0.45), lentes=True, piel=2, pelo=(0.05, 0.05, 0.05))
HUSKY = dict(c=(0.6, 0.62, 0.68), c2=(0.3, 0.32, 0.38), orejas="paradas")
LODO = dict(c=(0.35, 0.25, 0.18), c2=(0.25, 0.17, 0.1))
LIMPIO = dict(c=(0.97, 0.92, 0.82), c2=(0.85, 0.65, 0.45))
BETO = dict(tipo="h", ropa=(0.97, 0.97, 0.97), corbata=(0.2, 0.3, 0.7), pant=(0.15, 0.15, 0.2), piel=0, pelo=(0.35, 0.2, 0.1))
JEFE = dict(tipo="h", ropa=(0.35, 0.37, 0.42), corbata=(0.7, 0.1, 0.15), pant=(0.3, 0.32, 0.36), lentes=True, canas=True, piel=1)
DALMA = dict(c=(0.97, 0.97, 0.97), c2=(0.1, 0.1, 0.1), manchas=True)
MALO = dict(tipo="h", ropa=(0.15, 0.15, 0.18), gorra=(0.1, 0.1, 0.1), piel=0, pelo=(0.05, 0.05, 0.05))
TRAI = dict(tipo="h", ropa=(0.75, 0.2, 0.15), gorra=(0.15, 0.35, 0.7), bigote=True, piel=1, pant=(0.2, 0.3, 0.55))
HIJO = dict(tipo="h", s=0.7, ropa=(0.3, 0.7, 0.95), piel=1, pelo=(0.1, 0.08, 0.06))
ESPOSA = dict(tipo="m", ropa=(0.95, 0.6, 0.2), piel=1, pelo=(0.1, 0.08, 0.06))
DORADO = dict(c=(0.95, 0.75, 0.35))
ANA = dict(tipo="m", ropa=(0.25, 0.55, 0.55), piel=0, pelo=(0.55, 0.3, 0.12))
TOMAS = dict(tipo="h", ropa=(0.6, 0.45, 0.3), canas=True, lentes=True, bigote=True, piel=0)
PARAM = dict(tipo="h", ropa=(0.95, 0.3, 0.2), pant=(0.2, 0.2, 0.25), piel=2, gorra=(0.95, 0.3, 0.2))
CHIHU = dict(c=(0.9, 0.75, 0.55), orejas="paradas", s=0.42)

def P(**k): return ("persona",) + (k.pop("x"), k.pop("y")) + (k,)
def D(**k): return ("perro",) + (k.pop("x"), k.pop("y")) + (k,)
def O(n, x, y, **k): return (n, x, y, k)
def cerca(lugar, actor, fx=(), **k): return dict(lugar=lugar, cam="cerca", vista="front", a=[actor], fx=fx, **k)

SAGAS = [
# ================= LOTERÍA =================
dict(slug="loteria1", badge=B(1), gancho="SE COMIÓ EL BOLETO DE 10 MILLONES", clave=("boleto", "millones", "comió", "vence"), titulo="Mi perro se comió el boleto de 10 millones 🎟️", tomas=[
    ("¡Ganamos diez millones!", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **RAMIRO), fx=("chispas", "rayas"), txt="$10,000,000")),
    ("Dejé el boleto en la mesa un segundo.", "m", dict(lugar="sala", a=[O("mesa", 1.5, 0), O("boleto", 1.5, 0, z=1.6), P(x=-2, y=-1.5, ang=0, camina=1, dx=-1.5, **RAMIRO), D(x=-3.5, y=1.5, ang=-20, camina=1, dx=2.5, **CHATO)])),
    ("Y mi perro se lo comió.", "m", dict(lugar="sala", cam="medio", piso=(0.62, 0.45, 0.3), a=[O("mesa", 0.8, 0), O("boleto", 1.8, 0, z=1.95, dx=-0.6, dz=-0.3), D(x=-0.6, y=0, ang=0, cab=0.2, **CHATO)], empuje=0.15)),
    ("¡Escúpelo! ¡Escúpelo!", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="grita", brazos="arriba", **RAMIRO), fx=("rayas",), sacude=1)),
    ("Se lo tragó completito.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="feliz", **CHATO), fx=("chispas",), txt="¡GULP!")),
    ("Y el boleto vence mañana a las doce.", "m", dict(lugar="sala", a=[P(x=0, y=0, ang=-45, cara="triste", **RAMIRO), D(x=1.8, y=-1, ang=-45, cara="feliz", **CHATO)], fx=("rojo",), txt="VENCE MAÑANA 12:00")),
]),
dict(slug="loteria2", badge=B(2), gancho="SE COMIÓ EL BOLETO DE 10 MILLONES", clave=("boleto", "millones", "vecina", "mío"), titulo="Mi perro se comió el boleto de 10 millones 🎟️", tomas=[
    ("Mi perro se tragó un boleto de diez millones.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="feliz", **CHATO), fx=("rayas",), txt="$10,000,000")),
    ("Lo llevamos corriendo al veterinario.", "m", dict(lugar="vet", a=[P(x=-3, y=-1, ang=0, camina=1, dx=2.5, brazos="carga", cara="sorpresa", **RAMIRO), D(x=-2.2, y=-1, z=2.0, ang=0, dx=2.5, s=0.45, **CHATO), P(x=2.5, y=1.5, ang=-120, **VETE)])),
    ("Hay que esperar a que salga solito.", "m", cerca("vet", P(x=0, y=0, ang=-90, brazos="frente", **VETE))),
    ("Toda la noche lo vigilamos.", "m", dict(lugar="sala", noche=True, a=[P(x=-1, y=0.5, ang=-30, cara="cerrados", **RAMIRO), D(x=1.5, y=-1, ang=-45, **CHATO)])),
    ("A las seis de la mañana, se escapó por la reja.", "m", dict(lugar="patio", a=[D(x=-3, y=0, ang=20, camina=1, brinco=1, dx=6, dy=2.2, **CHATO)])),
    ("Y se metió a la casa de la vecina.", "m", dict(lugar="fachada", a=[D(x=-3, y=-1.5, ang=20, camina=1, dx=4.5, dy=1.2, **CHATO)])),
    ("Doña Chela encontró el boleto.", "f", dict(lugar="sala2", a=[P(x=0, y=0, ang=-45, cara="sorpresa", brazos="frente", **CHELA), O("boleto", 1.0, -0.8, z=2.6)])),
    ("¡Ahora es mío!", "f", cerca("sala2", P(x=0, y=0, ang=-90, cara="malo", brazos="arriba", **CHELA), fx=("rayas",), sacude=1)),
]),
dict(slug="loteria3", badge=B(3), gancho="SE COMIÓ EL BOLETO DE 10 MILLONES", clave=("boleto", "millones", "vecina", "huesos", "cobramos"), titulo="Mi perro se comió el boleto de 10 millones 🎟️", tomas=[
    ("¡La vecina se quedó con mi boleto de diez millones!", "m", cerca("sala2", P(x=0, y=0, ang=-90, cara="malo", brazos="arriba", **CHELA), fx=("rayas",))),
    ("Le rogué toda la mañana.", "m", dict(lugar="fachada", a=[P(x=0.5, y=-1.5, ang=60, cara="triste", brazos="frente", **RAMIRO), P(x=2.6, y=0.5, ang=-120, cara="malo", **CHELA)])),
    ("Faltaban cinco minutos para que venciera.", "m", dict(lugar="fachada", a=[P(x=0.5, y=-1.5, ang=-30, cara="sorpresa", **RAMIRO)], fx=("rojo",), txt="11:55", sacude=1)),
    ("Y entonces mi perro hizo algo increíble.", "m", cerca("sala2", D(x=0, y=0, ang=-90, **CHATO))),
    ("Le llevó a Doña Chela su hueso favorito.", "m", dict(lugar="sala2", a=[D(x=-2.5, y=-1, ang=10, camina=1, dx=2.5, **CHATO), O("hueso", -1.0, -1.0, z=1.2, dx=2.5, s=0.5), P(x=2, y=0.8, ang=-130, cara="sorpresa", **CHELA)])),
    ("Ella se rió y nos devolvió el boleto.", "f", cerca("sala2", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **CHELA), fx=("chispas",), txt="$10,000,000")),
    ("¡Lo cobramos justo a tiempo!", "m", dict(lugar="banco", a=[P(x=0, y=0, ang=-45, cara="feliz", brazos="arriba", **RAMIRO), D(x=2, y=-1.2, ang=-45, brinco=1, cara="feliz", **CHATO)], fx=("chispas",))),
    ("Y el perro ahora tiene una montaña de huesos.", "m", dict(lugar="patio", a=[O("hueso", -0.5, 0.5, z=0.2, s=0.8), O("hueso", 0.5, -0.3, z=0.2, s=0.8), O("hueso", 0, 0.1, z=0.55, s=0.8, ang=60), D(x=1.5, y=-1.6, ang=-45, cara="feliz", **CHATO)], fx=("corazones",), dur=1.6)),
]),
# ================= MONSTRUO BAJO LA CAMA =================
dict(slug="cama1", badge=B(1), gancho="ALGO VIVE DEBAJO DE MI CAMA", clave=("cama", "algo", "salir", "monstruo"), titulo="Algo vive debajo de mi cama 👁️", tomas=[
    ("Esto grabó mi cámara a las tres de la mañana.", "m", dict(lugar="recamara", noche=True, a=[("monstruo", 0.3, -0.6, dict(s=0.75, ang=-30))], fx=("nocturna",))),
    ("Algo vive debajo de mi cama.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="sorpresa", **TONO), noche=True)),
    ("Y mi perro le gruñe todas las noches.", "m", dict(lugar="recamara", noche=True, a=[D(x=1.0, y=-0.5, ang=135, cara="enojado", tiembla=1, **HUSKY)])),
    ("Anoche, se metió debajo de la cama.", "m", dict(lugar="recamara", noche=True, a=[D(x=2.5, y=-1.5, ang=140, camina=1, dx=-3.5, dy=2.2, **HUSKY)])),
    (None, "m", dict(lugar="recamara", noche=True, cam="medio", piso=(0.2, 0.18, 0.25), a=[O("cama", 0, 0.6), ("monstruo", 0.6, -1.0, dict(s=0.42, ang=-30))], fx=("linterna",), dur=1.0)),
    ("Y no volvió a salir.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="grita", brazos="arriba", **TONO), noche=True, fx=("rayas",), sacude=1)),
]),
dict(slug="cama2", badge=B(2), gancho="ALGO VIVE DEBAJO DE MI CAMA", clave=("cama", "ojos", "salió", "papá"), titulo="Algo vive debajo de mi cama 👁️", tomas=[
    ("Mi perro se metió debajo de la cama y no salió.", "m", dict(lugar="recamara", noche=True, a=[("monstruo", 0.3, -0.6, dict(s=0.75, ang=-30))], fx=("nocturna",))),
    ("Agarré una lámpara.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **TONO), noche=True, fx=("linterna",))),
    ("Y me asomé debajo de la cama.", "m", dict(lugar="recamara", noche=True, a=[P(x=2.5, y=-2.2, ang=150, brazos="frente", **TONO), ("monstruo", 0.0, -0.3, dict(s=0.7, ang=-30))], fx=("linterna",))),
    ("¡Tenía unos ojos enormes!", "m", dict(lugar="recamara", noche=True, cam="cerca", vista="front", a=[("monstruo", 0, 0, dict(s=1.0, ang=-90))], fx=("rayas",), sacude=1, empuje=0.2)),
    ("¡Papá! ¡Papá!", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="grita", brazos="arriba", **TONO), noche=True, sacude=1)),
    ("Y entonces algo salió arrastrándose.", "n", dict(lugar="recamara", noche=True, a=[("monstruo", -2.0, 0.8, dict(s=0.5, dx=2.5, dy=-1.5)), P(x=3, y=-2.5, ang=150, cara="sorpresa", **PAPA)], fx=("linterna",))),
]),
dict(slug="cama3", badge=B(3), gancho="ALGO VIVE DEBAJO DE MI CAMA", clave=("cama", "lodo", "callejero", "bañamos", "juntos"), titulo="Algo vive debajo de mi cama 👁️", tomas=[
    ("¡Algo salió de debajo de mi cama!", "m", dict(lugar="recamara", noche=True, cam="cerca", vista="front", a=[("monstruo", 0, 0, dict(s=1.0, ang=-90))], fx=("rayas",), sacude=1)),
    ("Papá prendió la luz.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="arriba", **PAPA), fx=("chispas",))),
    ("Era un perrito callejero, lleno de lodo.", "m", dict(lugar="recamara", a=[D(x=0, y=-0.5, ang=-45, cara="triste", tiembla=1, **LODO), D(x=-2.0, y=1.0, ang=-30, **HUSKY)])),
    ("Se metía por la ventana a buscar comida.", "m", dict(lugar="cocina", a=[O("plato", 1.0, -0.5), D(x=-1.5, y=-0.5, ang=0, camina=1, dx=1.2, cara="triste", **LODO)])),
    ("Y mi perro lo estaba cuidando.", "m", dict(lugar="patio", a=[D(x=-1, y=0.3, ang=-30, cara="feliz", **HUSKY), D(x=1.2, y=-0.8, ang=-60, s=0.5, cara="feliz", **LODO)], fx=("corazones",))),
    ("Lo bañamos y quedó precioso.", "m", dict(lugar="bano", a=[O("tina", -1, 2.2)] if False else [D(x=0.5, y=-0.5, ang=-45, s=0.7, cara="feliz", **LIMPIO), P(x=-1.8, y=0.5, ang=-30, cara="feliz", **TONO)], fx=("chispas",))),
    ("Ahora duermen juntos, debajo de mi cama.", "m", dict(lugar="recamara", noche=True, a=[D(x=-1.5, y=-0.3, ang=-20, cara="cerrados", mueve=0, **HUSKY), D(x=0.6, y=-1.2, ang=-30, s=0.5, cara="cerrados", mueve=0, **LIMPIO)], fx=("corazones",), dur=1.6)),
]),
# ================= JUNTA =================
dict(slug="junta1", badge=B(1), gancho="ENSEÑÓ LOS CALZONES DE PAPÁ EN SU JUNTA", clave=("calzones", "junta", "jefe", "rojo"), titulo="Mi perro enseñó los calzones de mi papá en su junta 🩲", tomas=[
    ("¡Mi perro enseñó los calzones de mi papá en su junta!", "m", cerca("oficina", D(x=0, y=0, ang=-90, cara="feliz", **DALMA), fx=("rayas",), txt="EN VIVO")),
    ("Mi papá estaba en una junta con su jefe.", "m", dict(lugar="oficina", a=[P(x=1.6, y=1.8, ang=180, **BETO)])),
    ("Y mi perro entró con algo en la boca.", "m", dict(lugar="oficina", a=[P(x=1.6, y=1.8, ang=180, **BETO), D(x=-4, y=-2, ang=10, camina=1, dx=3, dy=0.8, **DALMA), O("calzon", -2.6, -2, z=1.4, dx=3, dy=0.8, s=0.8)])),
    ("¡Eran los calzones de mi papá!", "m", dict(lugar="oficina", cam="cerca", vista="front", a=[D(x=0, y=0, ang=-90, cara="feliz", **DALMA), O("calzon", 0, -1.6, z=0.85, s=0.6)], fx=("rayas",), sacude=1)),
    ("Y se subió al escritorio, frente a la cámara.", "m", dict(lugar="oficina", a=[O("mesa", 0, 1.8, col=(0.35, 0.3, 0.28)), D(x=0, y=1.6, z=1.55, ang=-45, cara="feliz", s=0.5, **{k: v for k, v in DALMA.items()}), P(x=2.6, y=0, ang=135, cara="sorpresa", brazos="arriba", **BETO)] if False else [D(x=-0.4, y=1.6, z=1.6, ang=-45, cara="feliz", s=0.5, c=DALMA["c"], c2=DALMA["c2"], manchas=True), P(x=2.6, y=-0.5, ang=135, cara="sorpresa", brazos="arriba", **BETO)])),
    ("Mi papá se puso rojo.", "m", cerca("oficina", P(x=0, y=0, ang=-90, cara="sorpresa", **BETO), fx=("rojo",))),
    ("Y el jefe dijo...", "m", cerca("oficina", P(x=0, y=0, ang=-90, cara="enojado", **JEFE))),
]),
dict(slug="junta2", badge=B(2), gancho="ENSEÑÓ LOS CALZONES DE PAPÁ EN SU JUNTA", clave=("calzones", "jefe", "calle", "casa"), titulo="Mi perro enseñó los calzones de mi papá en su junta 🩲", tomas=[
    ("Mi perro enseñó los calzones de mi papá en plena junta.", "m", dict(lugar="oficina", cam="cerca", vista="front", a=[D(x=0, y=0, ang=-90, cara="feliz", **DALMA), O("calzon", 0, -1.6, z=0.85, s=0.6)], fx=("rayas",))),
    ("¡Señor Ramírez! ¿Qué es eso?", "n", cerca("oficina", P(x=0, y=0, ang=-90, cara="grita", brazos="apunta", **JEFE), fx=("rayas",), sacude=1)),
    ("Papá corrió para quitárselos.", "m", dict(lugar="sala", a=[D(x=-1, y=-1.2, ang=180, camina=1, dx=-3, **DALMA), O("calzon", -2.4, -1.2, z=1.4, dx=-3, s=0.8), P(x=2.5, y=-1.2, ang=180, camina=1, dx=-3, cara="grita", brazos="frente", **BETO)])),
    ("Pero el perro se salió a la calle.", "m", dict(lugar="calle", a=[D(x=-4, y=-1, ang=0, camina=1, brinco=1, dx=7, **DALMA), O("calzon", -2.6, -1, z=1.4, dx=7, s=0.8)])),
    ("Con los calzones como bandera.", "m", dict(lugar="calle", cam="cerca", vista="front", a=[D(x=0, y=0, ang=-90, cara="feliz", brinco=1, **DALMA), O("calzon", 0, -1.6, z=0.85, s=0.6)], fx=("chispas",))),
    ("Y se metió a la casa de... ¡su jefe!", "m", dict(lugar="fachada", a=[D(x=-2.5, y=-1.5, ang=20, camina=1, dx=4, dy=1, **DALMA)], txt="CASA DEL JEFE", sacude=1)),
]),
dict(slug="junta3", badge=B(3), gancho="ENSEÑÓ LOS CALZONES DE PAPÁ EN SU JUNTA", clave=("calzones", "jefe", "reír", "empleado"), titulo="Mi perro enseñó los calzones de mi papá en su junta 🩲", tomas=[
    ("¡Mi perro se metió a la casa del jefe con los calzones de papá!", "m", dict(lugar="fachada", a=[D(x=1.5, y=0.3, ang=-45, cara="feliz", **DALMA), O("calzon", 2.5, -0.2, z=1.4, ang=-45, s=0.8)], txt="CASA DEL JEFE")),
    ("Papá tocó la puerta, muerto de pena.", "m", dict(lugar="fachada", a=[P(x=3.5, y=-0.5, ang=180, cara="triste", brazos="frente", **BETO)])),
    ("El jefe abrió, con los calzones en la mano.", "n", dict(lugar="fachada", cam="cerca", vista="front", a=[P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **JEFE), O("calzon", 0, -1.4, z=2.6)])),
    ("Y se empezó a reír sin parar.", "n", cerca("fachada", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **JEFE), fx=("chispas",), sacude=1)),
    ("Dijo que fue lo mejor de todo su año.", "n", dict(lugar="sala2", a=[P(x=-0.5, y=0.5, ang=-45, cara="feliz", brazos="arriba", **JEFE), P(x=1.8, y=-1, ang=-45, cara="feliz", **BETO), D(x=0, y=-2.2, ang=-45, cara="feliz", **DALMA)])),
    ("Ahora mi perro es el empleado del mes.", "m", dict(lugar="oficina", a=[D(x=0, y=0, ang=-45, cara="feliz", brinco=1, **DALMA), P(x=-2, y=1, ang=-45, cara="feliz", **JEFE), P(x=2, y=1.2, ang=-45, cara="feliz", **BETO)], txt="EMPLEADO DEL MES", fx=("corazones",), dur=1.6)),
]),
# ================= CARRETERA =================
dict(slug="carretera1", badge=B(1), gancho="LO ABANDONARON EN LA CARRETERA", clave=("carretera", "solo", "llover", "luces"), titulo="Lo bajaron del carro en la carretera 💔", tomas=[
    ("¡Bájate y no regreses!", "n", dict(lugar="carretera", a=[O("carro", 1.5, 0.8, col=(0.25, 0.25, 0.3)), P(x=-0.8, y=-0.6, ang=-60, cara="malo", brazos="apunta", **MALO), D(x=0.6, y=-2.2, ang=150, cara="triste", **DORADO)], sacude=1)),
    ("Lo dejaron solo en la carretera.", "m", dict(lugar="carretera", a=[O("carro", 1.5, 0.8, col=(0.25, 0.25, 0.3), dx=7), D(x=-1.0, y=-2.0, ang=0, cara="triste", mueve=0, **DORADO)])),
    ("Corrió detrás del carro.", "m", dict(lugar="carretera", a=[O("carro", 4.0, 0.8, col=(0.25, 0.25, 0.3), dx=4), D(x=-4, y=0, ang=0, camina=1, brinco=1, dx=4, cara="triste", **DORADO)], fx=("rayas",))),
    ("Hasta que ya no pudo más.", "m", cerca("carretera", D(x=0, y=0, ang=-90, cara="triste", mueve=0, **DORADO))),
    ("Empezó a llover.", "m", dict(lugar="carretera", noche=True, a=[D(x=0, y=-0.5, ang=-30, cara="triste", tiembla=1, mueve=0, **DORADO)], fx=("lluvia",))),
    ("Y unas luces enormes venían directo hacia él.", "m", dict(lugar="carretera", noche=True, a=[O("faros", -4.5, 0, z=1.2, s=1.8, dx=2.5), D(x=1.5, y=0, ang=180, cara="sorpresa", **DORADO)], fx=("lluvia",), sacude=1, empuje=0.25)),
]),
dict(slug="carretera2", badge=B(2), gancho="LO ABANDONARON EN LA CARRETERA", clave=("luces", "tráiler", "frenó", "jaula"), titulo="Lo bajaron del carro en la carretera 💔", tomas=[
    ("Unas luces venían directo hacia el perrito.", "m", dict(lugar="carretera", noche=True, a=[O("faros", -4.5, 0, z=1.2, s=1.8, dx=2.5), D(x=1.5, y=0, ang=180, cara="sorpresa", **DORADO)], fx=("lluvia",))),
    ("¡Era un tráiler!", "m", dict(lugar="carretera", noche=True, a=[O("trailer", -2, 0, dx=1.0), D(x=4.2, y=0, ang=180, cara="sorpresa", **DORADO)], fx=("lluvia", "rayas"), sacude=1)),
    ("Frenó a centímetros de él.", "m", cerca("carretera", D(x=0, y=0, ang=-90, cara="sorpresa", tiembla=1, mueve=0, **DORADO), noche=True, fx=("lluvia",), txt="¡FRENÓ!")),
    ("Se bajó un señor enorme.", "m", dict(lugar="carretera", noche=True, a=[O("trailer", -2.5, 0.5), P(x=2.5, y=-1.6, ang=-30, s=1.15, cara="enojado", **TRAI), D(x=4.2, y=-2.6, ang=150, s=0.5, cara="triste", **DORADO)], fx=("lluvia",))),
    ("Lo cargó y lo subió al tráiler.", "m", dict(lugar="carretera", noche=True, a=[O("trailer", -2.5, 0.5), P(x=3, y=-1.6, ang=180, camina=1, dx=-1.2, brazos="carga", **TRAI), D(x=2.2, y=-1.6, z=2.1, ang=180, dx=-1.2, s=0.45, cara="triste", **DORADO)], fx=("lluvia",))),
    ("Y lo metió en una jaula.", "m", dict(lugar="carretera", noche=True, cam="medio", piso=(0.25, 0.26, 0.3), a=[O("jaula", 0, 0), D(x=-0.3, y=0, ang=-30, s=0.5, cara="triste", mueve=0, **DORADO)], fx=("lluvia",))),
]),
dict(slug="carretera3", badge=B(3), gancho="LO ABANDONARON EN LA CARRETERA", clave=("jaula", "casa", "perrito", "viaja"), titulo="Lo bajaron del carro en la carretera 💔", tomas=[
    ("Un trailero se llevó al perrito en una jaula.", "m", dict(lugar="carretera", noche=True, cam="medio", piso=(0.25, 0.26, 0.3), a=[O("jaula", 0, 0), D(x=-0.3, y=0, ang=-30, s=0.5, cara="triste", mueve=0, **DORADO)])),
    ("Manejó toda la noche.", "m", dict(lugar="carretera", noche=True, a=[O("trailer", -4, 0, dx=5)])),
    ("Al amanecer llegó a su casa.", "m", dict(lugar="fachada", a=[O("trailer", -3.5, -2.8, ang=0), P(x=3.2, y=-0.6, ang=-45, cara="feliz", **ESPOSA)])),
    ("Abrió la jaula y su hijo gritó.", "m", dict(lugar="patio", a=[O("jaula", 1.5, 1), D(x=1.2, y=1, ang=-60, s=0.5, dy=-2.5, camina=1, cara="feliz", **DORADO), P(x=-1.5, y=-1, ang=-20, cara="sorpresa", brazos="arriba", **HIJO)])),
    ("¡Un perrito!", "m", cerca("patio", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **HIJO), fx=("chispas",))),
    ("La jaula era para que no se lastimara en el camino.", "m", cerca("patio", P(x=0, y=0, ang=-90, cara="feliz", **TRAI))),
    ("Ahora viaja con él a todos lados.", "m", dict(lugar="carretera", a=[O("trailer", -3, 0, dx=2.5), D(x=1.4, y=0.6, z=3.0, ang=0, dx=2.5, s=0.45, cara="feliz", **DORADO)], fx=("corazones",), dur=1.6)),
]),
# ================= REGRESÓ =================
dict(slug="regreso1", badge=B(1), gancho="VOLVIÓ DESPUÉS DE 1 AÑO CON UN MENSAJE", clave=("año", "ayuda", "collar", "puerta"), titulo="Mi perro volvió después de 1 año con un mensaje 📩", tomas=[
    ("Perdí a mi perro hace un año. Ayer tocaron la puerta.", "f", dict(lugar="sala", noche=True, a=[P(x=0, y=0, ang=-45, cara="triste", **ANA)], txt="SE BUSCA")),
    ("¿Quién es?", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="sorpresa", **ANA), noche=True)),
    ("¡Era él!", "f", dict(lugar="fachada", noche=True, a=[D(x=2.6, y=-1.0, ang=-45, brinco=1, cara="feliz", collar=(0.85, 0.15, 0.15), **CHIHU), P(x=1.2, y=0.6, ang=-30, cara="feliz", brazos="arriba", **ANA)], fx=("chispas",))),
    ("Pero estaba flaquito y traía algo en el collar.", "f", cerca("fachada", D(x=0, y=0, ang=-90, cara="triste", collar=(0.85, 0.15, 0.15), gordo=0.75, **CHIHU), noche=True)),
    ("Era un papelito que decía...", "f", dict(lugar="sala", noche=True, cam="cerca", vista="front", a=[P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **ANA)], empuje=0.15)),
    ("¡Ayuda!", "n", dict(lugar="sala", noche=True, a=[P(x=0, y=0, ang=-45, cara="sorpresa", **ANA)], fx=("rojo",), txt="AYUDA", sacude=1)),
]),
dict(slug="regreso2", badge=B(2), gancho="VOLVIÓ DESPUÉS DE 1 AÑO CON UN MENSAJE", clave=("ayuda", "bosque", "cabaña", "señor"), titulo="Mi perro volvió después de 1 año con un mensaje 📩", tomas=[
    ("Mi perro regresó después de un año, con un papel que decía ayuda.", "f", dict(lugar="sala", noche=True, a=[D(x=1.5, y=-1, ang=-45, cara="triste", collar=(0.85, 0.15, 0.15), **CHIHU), P(x=-0.5, y=0.5, ang=-45, cara="sorpresa", **ANA)], txt="AYUDA")),
    ("Me jaló del pantalón.", "f", dict(lugar="fachada", noche=True, a=[D(x=1.2, y=-1.6, ang=0, camina=1, dx=1.5, **CHIHU), P(x=0, y=-1.6, ang=0, camina=1, dx=1.2, cara="sorpresa", **ANA)])),
    ("Lo seguí hasta el bosque.", "f", dict(lugar="bosque", noche=True, a=[D(x=-3, y=-1.5, ang=10, camina=1, brinco=1, dx=5, **CHIHU), P(x=-4.8, y=-1.5, ang=10, camina=1, dx=5, **ANA)])),
    ("Había una cabaña escondida.", "f", dict(lugar="cabana", a=[D(x=-2, y=-2.5, ang=20, **CHIHU), P(x=-3.5, y=-2.8, ang=20, cara="sorpresa", **ANA)])),
    ("La puerta estaba abierta.", "f", cerca("cabana", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **ANA), fx=("linterna",))),
    ("Y adentro, un señor pedía ayuda.", "m", dict(lugar="interior", a=[P(x=0.5, y=0, ang=-45, cara="triste", brazos="frente", **TOMAS)], fx=("linterna",))),
]),
dict(slug="regreso3", badge=B(3), gancho="VOLVIÓ DESPUÉS DE 1 AÑO CON UN MENSAJE", clave=("ambulancia", "tomás", "cuidó", "familia"), titulo="Mi perro volvió después de 1 año con un mensaje 📩", tomas=[
    ("Mi perro me llevó con un señor que pedía ayuda.", "f", dict(lugar="interior", a=[P(x=0.5, y=0, ang=-45, cara="triste", brazos="frente", **TOMAS), D(x=2.2, y=-1.5, ang=-45, **CHIHU)], fx=("linterna",))),
    ("Llamé a una ambulancia.", "f", cerca("cabana", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **ANA), txt="911", sacude=1)),
    ("Llegaron justo a tiempo.", "f", dict(lugar="cabana", a=[O("ambulancia", -5, -2.8, dx=4), P(x=2.5, y=-2.0, ang=180, camina=1, dx=-1, **PARAM)], fx=("rayas",))),
    ("El señor se llama don Tomás.", "m", dict(lugar="hospital", a=[P(x=0, y=0, ang=-45, cara="feliz", **TOMAS), P(x=2, y=-0.5, ang=-60, **PARAM)])),
    ("Él cuidó a mi perro todo este año.", "m", dict(lugar="interior", a=[P(x=0, y=0, ang=-45, cara="feliz", brazos="carga", **TOMAS), D(x=0.8, y=0, z=2.2, ang=-45, s=0.36, cara="feliz", c=CHIHU["c"], orejas="paradas")], fx=("corazones",))),
    ("Y cuando se enfermó, mi perro corrió a buscarme.", "f", dict(lugar="calle", a=[D(x=-4.5, y=-1.0, ang=0, camina=1, brinco=1, dx=8, collar=(0.85, 0.15, 0.15), **CHIHU)], fx=("rayas",))),
    ("Ahora don Tomás es parte de nuestra familia.", "f", dict(lugar="sala", a=[P(x=-1.5, y=0.5, ang=-45, cara="feliz", **TOMAS), P(x=1.0, y=0.8, ang=-45, cara="feliz", brazos="arriba", **ANA), D(x=0, y=-1.5, ang=-45, brinco=1, cara="feliz", **CHIHU)], fx=("corazones",), dur=1.6)),
]),
]
for h in SAGAS:
    t = h["tomas"]
    if not h["slug"].endswith("3"):
        n = int(h["slug"][-1]) + 1; prev = dict(t[-1][2]); prev["dur"] = 0.9; prev["fx"] = tuple(prev.get("fx", ())) + ("rayas",)
        t.append((f"Parte {'dos' if n == 2 else 'tres'}, mañana.", "m", prev, f"¿QUÉ PASARÁ? PARTE {n} MAÑANA"))
HISTORIAS = SAGAS
