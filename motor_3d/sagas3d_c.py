# Tanda 3 (19 dic 2026): 10 sagas 3D de 3 partes, 25 s por parte, cada una con UN dato real verificado.
# Personajes propios por saga. Respeta muebles: cocina mesa (3.0,-2.2); sala mesa (0.2,2.3) y sillón y≈4; recámara cama x -3.3..0.3, y>0.3.
from sagas3d import P, D, O, cerca
B = lambda n: f"PARTE {n}"
ORO = (0.95, 0.8, 0.2)

# ===== personajes =====
# 1 incendio
MARISOL = dict(tipo="m", ropa=(0.55, 0.3, 0.75), piel=1, pelo=(0.12, 0.08, 0.05))
BOMBERO = dict(tipo="h", ropa=(0.85, 0.65, 0.15), pant=(0.2, 0.2, 0.22), gorra=(0.8, 0.12, 0.1), piel=2, bigote=True)
CANELA = dict(c=(0.8, 0.45, 0.2), c2=(0.6, 0.3, 0.12))
# 2 miente
DONJAVI = dict(tipo="h", ropa=(0.35, 0.5, 0.35), canas=True, piel=1, lentes=True)
ELENA = dict(tipo="m", ropa=(0.2, 0.55, 0.85), piel=0, pelo=(0.35, 0.2, 0.1))
TRAJE = dict(tipo="h", ropa=(0.2, 0.2, 0.24), corbata=(0.75, 0.15, 0.2), pant=(0.18, 0.18, 0.22), piel=0, pelo=(0.9, 0.8, 0.4), lentes=True)
BRUNO = dict(c=(0.12, 0.1, 0.1), c2=(0.6, 0.35, 0.15), orejas="paradas")
POLI2 = dict(tipo="m", ropa=(0.12, 0.18, 0.35), gorra=(0.1, 0.15, 0.3), piel=2, pelo=(0.05, 0.05, 0.05))
# 3 canta en la misa
PAULINA = dict(tipo="m", s=0.85, ropa=(0.9, 0.15, 0.2), piel=0, pelo=(0.85, 0.65, 0.3))
ABUELA = dict(tipo="s", ropa=(0.3, 0.35, 0.6), canas=True, lentes=True, piel=1)
PADRE3 = dict(tipo="h", ropa=(0.97, 0.97, 0.97), corbata=(0.85, 0.7, 0.15), canas=True, piel=2)
CORISTA = dict(tipo="m", ropa=(0.5, 0.15, 0.3), piel=2, pelo=(0.05, 0.05, 0.05))
TAMBOR = dict(c=(0.95, 0.95, 0.92), c2=(0.55, 0.35, 0.2), manchas=True)
# 4 coyote
GERARDO = dict(tipo="h", ropa=(0.6, 0.3, 0.15), pant=(0.25, 0.3, 0.45), piel=1, gorra=(0.2, 0.5, 0.3))
VETMAR = dict(tipo="m", ropa=(0.35, 0.7, 0.85), piel=2, pelo=(0.08, 0.05, 0.04))
GUARDA = dict(tipo="h", ropa=(0.35, 0.4, 0.25), pant=(0.3, 0.28, 0.2), gorra=(0.4, 0.45, 0.3), piel=0, bigote=True)
COYO = dict(c=(0.62, 0.52, 0.4), c2=(0.3, 0.25, 0.2), orejas="paradas", s=0.5)
PECAS = dict(c=(0.95, 0.9, 0.8), c2=(0.6, 0.4, 0.2), manchas=True, s=0.5)
# 5 galgo y la moto
DONALE = dict(tipo="h", ropa=(0.9, 0.9, 0.85), pant=(0.4, 0.35, 0.3), canas=True, piel=1, bigote=True)
RATERO = dict(tipo="h", ropa=(0.1, 0.1, 0.12), pant=(0.15, 0.15, 0.18), gorra=(0.1, 0.1, 0.1), piel=1, pelo=(0.05, 0.05, 0.05))
NIETA = dict(tipo="m", s=0.8, ropa=(0.4, 0.8, 0.5), piel=1, pelo=(0.1, 0.06, 0.04))
FLECHA = dict(c=(0.72, 0.72, 0.75), c2=(0.5, 0.5, 0.55), gordo=0.75, orejas="caidas")
GEN1 = dict(c=(0.85, 0.85, 0.8), c2=(0.4, 0.3, 0.2))
GEN2 = dict(c=(0.45, 0.3, 0.2))
GEN3 = dict(c=(0.2, 0.2, 0.22), c2=(0.8, 0.6, 0.4))
NINO3 = dict(tipo="h", s=0.7, ropa=(0.3, 0.8, 0.4), piel=1, pelo=(0.4, 0.25, 0.1))
POLI5 = dict(tipo="h", ropa=(0.12, 0.18, 0.35), gorra=(0.1, 0.15, 0.3), piel=0, pelo=(0.4, 0.25, 0.1))
# 6 nariz como huella
IVAN = dict(tipo="h", s=0.85, ropa=(0.95, 0.55, 0.15), pant=(0.2, 0.25, 0.5), piel=2, pelo=(0.05, 0.05, 0.05))
MAMAIVAN = dict(tipo="m", ropa=(0.25, 0.6, 0.6), piel=2, pelo=(0.05, 0.05, 0.05))
SENORA6 = dict(tipo="s", ropa=(0.6, 0.2, 0.5), piel=0, pelo=(0.55, 0.3, 0.1), lentes=True)
VETNAR = dict(tipo="h", bata=True, pant=(0.35, 0.35, 0.6), piel=1, pelo=(0.25, 0.15, 0.08))
CHISPA = dict(c=(0.25, 0.2, 0.15), c2=(0.95, 0.9, 0.8))
# 7 no ve el rojo
LUPITA = dict(tipo="m", ropa=(0.95, 0.85, 0.3), piel=1, pelo=(0.1, 0.07, 0.05))
ESPOSO7 = dict(tipo="h", ropa=(0.3, 0.3, 0.6), piel=1, pelo=(0.2, 0.12, 0.06), bigote=True)
VETROJO = dict(tipo="m", bata=True, ropa=(0.97, 0.97, 0.97), piel=0, pelo=(0.9, 0.75, 0.4))
MAIZ = dict(c=(0.95, 0.8, 0.45), c2=(0.85, 0.65, 0.3))
# 8 abuelo y su nariz
DONPEPE = dict(tipo="h", ropa=(0.55, 0.4, 0.3), canas=True, bigote=True, piel=2)
RODRIGO = dict(tipo="h", ropa=(0.15, 0.45, 0.6), piel=2, pelo=(0.05, 0.05, 0.05))
DOCTORA = dict(tipo="m", ropa=(0.97, 0.97, 0.97), piel=1, pelo=(0.3, 0.15, 0.08), lentes=True)
NEGRA = dict(c=(0.1, 0.1, 0.12), c2=(0.2, 0.2, 0.22))
# 9 espera afuera del hospital
SOFI = dict(tipo="m", ropa=(0.6, 0.75, 0.95), piel=0, pelo=(0.2, 0.1, 0.05))
DONLUIS = dict(tipo="h", ropa=(0.4, 0.25, 0.25), canas=True, piel=1, lentes=True)
ENFERMERA = dict(tipo="m", ropa=(0.3, 0.75, 0.65), piel=2, pelo=(0.05, 0.05, 0.05))
CAFETERO = dict(tipo="h", ropa=(0.8, 0.3, 0.2), pant=(0.2, 0.2, 0.25), gorra=(0.95, 0.95, 0.95), piel=1)
TOBY = dict(c=(0.7, 0.55, 0.4), c2=(0.45, 0.32, 0.2), s=0.5)
# 10 video viral
MATEO = dict(tipo="h", ropa=(0.2, 0.2, 0.25), piel=0, pelo=(0.55, 0.35, 0.15))
HERMANA = dict(tipo="m", s=0.85, ropa=(0.95, 0.5, 0.65), piel=0, pelo=(0.55, 0.35, 0.15))
REFUGIO = dict(tipo="m", ropa=(0.35, 0.6, 0.3), piel=1, gorra=(0.35, 0.6, 0.3), pelo=(0.1, 0.07, 0.05))
CHOFER = dict(tipo="h", ropa=(0.7, 0.7, 0.75), pant=(0.2, 0.2, 0.25), gorra=(0.2, 0.3, 0.6), piel=2, bigote=True)
PANCHO = dict(c=(0.85, 0.6, 0.3), c2=(0.97, 0.95, 0.9), orejas="paradas")

VEL = {'incendio2': 1.12, 'incendio1': 1.12, 'mentira1': 1.213, 'incendio3': 1.3, 'mentira2': 1.204, 'misa1': 1.213, 'misa2': 1.138, 'mentira3': 1.3, 'misa3': 1.222, 'coyote1': 1.204, 'coyote2': 1.3, 'coyote3': 1.3, 'galgo1': 1.226, 'galgo2': 1.12, 'nariz1': 1.226, 'galgo3': 1.271, 'nariz2': 1.3, 'nariz3': 1.3, 'rojo2': 1.3, 'rojo1': 1.3, 'rojo3': 1.3, 'abuelo2': 1.213, 'abuelo1': 1.222, 'abuelo3': 1.3, 'hospital1': 1.217, 'hospital3': 1.3, 'hospital2': 1.3, 'viral1': 1.3, 'viral2': 1.262, 'viral3': 1.3}
SAGAS = [
# ================= 1. INCENDIO (suspenso) =================
dict(slug="incendio1", badge=B(1), gancho="MI PERRO ME MORDIÓ A LAS 4 AM", clave=("mordió", "humo", "fuego", "olió"), titulo="Mi perro me mordió a las 4 de la mañana… y me salvó la vida 🔥", tomas=[
    ("A las cuatro de la mañana, mi perra me mordió la mano.", "f", dict(lugar="recamara", noche=True, a=[D(x=0.9, y=-0.6, ang=150, cara="enojado", brinco=1, **CANELA), P(x=1.9, y=-1.6, ang=150, cara="grita", brazos="arriba", **MARISOL)], fx=("rayas",), sacude=1, txt="4:00 AM")),
    ("Canela nunca me había hecho daño.", "f", cerca("recamara", D(x=0, y=0, ang=-90, cara="enojado", **CANELA), noche=True)),
    ("Le grité y me tapé con la cobija.", "f", cerca("recamara", P(x=0, y=0, ang=-90, cara="enojado", brazos="apunta", **MARISOL), noche=True)),
    ("Pero ella me jaló de la pijama.", "f", dict(lugar="recamara", noche=True, a=[D(x=1.2, y=-1.0, ang=-30, cara="enojado", tiembla=1, **CANELA), P(x=2.2, y=-0.8, ang=150, cara="sorpresa", **MARISOL)], sacude=1)),
    ("Ladraba hacia la puerta como loca.", "f", dict(lugar="recamara", noche=True, a=[D(x=1.5, y=-2.0, ang=-90, cara="enojado", brinco=1, **CANELA)], fx=("rayas",))),
    ("Yo no olía nada raro.", "f", cerca("recamara", P(x=0, y=0, ang=-90, cara="normal", **MARISOL), noche=True)),
    ("Abrí la puerta del pasillo.", "f", dict(lugar="sala", noche=True, a=[P(x=-2.0, y=-1.5, ang=0, camina=1, dx=1.2, cara="sorpresa", **MARISOL), D(x=-1.0, y=-2.2, ang=0, camina=1, dx=1.2, cara="enojado", **CANELA)], fx=("linterna",))),
    ("Y vi una luz naranja en la cocina.", "f", dict(lugar="cocina", noche=True, a=[O("fuego", 0.5, 3.0, s=1.0)], fx=("linterna",), empuje=0.2)),
    ("¡La estufa se estaba quemando!", "n", dict(lugar="cocina", noche=True, a=[O("fuego", 0.5, 3.0, s=1.3), P(x=-1.5, y=-1.0, ang=30, cara="grita", brazos="arriba", **MARISOL)], fx=("rojo", "rayas"), sacude=1, txt="¡FUEGO!")),
    ("El humo ya llenaba la casa.", "f", dict(lugar="sala", noche=True, a=[O("fuego", -3.5, 3.5, s=1.2), P(x=0.5, y=-1.0, ang=-45, cara="sorpresa", **MARISOL)], fx=("rojo",))),
    ("Y la puerta de salida estaba del otro lado del fuego.", "f", dict(lugar="sala", noche=True, a=[O("fuego", -1.0, 0.0, s=1.6), P(x=1.5, y=-1.5, ang=150, cara="grita", brazos="arriba", **MARISOL), D(x=2.3, y=-2.3, ang=150, cara="sorpresa", **CANELA)], fx=("rojo", "rayas"), sacude=1)),
]),
dict(slug="incendio2", badge=B(2), gancho="MI PERRO ME MORDIÓ A LAS 4 AM", clave=("ventana", "humo", "fuego", "atrapadas"), titulo="Mi perro me mordió a las 4 de la mañana… y me salvó la vida 🔥", tomas=[
    ("Mi perra me despertó mordiéndome, y la casa estaba en llamas.", "f", dict(lugar="sala", noche=True, a=[O("fuego", -1.0, 0.0, s=1.6), P(x=1.5, y=-1.5, ang=150, cara="grita", brazos="arriba", **MARISOL)], fx=("rojo",))),
    ("El fuego tapaba la puerta.", "f", cerca("sala", O("fuego", 0, 0, s=1.4), noche=True, fx=("rojo",))),
    ("Estábamos atrapadas.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="triste", **MARISOL), noche=True, fx=("rojo",))),
    ("Marqué al nueve uno uno.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **MARISOL), noche=True, txt="911")),
    ("Pero el humo no me dejaba hablar.", "f", dict(lugar="sala", noche=True, a=[O("fuego", -1.5, 0.5, s=1.4), P(x=1.0, y=-1.0, ang=-45, cara="cerrados", **MARISOL)], fx=("rojo",), sacude=1)),
    ("Canela corrió hacia mi cuarto.", "f", dict(lugar="recamara", noche=True, a=[D(x=2.0, y=-2.5, ang=135, camina=1, dx=-1.2, dy=1.0, cara="enojado", **CANELA)], fx=("rayas",))),
    ("Y se paró en dos patas junto a la ventana.", "f", dict(lugar="recamara", noche=True, a=[D(x=-4.6, y=1.5, z=0.4, ang=180, cara="enojado", brinco=1, **CANELA)])),
    ("¡Claro! La ventana daba al patio.", "f", cerca("recamara", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="arriba", **MARISOL), noche=True, fx=("chispas",))),
    ("La abrí con todas mis fuerzas.", "f", dict(lugar="recamara", noche=True, a=[P(x=-4.4, y=1.2, ang=180, brazos="arriba", cara="enojado", **MARISOL)], sacude=1)),
    ("Cargué a Canela y salté.", "f", dict(lugar="patio", noche=True, a=[P(x=-1.0, y=-0.5, ang=-45, brazos="carga", cara="sorpresa", **MARISOL), D(x=-0.6, y=-0.7, z=2.0, ang=-45, s=0.45, **CANELA)], fx=("rayas",))),
    ("Pero cuando volteé, Canela ya no estaba en mis brazos.", "f", cerca("patio", P(x=0, y=0, ang=-90, cara="grita", brazos="arriba", **MARISOL), noche=True, fx=("rojo",), sacude=1)),
]),
dict(slug="incendio3", badge=B(3), gancho="MI PERRO ME MORDIÓ A LAS 4 AM", clave=("olfato", "100 mil", "bomberos", "Canela"), titulo="Mi perro me mordió a las 4 de la mañana… y me salvó la vida 🔥", tomas=[
    ("Salí de la casa en llamas, pero mi perra no.", "f", cerca("patio", P(x=0, y=0, ang=-90, cara="grita", **MARISOL), noche=True, fx=("rojo",))),
    ("Entonces llegaron los bomberos.", "m", dict(lugar="calle", noche=True, a=[O("carro", -6, -1.1, s=1.0, col=(0.85, 0.1, 0.1), dx=5), P(x=2.0, y=-2.5, ang=180, camina=1, dx=-1.5, **BOMBERO)], fx=("rayas",))),
    ("Uno entró por la ventana.", "m", dict(lugar="fachada", noche=True, a=[O("fuego", 0, 2.0, s=1.0), P(x=2.4, y=-1.0, ang=150, camina=1, dx=-0.8, **BOMBERO)], fx=("rojo",))),
    ("Pasó un minuto eterno.", "f", cerca("fachada", P(x=0, y=0, ang=-90, cara="triste", **MARISOL), noche=True, txt="1 MINUTO")),
    ("Y salió con Canela en brazos, tosiendo, pero viva.", "m", dict(lugar="fachada", noche=True, a=[P(x=2.0, y=-1.0, ang=-45, brazos="carga", cara="feliz", **BOMBERO), D(x=2.3, y=-1.2, z=2.2, ang=-45, s=0.45, cara="feliz", **CANELA)], fx=("chispas",))),
    ("El bombero me dijo: ella olió el humo antes que nadie.", "m", cerca("fachada", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **BOMBERO), noche=True)),
    ("Su olfato es de diez mil a cien mil veces más fino que el nuestro.", "m", cerca("patio", D(x=0, y=0, ang=-90, cara="feliz", **CANELA), txt="x100,000")),
    ("Tienen hasta trescientos millones de receptores de olor.", "m", cerca("patio", D(x=0, y=0, ang=-90, cara="feliz", cab=0.2, **CANELA), txt="300 MILLONES")),
    ("Por eso me mordió: era la única forma de despertarme.", "f", cerca("patio", P(x=0, y=0, ang=-90, cara="triste", brazos="carga", **MARISOL))),
    ("La casa se arregló en tres meses.", "f", dict(lugar="fachada", a=[P(x=1.2, y=-0.6, ang=-45, cara="feliz", **MARISOL)], fx=("chispas",))),
    ("Ahora Canela duerme en mi cama, con permiso para morderme.", "f", dict(lugar="recamara", a=[D(x=-1.6, y=1.4, z=1.25, s=0.45, ang=-60, cara="feliz", collar=ORO, **CANELA), P(x=1.0, y=-0.8, ang=-60, cara="feliz", **MARISOL)], fx=("corazones",), dur=1.6)),
]),
# ================= 2. SABE CUANDO ALGUIEN MIENTE (villano) =================
dict(slug="mentira1", badge=B(1), gancho="MI PERRO NO DEJÓ FIRMAR A MI ABUELO", clave=("firmar", "casa", "gruñó", "mentía"), titulo="Mi perro no dejó que mi abuelo firmara… y tenía razón 🏠", tomas=[
    ("Mi abuelo iba a firmar la venta de su casa, y su perro se comió la pluma.", "f", dict(lugar="sala", a=[P(x=-1.0, y=0.3, ang=-45, cara="sorpresa", **DONJAVI), D(x=0.6, y=-1.2, ang=-45, cara="enojado", **BRUNO), P(x=1.8, y=0.5, ang=-120, cara="enojado", **TRAJE)], fx=("rayas",), sacude=1, txt="¡SIN PLUMA!")),
    ("Todo empezó con un señor muy elegante.", "f", dict(lugar="fachada", a=[P(x=3.0, y=-1.5, ang=150, camina=1, dx=-1.0, cara="feliz", **TRAJE)])),
    ("Tocó la puerta y dijo que quería comprar la casa.", "f", cerca("fachada", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **TRAJE))),
    ("Le ofreció a mi abuelo el doble de lo que valía.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", **TRAJE), txt="x2")),
    ("Mi abuelo estaba feliz.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **DONJAVI), fx=("chispas",))),
    ("Pero Bruno, su perro, le gruñía sin parar.", "f", cerca("sala", D(x=0, y=0, ang=-90, cara="enojado", tiembla=1, **BRUNO))),
    ("Ese perro es nervioso, dijo el señor.", "m", dict(lugar="sala", a=[P(x=1.2, y=0.2, ang=-130, cara="malo", brazos="apunta", **TRAJE), D(x=-0.5, y=-1.3, ang=-10, cara="enojado", **BRUNO)])),
    ("Pero Bruno quiere a todo el mundo.", "f", dict(lugar="patio", a=[D(x=0, y=-0.5, ang=-45, cara="feliz", brinco=1, **BRUNO), P(x=-1.5, y=0.5, ang=-45, cara="feliz", **ELENA)], fx=("corazones",))),
    ("El señor sacó los papeles.", "f", dict(lugar="cocina", a=[P(x=0.0, y=-1.0, ang=-30, cara="feliz", brazos="frente", **TRAJE), P(x=-2.0, y=0.2, ang=-30, cara="feliz", **DONJAVI)], txt="CONTRATO")),
    ("Yo los leí por encima del hombro.", "f", cerca("cocina", P(x=0, y=0, ang=-90, cara="sorpresa", **ELENA))),
    ("Y en letra chiquita decía algo que me heló la sangre.", "f", cerca("cocina", P(x=0, y=0, ang=-90, cara="grita", brazos="arriba", **ELENA), fx=("rojo",), sacude=1, txt="LETRA CHIQUITA")),
]),
dict(slug="mentira2", badge=B(2), gancho="MI PERRO NO DEJÓ FIRMAR A MI ABUELO", clave=("letra", "deuda", "mentía", "Bruno"), titulo="Mi perro no dejó que mi abuelo firmara… y tenía razón 🏠", tomas=[
    ("El contrato de mi abuelo tenía una trampa en letra chiquita.", "f", cerca("cocina", P(x=0, y=0, ang=-90, cara="sorpresa", **ELENA), txt="LETRA CHIQUITA")),
    ("No era una venta: era una deuda a su nombre.", "f", cerca("cocina", P(x=0, y=0, ang=-90, cara="enojado", brazos="frente", **ELENA), fx=("rojo",), txt="DEUDA")),
    ("El señor dijo: eso es un error, firme aquí.", "m", cerca("cocina", P(x=0, y=0, ang=-90, cara="malo", brazos="apunta", **TRAJE))),
    ("Y le dio su pluma a mi abuelo.", "f", dict(lugar="cocina", a=[P(x=0.0, y=-1.0, ang=150, cara="malo", brazos="frente", **TRAJE), P(x=-2.0, y=0.2, ang=-30, cara="normal", **DONJAVI)])),
    ("En ese momento, Bruno brincó.", "f", dict(lugar="cocina", a=[D(x=-1.0, y=-2.5, ang=60, camina=1, dx=1.0, dy=1.2, brinco=1, cara="enojado", **BRUNO)], fx=("rayas",), sacude=1)),
    ("Le arrebató la pluma y se la tragó.", "f", cerca("cocina", D(x=0, y=0, ang=-90, cara="feliz", **BRUNO), txt="¡GULP!")),
    ("El señor se puso rojo de coraje.", "m", cerca("cocina", P(x=0, y=0, ang=-90, cara="enojado", brazos="arriba", **TRAJE), fx=("rojo",))),
    ("¡Ese perro es un animal salvaje!", "m", cerca("cocina", P(x=0, y=0, ang=-90, cara="grita", brazos="apunta", **TRAJE), sacude=1)),
    ("Agarró sus papeles y se fue azotando la puerta.", "f", dict(lugar="fachada", a=[P(x=1.5, y=-1.0, ang=-90, camina=1, dy=-1.5, cara="enojado", **TRAJE)])),
    ("Pero se le cayó una tarjeta en la entrada.", "f", dict(lugar="fachada", a=[O("boleto", 2.0, -1.6, z=0.05)], empuje=0.3)),
    ("Y cuando la levanté, vi el nombre de alguien que yo conocía.", "f", cerca("fachada", P(x=0, y=0, ang=-90, cara="grita", brazos="frente", **ELENA), fx=("rayas",), sacude=1, txt="¿¡ÉL!?")),
]),
dict(slug="mentira3", badge=B(3), gancho="MI PERRO NO DEJÓ FIRMAR A MI ABUELO", clave=("34 perros", "Kioto", "confían", "Bruno"), titulo="Mi perro no dejó que mi abuelo firmara… y tenía razón 🏠", tomas=[
    ("La tarjeta que dejó el estafador tenía un nombre conocido.", "f", cerca("fachada", P(x=0, y=0, ang=-90, cara="sorpresa", **ELENA))),
    ("El de un estafador que salió en las noticias.", "f", dict(lugar="calle", a=[P(x=0.0, y=0.0, ang=-90, cara="malo", **TRAJE)], fx=("rojo",), txt="BUSCADO")),
    ("Llamamos a la policía.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **ELENA), txt="911")),
    ("Lo atraparon esa semana.", "f", dict(lugar="fachada", a=[P(x=1.2, y=-0.6, ang=-45, cara="triste", **TRAJE), P(x=2.6, y=-1.4, ang=150, cara="enojado", brazos="apunta", **POLI2)])),
    ("¿Cómo supo Bruno que ese hombre mentía?", "f", cerca("sala", D(x=0, y=0, ang=-90, cara="normal", **BRUNO), empuje=0.2)),
    ("En la Universidad de Kioto probaron a treinta y cuatro perros.", "m", dict(lugar="vet", a=[D(x=-1.2, y=-0.8, ang=-45, s=0.4, **BRUNO), D(x=0.2, y=-1.2, ang=-60, s=0.4, **GEN1), D(x=1.4, y=-0.4, ang=-30, s=0.4, **GEN2)], txt="34 PERROS")),
    ("Una persona les señalaba dónde había comida.", "m", dict(lugar="vet", a=[O("plato", 0.5, -1.0), P(x=2.2, y=0.0, ang=150, brazos="apunta", cara="feliz", **DONJAVI), D(x=-0.8, y=-1.4, ang=0, camina=1, dx=0.9, **BRUNO)])),
    ("Luego señaló un plato vacío, y los perros ya no le creyeron.", "m", cerca("vet", D(x=0, y=0, ang=-90, cara="enojado", **BRUNO), txt="YA NO LE CREO")),
    ("Aprenden rápido en quién no se puede confiar.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="feliz", **BRUNO))),
    ("La pluma salió dos días después, gracias a Dios.", "f", dict(lugar="patio", a=[D(x=0, y=-0.5, ang=-45, cara="feliz", **BRUNO)], txt="¡SALIÓ!")),
    ("Ahora mi abuelo no firma nada sin que Bruno huela al visitante.", "f", dict(lugar="fachada", a=[P(x=0.8, y=-0.4, ang=-45, cara="feliz", **DONJAVI), D(x=2.2, y=-1.2, ang=-45, cara="feliz", brinco=1, collar=ORO, **BRUNO), P(x=-0.6, y=0.0, ang=-45, cara="feliz", **ELENA)], fx=("corazones",), dur=1.6)),
]),
# ================= 3. CANTÓ EN LA MISA DE NAVIDAD (vergüenza/comedia) =================
dict(slug="misa1", badge=B(1), gancho="MI PERRO ARRUINÓ LA MISA DE NAVIDAD", clave=("misa", "Navidad", "aulló", "iglesia"), titulo="Mi perro arruinó la misa de Navidad 🎄", tomas=[
    ("Mi perro aulló en plena misa de Navidad, delante de doscientas personas.", "f", dict(lugar="banco", a=[D(x=0, y=-0.5, ang=-45, cara="sorpresa", cab=0.3, **TAMBOR), P(x=-2.5, y=0.5, ang=-45, cara="sorpresa", brazos="arriba", **ABUELA)], fx=("rayas",), sacude=1, txt="¡AUUUUU!")),
    ("Todo fue culpa mía.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="triste", **PAULINA))),
    ("Mi abuela no quería dejar a Tambor solo en Nochebuena.", "f", dict(lugar="sala", a=[P(x=-1.0, y=0.2, ang=-45, cara="feliz", **ABUELA), D(x=0.6, y=-1.2, ang=-45, cara="feliz", **TAMBOR)], fx=("chispas",))),
    ("Así que lo escondimos debajo de su abrigo.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", brazos="carga", **ABUELA))),
    ("Y entramos a la iglesia como si nada.", "f", dict(lugar="banco", a=[P(x=-2.5, y=-1.0, ang=0, camina=1, dx=1.5, cara="feliz", **ABUELA), P(x=-3.3, y=0.0, ang=0, camina=1, dx=1.5, cara="normal", **PAULINA)])),
    ("Nos sentamos en la primera fila.", "f", dict(lugar="banco", a=[P(x=-1.0, y=-0.5, ang=-45, cara="feliz", **ABUELA), P(x=0.5, y=-1.0, ang=-45, cara="normal", **PAULINA), P(x=0.0, y=1.6, ang=-60, cara="feliz", brazos="frente", **PADRE3)])),
    ("Todo iba bien, hasta que empezó el coro.", "n", dict(lugar="banco", a=[P(x=-2.0, y=1.5, ang=-45, cara="feliz", brazos="arriba", **CORISTA), P(x=0.0, y=1.6, ang=-60, cara="feliz", **PADRE3)], fx=("chispas",))),
    ("Tambor sacó la cabeza del abrigo.", "f", cerca("banco", D(x=0, y=0, ang=-90, cara="sorpresa", **TAMBOR), empuje=0.2)),
    ("Levantó el hocico.", "f", cerca("banco", D(x=0, y=0, ang=-90, cara="normal", cab=0.3, **TAMBOR), empuje=0.3)),
    ("Y soltó un aullido que retumbó en toda la iglesia.", "f", cerca("banco", D(x=0, y=0, ang=-90, cara="sorpresa", cab=0.35, **TAMBOR), fx=("rayas",), sacude=1, txt="¡AUUUUU!")),
    ("El padre dejó de hablar y nos miró directo a nosotras.", "n", cerca("banco", P(x=0, y=0, ang=-90, cara="enojado", brazos="apunta", **PADRE3), fx=("rojo",), sacude=1)),
]),
dict(slug="misa2", badge=B(2), gancho="MI PERRO ARRUINÓ LA MISA DE NAVIDAD", clave=("aullido", "coro", "padre", "vergüenza"), titulo="Mi perro arruinó la misa de Navidad 🎄", tomas=[
    ("Mi perro aulló en la misa y el padre nos descubrió.", "f", cerca("banco", P(x=0, y=0, ang=-90, cara="enojado", brazos="apunta", **PADRE3), fx=("rojo",))),
    ("Todos voltearon a vernos.", "f", dict(lugar="banco", a=[P(x=-2.5, y=0.8, ang=-60, cara="sorpresa", **CORISTA), P(x=1.8, y=1.2, ang=-120, cara="sorpresa", **PADRE3), P(x=0.0, y=-1.0, ang=-45, cara="triste", **PAULINA)])),
    ("Yo me quería morir de la vergüenza.", "f", cerca("banco", P(x=0, y=0, ang=-90, cara="triste", **PAULINA), txt="QUÉ OSO")),
    ("Mi abuela, en cambio, sonreía.", "f", cerca("banco", P(x=0, y=0, ang=-90, cara="feliz", **ABUELA))),
    ("El padre dijo: el coro, otra vez, por favor.", "n", cerca("banco", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **PADRE3))),
    ("El coro empezó a cantar de nuevo.", "n", dict(lugar="banco", a=[P(x=-2.0, y=1.5, ang=-45, cara="feliz", brazos="arriba", **CORISTA)], fx=("chispas",))),
    ("Y Tambor aulló otra vez, ¡más fuerte!", "f", cerca("banco", D(x=0, y=0, ang=-90, cara="sorpresa", cab=0.35, **TAMBOR), fx=("rayas",), sacude=1, txt="¡AUUUUUUU!")),
    ("Un niño se empezó a reír.", "f", dict(lugar="banco", a=[P(x=1.0, y=-0.5, ang=-45, cara="feliz", brazos="arriba", **NINO3)])),
    ("Luego otro, y luego toda la iglesia.", "f", dict(lugar="banco", a=[P(x=-2.5, y=0.8, ang=-45, cara="feliz", brazos="arriba", **CORISTA), P(x=1.0, y=-0.5, ang=-45, cara="feliz", brazos="arriba", **NINO3), P(x=-0.5, y=-1.2, ang=-45, cara="feliz", **ABUELA)], fx=("chispas",))),
    ("Pero el padre no se reía.", "n", cerca("banco", P(x=0, y=0, ang=-90, cara="normal", **PADRE3), empuje=0.2)),
    ("Bajó del altar, caminó hacia nosotras, y estiró los brazos hacia Tambor.", "n", dict(lugar="banco", a=[P(x=1.5, y=0.5, ang=-150, camina=1, dx=-1.0, dy=-0.5, brazos="frente", cara="normal", **PADRE3), D(x=-0.8, y=-1.2, ang=-30, cara="sorpresa", **TAMBOR)], sacude=1)),
]),
dict(slug="misa3", badge=B(3), gancho="MI PERRO ARRUINÓ LA MISA DE NAVIDAD", clave=("lobos", "aullar", "coro", "Tambor"), titulo="Mi perro arruinó la misa de Navidad 🎄", tomas=[
    ("El padre bajó del altar y cargó a mi perro.", "n", cerca("banco", P(x=0, y=0, ang=-90, cara="normal", brazos="carga", **PADRE3))),
    ("Pensé que nos iba a correr de la iglesia.", "f", cerca("banco", P(x=0, y=0, ang=-90, cara="triste", **PAULINA))),
    ("Pero lo llevó hasta el coro y le dijo: canta, hijo.", "n", dict(lugar="banco", a=[P(x=-1.0, y=1.0, ang=-45, cara="feliz", brazos="carga", **PADRE3), P(x=-2.6, y=1.6, ang=-45, cara="feliz", **CORISTA)], fx=("chispas",))),
    ("¿Por qué los perros aúllan con la música?", "m", cerca("bosque", D(x=0, y=0, ang=-90, cara="normal", cab=0.3, **TAMBOR), empuje=0.2)),
    ("Es algo que heredaron de los lobos.", "m", dict(lugar="bosque", noche=True, a=[D(x=-1.0, y=-0.5, ang=-45, cab=0.35, c=(0.5, 0.5, 0.55), orejas="paradas"), D(x=1.0, y=-0.8, ang=-60, cab=0.35, c=(0.4, 0.4, 0.45), orejas="paradas")], txt="LOBOS")),
    ("Los lobos aúllan para comunicarse con su manada.", "m", dict(lugar="bosque", noche=True, a=[D(x=0, y=-0.5, ang=-45, cab=0.35, c=(0.5, 0.5, 0.55), orejas="paradas")], fx=("chispas",))),
    ("Y ciertos sonidos, como la música, les recuerdan ese llamado.", "m", cerca("banco", D(x=0, y=0, ang=-90, cara="feliz", cab=0.35, **TAMBOR), txt="NO LADRA: RESPONDE")),
    ("Tambor aulló con el coro toda la canción.", "f", dict(lugar="banco", a=[D(x=-1.0, y=0.4, ang=-45, cara="feliz", cab=0.35, **TAMBOR), P(x=-2.6, y=1.6, ang=-45, cara="feliz", brazos="arriba", **CORISTA)], fx=("chispas",), txt="¡AUUU!")),
    ("Y la gente aplaudió de pie.", "f", dict(lugar="banco", a=[P(x=-2.0, y=-0.5, ang=-45, cara="feliz", brazos="arriba", **ABUELA), P(x=0.5, y=-1.0, ang=-45, cara="feliz", brazos="arriba", **PAULINA), P(x=1.5, y=0.5, ang=-45, cara="feliz", brazos="arriba", **NINO3)], fx=("corazones",))),
    ("Ahora todos los años, el padre nos pide una sola cosa.", "n", cerca("banco", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **PADRE3))),
    ("Que Tambor venga a cantar en la misa de Navidad.", "f", dict(lugar="banco", a=[D(x=-0.2, y=-0.6, ang=-45, cara="feliz", cab=0.3, collar=(0.85, 0.1, 0.15), **TAMBOR), P(x=-1.6, y=0.2, ang=-45, cara="feliz", **ABUELA), P(x=1.2, y=0.4, ang=-60, cara="feliz", **PADRE3)], fx=("corazones", "chispas"), dur=1.6)),
]),
# ================= 4. "ESTO NO ES UN PERRO" (giro) =================
dict(slug="coyote1", badge=B(1), gancho="LA VETERINARIA DIJO: ESTO NO ES UN PERRO", clave=("perro", "veterinaria", "cachorro", "carretera"), titulo="La veterinaria me dijo: \"esto no es un perro\" 😳", tomas=[
    ("La veterinaria lo revisó y me dijo: esto no es un perro.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **VETMAR), fx=("rayas",), sacude=1, txt="¿NO ES PERRO?")),
    ("Lo encontré hace dos semanas.", "m", cerca("carretera", P(x=0, y=0, ang=-90, cara="normal", **GERARDO))),
    ("Estaba a un lado de la carretera, solito y temblando.", "m", dict(lugar="carretera", a=[D(x=0.5, y=2.2, ang=-60, cara="triste", tiembla=1, mueve=0, **COYO)], fx=("lluvia",))),
    ("Pensé que alguien lo había abandonado.", "m", cerca("carretera", P(x=0, y=0, ang=-90, cara="triste", **GERARDO), fx=("lluvia",))),
    ("Lo llevé a mi casa y le di de comer.", "m", dict(lugar="cocina", a=[O("plato", -1.0, -1.5), D(x=-2.0, y=-1.5, ang=0, cara="feliz", **COYO), P(x=0.2, y=-0.2, ang=-150, cara="feliz", **GERARDO)])),
    ("Pero era muy raro.", "m", dict(lugar="sala", noche=True, a=[D(x=-1.0, y=-1.0, ang=-30, cara="normal", **COYO)], fx=("linterna",))),
    ("No ladraba; en las noches hacía unos ruiditos agudos.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="sorpresa", cab=0.3, **COYO), noche=True, txt="¿YIP YIP?")),
    ("Y cuando corría, nunca levantaba la cola.", "m", dict(lugar="patio", a=[D(x=-2.0, y=-0.5, ang=0, camina=1, dx=3, cara="normal", **COYO)], fx=("rayas",))),
    ("Mi perrita Pecas le tenía miedo.", "m", dict(lugar="patio", a=[D(x=1.5, y=-1.0, ang=180, cara="sorpresa", tiembla=1, **PECAS), D(x=-1.0, y=-0.5, ang=0, cara="normal", **COYO)])),
    ("Así que lo llevé a la veterinaria.", "m", dict(lugar="vet", a=[P(x=-2.0, y=-0.8, ang=0, camina=1, dx=1.5, cara="normal", **GERARDO), D(x=-1.0, y=-1.6, ang=0, camina=1, dx=1.5, **COYO), P(x=2.6, y=1.0, ang=-150, **VETMAR)])),
    ("Y ella dio un paso atrás y dijo: no lo toque, por favor.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="grita", brazos="arriba", **VETMAR), fx=("rojo",), sacude=1)),
]),
dict(slug="coyote2", badge=B(2), gancho="LA VETERINARIA DIJO: ESTO NO ES UN PERRO", clave=("coyote", "cola", "orejas", "salvaje"), titulo="La veterinaria me dijo: \"esto no es un perro\" 😳", tomas=[
    ("La veterinaria me pidió que no tocara a mi perro.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="arriba", **VETMAR))),
    ("Porque no era un perro. Era un coyote.", "f", cerca("vet", D(x=0, y=0, ang=-90, cara="normal", **COYO), fx=("rayas",), sacude=1, txt="¡COYOTE!")),
    ("Me quedé helado.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="sorpresa", **GERARDO))),
    ("Ella me explicó cómo se distingue.", "f", dict(lugar="vet", a=[O("mesa", 0.5, 1.5, col=(0.75, 0.78, 0.82)), D(x=-0.6, y=0.0, ang=-45, **COYO), P(x=2.4, y=0.0, ang=150, brazos="apunta", **VETMAR)])),
    ("El coyote corre con la cola abajo; el perro, casi siempre arriba.", "f", dict(lugar="patio", a=[D(x=-2.5, y=-0.2, ang=0, camina=1, dx=2.5, **COYO), D(x=-2.0, y=-1.6, ang=0, camina=1, dx=2.5, cola=1.2, mueve=0, **PECAS)], txt="COLA ABAJO")),
    ("Orejas paradas y delgadas, y la punta de la cola negra.", "f", cerca("vet", D(x=0, y=0, ang=-90, cara="normal", **COYO), txt="PUNTA NEGRA")),
    ("Es un animal salvaje, dijo. No puede quedarse en tu casa.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="triste", brazos="frente", **VETMAR))),
    ("Llamó a un guardabosques.", "f", dict(lugar="calle", a=[O("carro", -6, -1.1, s=0.8, col=(0.3, 0.45, 0.25), dx=5), P(x=2.0, y=-2.5, ang=180, camina=1, dx=-1.0, **GUARDA)])),
    ("Yo no me quería despedir.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="triste", brazos="carga", **GERARDO), fx=("lluvia",))),
    ("El guardabosques revisó una de sus patas.", "m", dict(lugar="vet", a=[D(x=0.3, y=-0.5, ang=-30, **COYO), P(x=1.6, y=0.2, ang=-150, brazos="frente", cara="normal", **GUARDA)], empuje=0.2)),
    ("Y dijo: este coyote no llegó solo a la carretera. Alguien lo trajo.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="enojado", brazos="apunta", **GUARDA), fx=("rojo",), sacude=1, txt="¿QUIÉN?")),
]),
dict(slug="coyote3", badge=B(3), gancho="LA VETERINARIA DIJO: ESTO NO ES UN PERRO", clave=("libre", "bosque", "refugio", "Pecas"), titulo="La veterinaria me dijo: \"esto no es un perro\" 😳", tomas=[
    ("Alguien había dejado a mi coyote en la carretera.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="enojado", **GUARDA))),
    ("Tenía una marca de collar en el cuello.", "m", cerca("vet", D(x=0, y=0, ang=-90, cara="triste", collar=(0.4, 0.3, 0.2), **COYO), txt="MARCA DE COLLAR")),
    ("Alguien lo compró de cachorro, y luego lo tiró.", "m", dict(lugar="carretera", a=[O("carro", -4, -1.1, s=0.8, col=(0.2, 0.2, 0.22), dx=8)], fx=("rojo",))),
    ("Los coyotes no son mascotas, dijo. Necesitan el monte.", "m", cerca("bosque", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **GUARDA))),
    ("Se lo llevaron a un refugio de fauna silvestre.", "m", dict(lugar="cabana", a=[P(x=-0.5, y=-0.5, ang=-45, cara="feliz", **GUARDA), D(x=1.0, y=-1.2, ang=-45, **COYO)])),
    ("Un mes después me llamaron.", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **GERARDO))),
    ("Ya estaba sano y listo para volver a su hogar.", "m", dict(lugar="bosque", a=[P(x=-1.5, y=0.2, ang=-45, cara="feliz", **GERARDO), P(x=0.2, y=0.6, ang=-60, cara="feliz", **GUARDA), D(x=1.2, y=-1.2, ang=-30, cara="feliz", **COYO)], fx=("chispas",))),
    ("Abrieron la jaula.", "m", dict(lugar="bosque", a=[O("jaula", 0, 0, s=0.6), D(x=1.0, y=-0.2, ang=0, camina=1, dx=1.5, **COYO)])),
    ("Corrió diez metros, volteó a verme, y se metió al monte.", "m", cerca("bosque", D(x=0, y=0, ang=-90, cara="feliz", **COYO), fx=("corazones",))),
    ("Ese mismo día fui al refugio de perros.", "m", dict(lugar="fachada", a=[P(x=1.2, y=-0.6, ang=-45, cara="feliz", **GERARDO)])),
    ("Y Pecas tiene un hermano que sí ladra, y sí levanta la cola.", "m", dict(lugar="patio", a=[D(x=-0.6, y=-0.8, ang=-45, cara="feliz", brinco=1, **PECAS), D(x=0.8, y=-1.2, ang=-45, cara="feliz", c=(0.2, 0.2, 0.22), c2=(0.85, 0.6, 0.3), s=0.5), P(x=-1.8, y=0.4, ang=-45, cara="feliz", **GERARDO)], fx=("corazones",), dur=1.6)),
]),
# ================= 5. ALCANZÓ LA MOTO (habilidad rara) =================
dict(slug="galgo1", badge=B(1), gancho="MI PERRO PERSIGUIÓ UNA MOTO… Y LA ALCANZÓ", clave=("moto", "alcanzó", "bolsa", "Flecha"), titulo="Mi perro persiguió una moto… y la alcanzó 🏍️", tomas=[
    ("Le robaron la bolsa a mi abuelo, y mi perro salió detrás de la moto.", "f", dict(lugar="calle", a=[O("moto", -1.0, -1.0, s=0.8, dx=4), P(x=-1.0, y=-1.0, z=0.5, s=0.8, ang=0, dx=4, cara="malo", **RATERO), D(x=-3.5, y=-1.0, ang=0, camina=1, dx=4, cara="enojado", **FLECHA)], fx=("rayas",), sacude=1)),
    ("Mi abuelo Ale cobra su pensión cada mes.", "f", dict(lugar="banco", a=[P(x=0.0, y=-0.5, ang=-45, cara="feliz", **DONALE), P(x=-1.5, y=0.2, ang=-45, cara="feliz", **NIETA)])),
    ("Y siempre lo acompañamos Flecha y yo.", "f", cerca("calle", D(x=0, y=0, ang=-90, cara="feliz", **FLECHA))),
    ("Flecha es un galgo flaquito que rescatamos.", "f", dict(lugar="patio", a=[D(x=0, y=-0.5, ang=-45, cara="feliz", **FLECHA)], txt="GALGO")),
    ("Siempre está dormido en el sillón.", "f", dict(lugar="sala", a=[D(x=-1.5, y=3.0, z=1.0, s=0.5, ang=-30, cara="cerrados", mueve=0, **FLECHA)])),
    ("Ese día, al salir del banco, se oyó un motor.", "n", dict(lugar="calle", a=[O("moto", -5.0, -1.0, s=0.8, dx=3), P(x=-5.0, y=-1.0, z=0.5, s=0.8, ang=0, dx=3, cara="malo", **RATERO)])),
    ("Un tipo le arrancó la bolsa a mi abuelo.", "f", cerca("calle", P(x=0, y=0, ang=-90, cara="grita", brazos="arriba", **DONALE), fx=("rojo",), sacude=1, txt="¡MI PENSIÓN!")),
    ("Mi abuelo se cayó al piso.", "f", dict(lugar="calle", a=[P(x=0.5, y=-1.0, ang=-45, cara="triste", **DONALE), P(x=-1.0, y=-0.2, ang=-45, cara="grita", brazos="arriba", **NIETA)], sacude=1)),
    ("Y Flecha se soltó de la correa.", "f", cerca("calle", D(x=0, y=0, ang=-90, cara="enojado", tiembla=1, **FLECHA), fx=("rayas",))),
    ("Nunca lo había visto correr así.", "f", dict(lugar="calle", a=[D(x=-3.0, y=-1.0, ang=0, camina=1, dx=6, cara="enojado", **FLECHA)], fx=("rayas",))),
    ("La moto iba a sesenta, y Flecha estaba a punto de alcanzarla.", "f", dict(lugar="carretera", a=[O("moto", 0.0, 0.0, s=0.8, dx=3), P(x=0.0, y=0.0, z=0.5, s=0.8, ang=0, dx=3, cara="sorpresa", **RATERO), D(x=-2.0, y=0.0, ang=0, camina=1, dx=3.5, cara="enojado", **FLECHA)], fx=("rayas",), sacude=1, txt="60 KM/H")),
]),
dict(slug="galgo2", badge=B(2), gancho="MI PERRO PERSIGUIÓ UNA MOTO… Y LA ALCANZÓ", clave=("moto", "ladrón", "bolsa", "Flecha"), titulo="Mi perro persiguió una moto… y la alcanzó 🏍️", tomas=[
    ("Mi perro corría detrás de la moto del ladrón, a sesenta por hora.", "f", dict(lugar="carretera", a=[O("moto", 0.0, 0.0, s=0.8, dx=3), P(x=0.0, y=0.0, z=0.5, s=0.8, ang=0, dx=3, cara="sorpresa", **RATERO), D(x=-2.0, y=0.0, ang=0, camina=1, dx=3.5, cara="enojado", **FLECHA)], fx=("rayas",))),
    ("El ladrón volteó y no lo podía creer.", "f", cerca("carretera", P(x=0, y=0, ang=-90, cara="sorpresa", **RATERO), fx=("rayas",))),
    ("Aceleró más.", "n", dict(lugar="carretera", a=[O("moto", -1.0, 0.0, s=0.8, dx=4), P(x=-1.0, y=0.0, z=0.5, s=0.8, ang=0, dx=4, cara="malo", **RATERO)], fx=("rayas",), sacude=1)),
    ("Pero Flecha también.", "f", cerca("carretera", D(x=0, y=0, ang=-90, cara="enojado", **FLECHA), fx=("rayas",))),
    ("Llegaron a un semáforo en rojo.", "f", dict(lugar="calle", a=[O("moto", 0.0, -1.0, s=0.8), P(x=0.0, y=-1.0, z=0.5, s=0.8, ang=0, cara="malo", **RATERO)], txt="ALTO")),
    ("Flecha le brincó encima.", "f", dict(lugar="calle", a=[O("moto", 0.0, -1.0, s=0.8), P(x=0.0, y=-1.0, z=0.5, s=0.8, ang=0, cara="grita", brazos="arriba", **RATERO), D(x=-1.2, y=-1.0, z=0.6, ang=0, brinco=1, cara="enojado", **FLECHA)], fx=("rayas",), sacude=1)),
    ("Y la moto se fue al piso.", "n", dict(lugar="calle", a=[O("moto", 0.5, -1.0, s=0.8, ang=60)], sacude=1, txt="¡CRASH!")),
    ("Flecha agarró la bolsa con los dientes.", "f", cerca("calle", D(x=0, y=0, ang=-90, cara="feliz", **FLECHA), txt="¡LA BOLSA!")),
    ("Y regresó corriendo con nosotros.", "f", dict(lugar="calle", a=[D(x=3.0, y=-1.0, ang=180, camina=1, dx=-2.5, cara="feliz", **FLECHA), P(x=-1.0, y=-0.2, ang=-30, cara="sorpresa", **NIETA)])),
    ("Mi abuelo lo abrazó llorando.", "f", cerca("calle", P(x=0, y=0, ang=-90, cara="triste", brazos="carga", **DONALE), fx=("corazones",))),
    ("Pero el ladrón venía de regreso, directo hacia nosotros.", "f", dict(lugar="calle", a=[O("moto", 4.0, -1.0, s=0.8, ang=180, dx=-3), P(x=4.0, y=-1.0, z=0.5, s=0.8, ang=180, dx=-3, cara="malo", **RATERO)], fx=("rojo", "rayas"), sacude=1)),
]),
dict(slug="galgo3", badge=B(3), gancho="MI PERRO PERSIGUIÓ UNA MOTO… Y LA ALCANZÓ", clave=("galgo", "67", "récord", "Flecha"), titulo="Mi perro persiguió una moto… y la alcanzó 🏍️", tomas=[
    ("El ladrón regresó por la bolsa que mi perro le quitó.", "f", dict(lugar="calle", a=[O("moto", 3.0, -1.0, s=0.8, ang=180, dx=-2), P(x=3.0, y=-1.0, z=0.5, s=0.8, ang=180, dx=-2, cara="malo", **RATERO)], fx=("rojo",))),
    ("Flecha se puso enfrente de mi abuelo.", "f", dict(lugar="calle", a=[D(x=1.0, y=-1.0, ang=0, cara="enojado", tiembla=1, **FLECHA), P(x=-0.5, y=-0.5, ang=-30, cara="sorpresa", **DONALE)])),
    ("Y de repente, se oyó una sirena.", "n", dict(lugar="calle", a=[O("carro", -6, -1.1, s=0.8, col=(0.1, 0.15, 0.35), dx=5)], fx=("rayas",), txt="¡UIUIUIU!")),
    ("El señor de la tienda había llamado a la policía.", "m", dict(lugar="calle", a=[P(x=1.5, y=-1.0, ang=-90, cara="triste", brazos="arriba", **RATERO), P(x=0.0, y=-2.0, ang=0, cara="enojado", brazos="apunta", **POLI5)])),
    ("El ladrón se fue a la cárcel.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="triste", **RATERO), txt="DETENIDO")),
    ("Y el policía nos dijo algo increíble.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **POLI5))),
    ("Los galgos son de los perros más rápidos del mundo.", "m", dict(lugar="carretera", a=[D(x=-2.0, y=0.0, ang=0, camina=1, dx=4, cara="feliz", **FLECHA)], fx=("rayas",), txt="GALGO")),
    ("Corren a más de cincuenta y seis kilómetros por hora.", "m", cerca("carretera", D(x=0, y=0, ang=-90, cara="feliz", **FLECHA), fx=("rayas",), txt="+56 KM/H")),
    ("Y el récord es de casi sesenta y siete.", "m", cerca("patio", D(x=0, y=0, ang=-90, cara="feliz", collar=ORO, **FLECHA), fx=("chispas",), txt="RÉCORD: 67 KM/H")),
    ("Más rápido que muchas motos en la ciudad.", "f", cerca("calle", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **NIETA))),
    ("Flecha sigue durmiendo todo el día, pero le dicen el guardaespaldas.", "f", dict(lugar="sala", a=[D(x=-1.5, y=3.0, z=1.0, s=0.5, ang=-30, cara="cerrados", mueve=0, collar=ORO, **FLECHA), P(x=0.8, y=0.6, ang=-60, cara="feliz", **DONALE), P(x=1.8, y=-0.2, ang=-60, cara="feliz", **NIETA)], fx=("corazones",), dur=1.6)),
]),
# ================= 6. LO ENCONTRARON POR SU NARIZ (villano) =================
dict(slug="nariz1", badge=B(1), gancho="UNA SEÑORA DIJO QUE MI PERRO ERA SUYO", clave=("suyo", "perro", "Chispa", "mío"), titulo="Una señora dijo que mi perro era suyo 🐶", tomas=[
    ("Una señora me arrebató la correa y gritó: ese perro es mío.", "m", dict(lugar="calle", a=[P(x=0.5, y=-1.0, ang=180, cara="enojado", brazos="apunta", **SENORA6), P(x=-1.5, y=-1.0, ang=0, cara="sorpresa", **IVAN), D(x=-0.5, y=-1.8, ang=-45, cara="sorpresa", **CHISPA)], fx=("rayas",), sacude=1, txt="¡ES MÍO!")),
    ("Chispa se perdió hace un año.", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="triste", **IVAN))),
    ("Lo buscamos en todo el barrio.", "m", dict(lugar="calle", a=[P(x=-1.0, y=-1.0, ang=0, camina=1, dx=2, cara="triste", **IVAN), P(x=-2.0, y=-0.2, ang=0, camina=1, dx=2, cara="triste", **MAMAIVAN)], fx=("lluvia",), txt="SE BUSCA")),
    ("Y ayer, lo vi en el parque.", "m", cerca("calle", D(x=0, y=0, ang=-90, cara="feliz", **CHISPA), fx=("chispas",))),
    ("Me reconoció luego luego y brincó a mis brazos.", "m", dict(lugar="calle", a=[P(x=0.0, y=-0.5, ang=-45, cara="feliz", brazos="carga", **IVAN), D(x=0.3, y=-0.7, z=1.8, s=0.45, ang=-45, cara="feliz", **CHISPA)], fx=("corazones",))),
    ("Pero esta señora dice que es suyo.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="malo", brazos="apunta", **SENORA6))),
    ("Dice que lo compró y que se llama Max.", "f", cerca("calle", P(x=0, y=0, ang=-90, cara="enojado", **SENORA6), txt="\"SE LLAMA MAX\"")),
    ("Chispa no tenía collar ni placa.", "m", cerca("calle", D(x=0, y=0, ang=-90, cara="triste", **CHISPA))),
    ("Y yo no tenía cómo probar que era mío.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="triste", **IVAN), fx=("lluvia",))),
    ("Mi mamá dijo: vamos con el veterinario.", "f", dict(lugar="vet", a=[P(x=-2.0, y=-0.5, ang=0, camina=1, dx=1.2, cara="enojado", **MAMAIVAN), P(x=-0.5, y=0.6, ang=-30, cara="malo", **SENORA6), P(x=2.6, y=1.0, ang=-150, **VETNAR)])),
    ("Y el veterinario pidió algo que nadie esperaba: una foto de su nariz.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **VETNAR), fx=("rayas",), sacude=1, txt="¿SU NARIZ?")),
]),
dict(slug="nariz2", badge=B(2), gancho="UNA SEÑORA DIJO QUE MI PERRO ERA SUYO", clave=("nariz", "foto", "huella", "Chispa"), titulo="Una señora dijo que mi perro era suyo 🐶", tomas=[
    ("El veterinario quería una foto de la nariz de mi perro para saber de quién era.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **VETNAR), txt="FOTO DE LA NARIZ")),
    ("La señora se rió.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="malo", **SENORA6))),
    ("Dijo: todas las narices de perro son iguales.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="malo", brazos="apunta", **SENORA6))),
    ("Pero yo me acordé de algo.", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="sorpresa", **IVAN), fx=("chispas",))),
    ("De cachorro, a Chispa le encantaba que le tomara fotos de cerquita.", "m", dict(lugar="sala", a=[P(x=-0.8, y=0.2, ang=-45, cara="feliz", brazos="frente", **IVAN), D(x=0.6, y=-1.0, s=0.4, ang=-45, cara="feliz", **CHISPA)], fx=("corazones",))),
    ("Mi mamá buscó en su celular.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **MAMAIVAN))),
    ("Y encontró una foto de su nariz, de hace dos años.", "f", cerca("vet", D(x=0, y=0, ang=-90, cara="feliz", s=0.4, **CHISPA), txt="FOTO 2024")),
    ("El veterinario puso a Chispa en la mesa.", "m", dict(lugar="vet", a=[O("mesa", 0.5, 1.5, col=(0.75, 0.78, 0.82)), D(x=-0.6, y=0.0, ang=-45, **CHISPA), P(x=2.4, y=0.0, ang=150, brazos="frente", **VETNAR)])),
    ("Le tomó una foto nueva y comparó las dos.", "m", cerca("vet", D(x=0, y=0, ang=-90, cara="normal", **CHISPA), fx=("linterna",), empuje=0.3)),
    ("La señora ya no se reía.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="sorpresa", **SENORA6))),
    ("Y el veterinario levantó la vista y dijo: ya sé quién es el dueño.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="apunta", **VETNAR), fx=("rayas",), sacude=1)),
]),
dict(slug="nariz3", badge=B(3), gancho="UNA SEÑORA DIJO QUE MI PERRO ERA SUYO", clave=("nariz", "huella", "única", "Chispa"), titulo="Una señora dijo que mi perro era suyo 🐶", tomas=[
    ("La nariz de mi perro iba a decir de quién era.", "m", cerca("vet", D(x=0, y=0, ang=-90, cara="normal", **CHISPA))),
    ("El veterinario dijo: las dos narices son idénticas.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **VETNAR), txt="¡IDÉNTICAS!")),
    ("Las líneas de la nariz de un perro son únicas, como nuestras huellas digitales.", "m", cerca("vet", D(x=0, y=0, ang=-90, cara="feliz", **CHISPA), txt="HUELLA ÚNICA")),
    ("Un estudio siguió a cachorros cada mes: su nariz nunca cambió.", "m", dict(lugar="vet", a=[D(x=-0.8, y=-0.6, s=0.4, ang=-45, **CHISPA), D(x=0.6, y=-1.2, s=0.4, ang=-60, **GEN1), D(x=1.6, y=0.2, s=0.4, ang=-30, **GEN3)], txt="MISMO PATRÓN")),
    ("Así que esta nariz es la de Chispa, mi perro.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **IVAN), fx=("chispas",))),
    ("La señora agachó la cabeza.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="triste", **SENORA6))),
    ("Confesó que lo encontró en la calle.", "f", dict(lugar="calle", a=[P(x=0.0, y=-0.5, ang=-45, cara="triste", **SENORA6)], fx=("lluvia",))),
    ("Lo quería mucho, pero sabía que tenía familia.", "f", cerca("calle", P(x=0, y=0, ang=-90, cara="triste", brazos="carga", **SENORA6))),
    ("Mi mamá la abrazó.", "f", dict(lugar="vet", a=[P(x=-0.5, y=0.0, ang=-30, cara="feliz", brazos="carga", **MAMAIVAN), P(x=0.8, y=-0.3, ang=-150, cara="triste", **SENORA6)], fx=("corazones",))),
    ("Y le dijimos que podía visitarlo cuando quisiera.", "m", cerca("fachada", P(x=0, y=0, ang=-90, cara="feliz", **IVAN))),
    ("Ahora Chispa tiene placa, y dos familias que lo consienten.", "m", dict(lugar="fachada", a=[D(x=2.2, y=-1.2, ang=-45, cara="feliz", brinco=1, collar=ORO, **CHISPA), P(x=0.8, y=-0.4, ang=-45, cara="feliz", **IVAN), P(x=-0.6, y=0.0, ang=-45, cara="feliz", **MAMAIVAN), P(x=3.6, y=-2.2, ang=150, cara="feliz", brazos="arriba", **SENORA6)], fx=("corazones",), dur=1.6)),
]),
# ================= 7. NO VE EL ROJO (comedia) =================
dict(slug="rojo1", badge=B(1), gancho="MI PERRO ODIA EL REGALO QUE LE DI", clave=("regalo", "pelota", "roja", "Maíz"), titulo="Mi perro odia el regalo que le di 🎁", tomas=[
    ("Le compré a mi perro el regalo más caro… y ni lo volteó a ver.", "f", dict(lugar="sala", a=[O("caja", 0.3, -0.8, s=0.35), D(x=-1.2, y=-1.4, ang=180, cara="normal", **MAIZ), P(x=1.4, y=0.2, ang=-120, cara="enojado", brazos="jarra", **LUPITA)], fx=("rayas",), sacude=1, txt="$899")),
    ("Era una pelota roja, brillante, de las que rebotan solas.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **LUPITA), fx=("chispas",), txt="PELOTA ROJA")),
    ("Maíz ama las pelotas más que a nada.", "f", dict(lugar="patio", a=[D(x=-0.5, y=-0.5, ang=0, camina=1, dx=2, cara="feliz", brinco=1, **MAIZ)], fx=("corazones",))),
    ("Así que se la aventé al pasto.", "f", dict(lugar="patio", a=[O("pelota", 1.5, -1.0, dx=1.0), P(x=-2.0, y=0.0, ang=-30, cara="feliz", brazos="arriba", **LUPITA), D(x=-1.0, y=-1.0, ang=-30, cara="feliz", **MAIZ)])),
    ("Y él corrió… pero se pasó de largo.", "f", dict(lugar="patio", a=[O("pelota", 0.5, -1.4), D(x=-1.5, y=-0.5, ang=0, camina=1, dx=4, cara="normal", **MAIZ)])),
    ("Olfateó por todos lados, confundido.", "f", cerca("patio", D(x=0, y=0, ang=-90, cara="sorpresa", **MAIZ))),
    ("La pelota estaba justo enfrente de él.", "f", dict(lugar="patio", a=[O("pelota", 0.9, -1.2), D(x=-0.2, y=-0.6, ang=-30, cara="normal", **MAIZ)], txt="¡ENFRENTE!", empuje=0.3)),
    ("Mi esposo dijo: tu perro está ciego.", "m", cerca("patio", P(x=0, y=0, ang=-90, cara="feliz", brazos="apunta", **ESPOSO7))),
    ("Pero no, Maíz ve perfectamente su plato desde la cocina.", "f", dict(lugar="cocina", a=[O("plato", -1.0, -1.8, col=(0.2, 0.4, 0.9)), D(x=-3.0, y=-1.8, ang=0, camina=1, dx=1.8, cara="feliz", **MAIZ)])),
    ("Probé otra vez, ahora con su pelota vieja, una azul.", "f", dict(lugar="patio", a=[P(x=-2.0, y=0.0, ang=-30, cara="feliz", brazos="arriba", **LUPITA), D(x=-1.0, y=-1.0, ang=-30, cara="feliz", **MAIZ)])),
    ("Y lo que hizo Maíz me dejó con la boca abierta.", "f", cerca("patio", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="arriba", **LUPITA), fx=("rayas",), sacude=1)),
]),
dict(slug="rojo2", badge=B(2), gancho="MI PERRO ODIA EL REGALO QUE LE DI", clave=("azul", "roja", "pelota", "veterinaria"), titulo="Mi perro odia el regalo que le di 🎁", tomas=[
    ("Mi perro ignoró su pelota roja nueva, pero con la azul hizo esto.", "f", dict(lugar="patio", a=[D(x=-1.5, y=-0.5, ang=0, camina=1, dx=3, brinco=1, cara="feliz", **MAIZ)], fx=("rayas",))),
    ("La atrapó en el aire, antes de que tocara el piso.", "f", cerca("patio", D(x=0, y=0, ang=-90, cara="feliz", brinco=1, **MAIZ), fx=("chispas",), txt="¡ATRAPADA!")),
    ("Volví a aventar la roja.", "f", dict(lugar="patio", a=[P(x=-2.0, y=0.0, ang=-30, cara="normal", brazos="arriba", **LUPITA)])),
    ("Nada. Se quedó sentado mirándome.", "f", cerca("patio", D(x=0, y=0, ang=-90, cara="normal", mueve=0, **MAIZ))),
    ("La azul: la encontró en dos segundos.", "f", dict(lugar="patio", a=[O("pelota", 1.0, -1.0, col=(0.15, 0.35, 0.95)), D(x=-1.5, y=-0.8, ang=0, camina=1, dx=2.0, cara="feliz", **MAIZ)], txt="2 SEGUNDOS")),
    ("Mi esposo dijo: es que es un perro sangrón y no le gustó el regalo.", "m", cerca("patio", P(x=0, y=0, ang=-90, cara="feliz", brazos="jarra", **ESPOSO7))),
    ("Me ofendí tanto que lo llevé a la veterinaria.", "f", dict(lugar="vet", a=[P(x=-2.0, y=-0.5, ang=0, camina=1, dx=1.2, cara="enojado", **LUPITA), D(x=-1.0, y=-1.4, ang=0, camina=1, dx=1.2, **MAIZ), P(x=2.6, y=1.0, ang=-150, **VETROJO)])),
    ("Le conté todo, con las dos pelotas en la mano.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="triste", brazos="frente", **LUPITA))),
    ("La veterinaria agarró la pelota roja.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **VETROJO), empuje=0.2)),
    ("La puso en el pasto verde de la entrada.", "f", dict(lugar="patio", a=[P(x=0.0, y=0.0, ang=-45, cara="normal", **VETROJO)], empuje=0.2)),
    ("Y me dijo: agáchate, y mira el mundo como lo ve tu perro.", "f", cerca("patio", P(x=0, y=0, ang=-90, cara="feliz", brazos="apunta", **VETROJO), fx=("rayas",), sacude=1)),
]),
dict(slug="rojo3", badge=B(3), gancho="MI PERRO ODIA EL REGALO QUE LE DI", clave=("rojo", "azul", "amarillo", "colores"), titulo="Mi perro odia el regalo que le di 🎁", tomas=[
    ("La veterinaria me iba a enseñar cómo ve el mundo mi perro.", "f", cerca("patio", P(x=0, y=0, ang=-90, cara="feliz", **VETROJO))),
    ("Los perros no ven en blanco y negro.", "f", cerca("patio", D(x=0, y=0, ang=-90, cara="normal", **MAIZ))),
    ("Pero solo tienen dos tipos de conos en los ojos.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **VETROJO), txt="2 CONOS")),
    ("Ven bien el azul y el amarillo.", "f", cerca("patio", D(x=0, y=0, ang=-90, cara="feliz", **MAIZ), txt="AZUL Y AMARILLO")),
    ("Pero el rojo y el verde se les confunden.", "f", dict(lugar="patio", a=[D(x=-0.5, y=-0.5, ang=-45, cara="sorpresa", **MAIZ)], fx=("nocturna",), txt="ROJO = ¿?")),
    ("Una pelota roja en el pasto es casi invisible para ellos.", "f", dict(lugar="patio", a=[O("pelota", 0.9, -1.2), D(x=-0.4, y=-0.6, ang=-30, cara="sorpresa", **MAIZ)], txt="¡INVISIBLE!", empuje=0.3)),
    ("Gasté ochocientos pesos en una pelota que no ve.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="triste", **LUPITA), txt="$899")),
    ("Mi esposo no ha dejado de burlarse.", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **ESPOSO7))),
    ("Pero ya encontré qué hacer con la pelota roja.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", **LUPITA), fx=("chispas",))),
    ("Se la regalé a mi esposo, para que juegue él.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="sorpresa", **ESPOSO7), fx=("rayas",))),
    ("Y Maíz ahora tiene tres pelotas: todas azules.", "f", dict(lugar="patio", a=[D(x=0.0, y=-0.5, ang=-45, cara="feliz", brinco=1, collar=(0.2, 0.4, 0.95), **MAIZ), P(x=-1.5, y=0.4, ang=-45, cara="feliz", brazos="arriba", **LUPITA)], fx=("corazones",), dur=1.6)),
]),
# ================= 8. DETECTÓ LO DEL ABUELO (habilidad rara) =================
dict(slug="abuelo1", badge=B(1), gancho="MI PERRA NO DEJABA DE OLER A MI ABUELO", clave=("oler", "abuelo", "boca", "Negra"), titulo="Mi perra no dejaba de oler a mi abuelo… y descubrió algo 👃", tomas=[
    ("Mi perra le olía la boca a mi abuelo y le lloraba.", "m", dict(lugar="sala", a=[P(x=-1.0, y=0.4, ang=-45, cara="sorpresa", **DONPEPE), D(x=0.0, y=-0.5, z=0.3, ang=150, cara="triste", **NEGRA)], fx=("rayas",), sacude=1)),
    ("Negra lleva once años con mi abuelo Pepe.", "m", dict(lugar="fachada", a=[P(x=1.2, y=-0.6, ang=-45, cara="feliz", **DONPEPE), D(x=2.4, y=-1.4, ang=-45, cara="feliz", **NEGRA)])),
    ("Duerme a los pies de su cama, todas las noches.", "m", dict(lugar="recamara", noche=True, a=[D(x=-1.6, y=0.8, z=1.25, s=0.45, ang=-60, cara="cerrados", mueve=0, **NEGRA)])),
    ("Pero desde hace una semana estaba rarísima.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="triste", **NEGRA))),
    ("Le olía la boca y las manos.", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="sorpresa", **DONPEPE))),
    ("Lo seguía hasta el baño.", "m", dict(lugar="bano", a=[P(x=0.2, y=0.0, ang=-30, cara="normal", **DONPEPE), D(x=1.4, y=-1.0, ang=150, cara="triste", **NEGRA)])),
    ("Mi abuelo decía: déjala, ya está viejita.", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **DONPEPE))),
    ("Un domingo, comimos todos en la cocina.", "m", dict(lugar="cocina", a=[P(x=-1.5, y=0.0, ang=-30, cara="feliz", **DONPEPE), P(x=0.5, y=-1.0, ang=150, cara="feliz", **RODRIGO), D(x=-0.5, y=-1.8, ang=90, cara="triste", **NEGRA)])),
    ("De repente, Negra empezó a ladrar y a rascarle la pierna.", "m", cerca("cocina", D(x=0, y=0, ang=-90, cara="enojado", brinco=1, **NEGRA), fx=("rayas",), sacude=1, txt="¡GUAU GUAU!")),
    ("Mi abuelo se rió, y se puso de pie.", "m", cerca("cocina", P(x=0, y=0, ang=-90, cara="feliz", **DONPEPE))),
    ("Y en ese momento, se desplomó en el piso.", "m", dict(lugar="cocina", a=[P(x=-1.0, y=-0.5, ang=-45, cara="cerrados", **DONPEPE), D(x=0.0, y=-1.5, ang=150, cara="triste", **NEGRA)], fx=("rojo", "rayas"), sacude=1)),
]),
dict(slug="abuelo2", badge=B(2), gancho="MI PERRA NO DEJABA DE OLER A MI ABUELO", clave=("ambulancia", "azúcar", "doctora", "Negra"), titulo="Mi perra no dejaba de oler a mi abuelo… y descubrió algo 👃", tomas=[
    ("Mi abuelo se desmayó justo cuando mi perra no dejaba de ladrarle.", "m", dict(lugar="cocina", a=[P(x=-1.0, y=-0.5, ang=-45, cara="cerrados", **DONPEPE), D(x=0.0, y=-1.5, ang=150, cara="enojado", **NEGRA)], fx=("rojo",))),
    ("Llamé a la ambulancia.", "m", cerca("cocina", P(x=0, y=0, ang=-90, cara="grita", brazos="frente", **RODRIGO), txt="911")),
    ("Negra no se separó de él ni un segundo.", "m", cerca("cocina", D(x=0, y=0, ang=-90, cara="triste", mueve=0, **NEGRA))),
    ("Llegaron en diez minutos.", "n", dict(lugar="calle", a=[O("ambulancia", -6, -1.1, s=0.8, dx=5)], fx=("rayas",))),
    ("En el hospital lo revisó una doctora.", "f", dict(lugar="hospital", a=[P(x=0.0, y=0.0, ang=-45, cara="normal", brazos="frente", **DOCTORA), P(x=1.6, y=-0.8, ang=-120, cara="triste", **RODRIGO)])),
    ("Tenía el azúcar muy bajo.", "f", cerca("hospital", P(x=0, y=0, ang=-90, cara="normal", **DOCTORA), fx=("rojo",), txt="AZÚCAR BAJA")),
    ("Nadie sabía que mi abuelo tenía diabetes.", "m", cerca("hospital", P(x=0, y=0, ang=-90, cara="sorpresa", **RODRIGO))),
    ("Ni él mismo.", "m", cerca("hospital", P(x=0, y=0, ang=-90, cara="triste", **DONPEPE))),
    ("La doctora me preguntó: ¿alguien notó algo raro esta semana?", "f", cerca("hospital", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **DOCTORA))),
    ("Le dije: solo la perra, que no dejaba de olerlo.", "m", cerca("hospital", P(x=0, y=0, ang=-90, cara="normal", **RODRIGO))),
    ("Y la doctora se quedó callada, y luego dijo: tráigame a esa perra.", "f", cerca("hospital", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="apunta", **DOCTORA), fx=("rayas",), sacude=1)),
]),
dict(slug="abuelo3", badge=B(3), gancho="MI PERRA NO DEJABA DE OLER A MI ABUELO", clave=("olor", "aliento", "sudor", "Negra"), titulo="Mi perra no dejaba de oler a mi abuelo… y descubrió algo 👃", tomas=[
    ("La doctora quería conocer a la perra que olió la enfermedad de mi abuelo.", "f", cerca("hospital", P(x=0, y=0, ang=-90, cara="feliz", **DOCTORA))),
    ("Le explicó todo a mi abuelo.", "f", dict(lugar="hospital", a=[P(x=0.0, y=0.0, ang=-45, cara="feliz", brazos="frente", **DOCTORA), P(x=1.6, y=-0.8, ang=-120, cara="normal", **DONPEPE)])),
    ("Cuando el azúcar cambia, el cuerpo suelta un olor distinto.", "f", cerca("hospital", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **DOCTORA), txt="OLOR DISTINTO")),
    ("Nosotros no lo notamos. Los perros sí.", "f", cerca("sala", D(x=0, y=0, ang=-90, cara="normal", cab=0.2, **NEGRA), txt="ELLOS SÍ")),
    ("Lo huelen en el aliento y en el sudor.", "f", cerca("sala", D(x=0, y=0, ang=-90, cara="feliz", **NEGRA))),
    ("Hay perros que avisan cuando el azúcar se sale de rango.", "f", dict(lugar="calle", a=[D(x=0.0, y=-1.0, ang=-45, cara="feliz", collar=(0.2, 0.5, 0.9), **NEGRA)], txt="PERROS DE ALERTA")),
    ("Negra lo hizo sola, sin que nadie le enseñara.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="feliz", **NEGRA), fx=("chispas",))),
    ("Mi abuelo ya está bien, con su tratamiento.", "m", dict(lugar="fachada", a=[P(x=1.2, y=-0.6, ang=-45, cara="feliz", **DONPEPE)], fx=("chispas",))),
    ("Y cada vez que Negra le huele la boca, se checa el azúcar.", "m", dict(lugar="sala", a=[P(x=-1.0, y=0.4, ang=-45, cara="feliz", brazos="frente", **DONPEPE), D(x=0.0, y=-0.5, ang=150, cara="feliz", **NEGRA)])),
    ("Dice que es la doctora más barata del mundo.", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **DONPEPE))),
    ("Le paga con una croqueta extra cada mañana.", "m", dict(lugar="cocina", a=[O("plato", -1.0, -1.5), D(x=-2.0, y=-1.5, ang=0, cara="feliz", collar=ORO, **NEGRA), P(x=0.2, y=-0.2, ang=-150, cara="feliz", **DONPEPE)], fx=("corazones",), dur=1.6)),
]),
# ================= 9. ESPERA AFUERA DEL HOSPITAL (drama) =================
dict(slug="hospital1", badge=B(1), gancho="ESTE PERRO LLEVA 8 DÍAS AFUERA DEL HOSPITAL", clave=("hospital", "8 días", "esperando", "Toby"), titulo="Este perro lleva 8 días esperando afuera del hospital 🏥", tomas=[
    ("Este perro lleva ocho días sentado afuera del hospital, y no se mueve.", "f", dict(lugar="hospital", a=[D(x=0.0, y=-0.5, ang=-45, cara="triste", mueve=0, **TOBY)], fx=("lluvia",), txt="8 DÍAS")),
    ("Yo soy enfermera y lo veo cada mañana.", "f", cerca("hospital", P(x=0, y=0, ang=-90, cara="triste", **ENFERMERA))),
    ("Llueva o haga frío, ahí está.", "f", dict(lugar="hospital", noche=True, a=[D(x=0.0, y=-0.5, ang=-45, cara="triste", mueve=0, **TOBY)], fx=("lluvia",))),
    ("El señor del café le da pan.", "m", dict(lugar="hospital", a=[P(x=-1.2, y=-0.4, ang=-30, cara="feliz", brazos="frente", **CAFETERO), D(x=0.2, y=-1.0, ang=150, cara="normal", **TOBY)])),
    ("Pero apenas come.", "m", cerca("hospital", D(x=0, y=0, ang=-90, cara="triste", mueve=0, **TOBY))),
    ("Cada vez que se abre la puerta, levanta la cabeza.", "f", cerca("hospital", D(x=0, y=0, ang=-90, cara="sorpresa", cab=0.2, **TOBY), empuje=0.2)),
    ("Y cuando no es quien espera, se vuelve a echar.", "f", cerca("hospital", D(x=0, y=0, ang=-90, cara="triste", mueve=0, **TOBY))),
    ("Seguridad lo quiso correr dos veces.", "m", dict(lugar="hospital", a=[P(x=1.5, y=-0.5, ang=-150, cara="enojado", brazos="apunta", **POLI5), D(x=0.0, y=-1.0, ang=-30, cara="triste", **TOBY)])),
    ("Y las dos veces regresó.", "f", dict(lugar="hospital", noche=True, a=[D(x=-2.0, y=-1.0, ang=0, camina=1, dx=2, cara="triste", **TOBY)], fx=("lluvia",))),
    ("Hoy decidí averiguar a quién espera.", "f", cerca("hospital", P(x=0, y=0, ang=-90, cara="enojado", brazos="frente", **ENFERMERA))),
    ("Revisé quién entró hace ocho días… y encontré un nombre.", "f", cerca("hospital", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="arriba", **ENFERMERA), fx=("rojo",), sacude=1, txt="TERAPIA INTENSIVA")),
]),
dict(slug="hospital2", badge=B(2), gancho="ESTE PERRO LLEVA 8 DÍAS AFUERA DEL HOSPITAL", clave=("Don Luis", "olor", "camisa", "Toby"), titulo="Este perro lleva 8 días esperando afuera del hospital 🏥", tomas=[
    ("Descubrí a quién espera el perro que lleva ocho días afuera del hospital.", "f", cerca("hospital", P(x=0, y=0, ang=-90, cara="sorpresa", **ENFERMERA))),
    ("A Don Luis, un señor que llegó en ambulancia.", "f", dict(lugar="calle", a=[O("ambulancia", -6, -1.1, s=0.8, dx=5)], fx=("rayas",))),
    ("Ese día, Toby corrió detrás de la ambulancia diez cuadras.", "f", dict(lugar="calle", a=[D(x=-3.0, y=-1.0, ang=0, camina=1, dx=5, cara="triste", **TOBY)], fx=("rayas",))),
    ("Don Luis vive solo. Toby es su única familia.", "m", dict(lugar="sala", a=[P(x=-1.0, y=0.3, ang=-45, cara="feliz", **DONLUIS), D(x=0.6, y=-1.0, ang=-45, cara="feliz", **TOBY)], fx=("corazones",))),
    ("Fui a verlo a su cuarto.", "f", dict(lugar="recamara", a=[P(x=1.2, y=-1.0, ang=150, cara="normal", **ENFERMERA)])),
    ("Estaba muy débil y casi no hablaba.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="cerrados", **DONLUIS))),
    ("Le dije: su perro está afuera.", "f", cerca("recamara", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **ENFERMERA))),
    ("Y por primera vez en ocho días, abrió los ojos.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="sorpresa", **DONLUIS), fx=("chispas",))),
    ("Me pidió: llévale mi camisa, para que sepa que sigo aquí.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="triste", brazos="frente", **DONLUIS))),
    ("Bajé con la camisa y se la puse enfrente a Toby.", "f", dict(lugar="hospital", a=[P(x=-1.0, y=-0.4, ang=-30, cara="feliz", brazos="frente", **ENFERMERA), D(x=0.3, y=-1.0, ang=150, cara="triste", **TOBY)])),
    ("Y Toby hizo algo que hizo llorar a todo el hospital.", "f", cerca("hospital", D(x=0, y=0, ang=-90, cara="sorpresa", **TOBY), fx=("rayas",), sacude=1)),
]),
dict(slug="hospital3", badge=B(3), gancho="ESTE PERRO LLEVA 8 DÍAS AFUERA DEL HOSPITAL", clave=("olor", "cerebro", "Emory", "Toby"), titulo="Este perro lleva 8 días esperando afuera del hospital 🏥", tomas=[
    ("Le di al perro la camisa de su dueño enfermo.", "f", cerca("hospital", D(x=0, y=0, ang=-90, cara="sorpresa", **TOBY))),
    ("La olió, y movió la cola por primera vez en ocho días.", "f", cerca("hospital", D(x=0, y=0, ang=-90, cara="feliz", **TOBY), fx=("corazones",))),
    ("Y luego se comió todo el pan del señor del café.", "m", dict(lugar="hospital", a=[P(x=-1.2, y=-0.4, ang=-30, cara="feliz", brazos="arriba", **CAFETERO), D(x=0.2, y=-1.0, ang=150, cara="feliz", **TOBY)], fx=("chispas",))),
    ("En la Universidad Emory estudiaron el cerebro de perros.", "f", dict(lugar="vet", a=[D(x=0.0, y=-0.5, ang=-45, cara="normal", **TOBY)], txt="UNIVERSIDAD EMORY")),
    ("Su cerebro responde más fuerte al olor de su gente que al de extraños.", "f", cerca("hospital", D(x=0, y=0, ang=-90, cara="feliz", **TOBY), txt="SU OLOR FAVORITO")),
    ("Para Toby, esa camisa era Don Luis.", "f", cerca("hospital", P(x=0, y=0, ang=-90, cara="triste", **ENFERMERA))),
    ("Cada día le bajé una prenda nueva.", "f", dict(lugar="hospital", a=[P(x=-1.0, y=-0.4, ang=-30, cara="feliz", brazos="frente", **ENFERMERA), D(x=0.3, y=-1.0, ang=150, cara="feliz", **TOBY)])),
    ("Y Don Luis empezó a mejorar.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="feliz", **DONLUIS), fx=("chispas",))),
    ("Tres semanas después, se abrió la puerta del hospital.", "n", dict(lugar="hospital", a=[P(x=-1.5, y=0.5, ang=-45, camina=1, dx=1.0, dy=-0.5, cara="feliz", **DONLUIS)], empuje=0.2)),
    ("Toby corrió como nunca y casi lo tumba.", "m", dict(lugar="hospital", a=[P(x=-0.5, y=0.0, ang=-45, cara="feliz", brazos="arriba", **DONLUIS), D(x=0.6, y=-0.8, ang=150, brinco=1, cara="feliz", **TOBY)], fx=("corazones",), sacude=1)),
    ("Hoy los dos me saludan desde su ventana.", "f", dict(lugar="fachada", a=[P(x=1.0, y=-0.4, ang=-45, cara="feliz", brazos="arriba", **DONLUIS), D(x=2.3, y=-1.3, ang=-45, cara="feliz", brinco=1, collar=ORO, **TOBY), P(x=-0.6, y=0.2, ang=-45, cara="feliz", **ENFERMERA)], fx=("corazones",), dur=1.6)),
]),
# ================= 10. VIRAL EN OTRA CIUDAD (misterio) =================
dict(slug="viral1", badge=B(1), gancho="VI A MI PERRO PERDIDO EN UN VIDEO VIRAL", clave=("video", "viral", "Pancho", "ciudad"), titulo="Vi a mi perro perdido en un video viral… en otra ciudad 📱", tomas=[
    ("Mi perro se perdió hace tres meses… y anoche lo vi en un video viral.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="grita", brazos="frente", **MATEO), noche=True, fx=("rayas",), sacude=1, txt="¡ES PANCHO!")),
    ("El video tenía dos millones de vistas.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="sorpresa", **MATEO), noche=True, txt="2,000,000")),
    ("Un perro subía solo a un camión.", "n", dict(lugar="calle", a=[O("trailer", -1.0, -1.0, s=0.6), D(x=1.5, y=-2.2, ang=90, camina=1, dy=0.8, cara="feliz", **PANCHO)])),
    ("Era Pancho. Su mancha blanca, su oreja chueca.", "m", cerca("calle", D(x=0, y=0, ang=-90, cara="feliz", **PANCHO), fx=("chispas",))),
    ("Pero era de otra ciudad, a ochocientos kilómetros.", "m", dict(lugar="carretera", a=[O("carro", -4.0, -0.7, s=0.7, dx=6)], fx=("rayas",), txt="800 KM")),
    ("¿Cómo llegó hasta allá?", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="triste", **MATEO), noche=True)),
    ("Mi hermana dijo: ni lo pienses, es otro perro.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="normal", brazos="jarra", **HERMANA))),
    ("Pero yo compré un boleto de camión esa misma noche.", "m", dict(lugar="calle", noche=True, a=[P(x=-1.0, y=-1.0, ang=0, camina=1, dx=1.5, cara="enojado", **MATEO)], txt="BOLETO")),
    ("Busqué la ruta del video.", "m", dict(lugar="calle", a=[P(x=-1.0, y=-1.0, ang=-30, cara="normal", **MATEO), O("trailer", 2.0, 1.0, s=0.6, ang=180)])),
    ("Encontré al chofer.", "m", dict(lugar="calle", a=[P(x=-1.0, y=-1.0, ang=0, cara="normal", **MATEO), P(x=1.0, y=-1.0, ang=180, cara="normal", **CHOFER)])),
    ("Le enseñé la foto, y me dijo: ese perro ya tiene dueño.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="malo", brazos="apunta", **CHOFER), fx=("rojo",), sacude=1)),
]),
dict(slug="viral2", badge=B(2), gancho="VI A MI PERRO PERDIDO EN UN VIDEO VIRAL", clave=("dueño", "chofer", "refugio", "microchip"), titulo="Vi a mi perro perdido en un video viral… en otra ciudad 📱", tomas=[
    ("El chofer del video viral me dijo que mi perro ya tenía dueño.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="malo", **CHOFER))),
    ("Le dije: yo soy su dueño.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="enojado", brazos="frente", **MATEO))),
    ("Él se cruzó de brazos y dijo: demuéstralo.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="enojado", brazos="jarra", **CHOFER))),
    ("En eso, Pancho bajó del camión.", "n", dict(lugar="calle", a=[O("trailer", -1.0, 1.0, s=0.6), D(x=1.5, y=-0.5, ang=-90, camina=1, dy=-1.0, cara="feliz", **PANCHO)])),
    ("Me miró… y pasó de largo.", "m", dict(lugar="calle", a=[D(x=-1.0, y=-1.0, ang=0, camina=1, dx=2.5, cara="normal", **PANCHO), P(x=1.5, y=-0.4, ang=150, cara="triste", **MATEO)])),
    ("Sentí que se me rompía el corazón.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="triste", **MATEO), fx=("lluvia",))),
    ("El chofer sonrió: ¿ves? No te conoce.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="malo", **CHOFER))),
    ("Entonces me acordé de algo.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="sorpresa", **MATEO), fx=("chispas",))),
    ("Cuando Pancho era cachorro, le pusimos un microchip.", "m", dict(lugar="vet", a=[D(x=0.3, y=-0.5, s=0.4, ang=-45, cara="feliz", **PANCHO), P(x=1.6, y=0.2, ang=-150, cara="feliz", **HERMANA)], txt="MICROCHIP")),
    ("Fuimos al refugio de la ciudad a que lo escanearan.", "m", dict(lugar="vet", a=[P(x=-1.5, y=-0.5, ang=0, camina=1, dx=1.0, cara="normal", **MATEO), P(x=-0.2, y=0.8, ang=-30, cara="malo", **CHOFER), P(x=2.4, y=1.0, ang=-150, cara="normal", **REFUGIO)])),
    ("Y la encargada miró la pantalla y dijo: este número… no está a tu nombre.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **REFUGIO), fx=("rojo", "rayas"), sacude=1, txt="¿¡NO ES TUYO!?")),
]),
dict(slug="viral3", badge=B(3), gancho="VI A MI PERRO PERDIDO EN UN VIDEO VIRAL", clave=("microchip", "arroz", "registro", "Pancho"), titulo="Vi a mi perro perdido en un video viral… en otra ciudad 📱", tomas=[
    ("El microchip de mi perro no estaba a mi nombre.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="sorpresa", **REFUGIO), txt="¿¡NO ES TUYO!?")),
    ("Estaba a nombre de mi hermana.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="feliz", **REFUGIO))),
    ("Ella mostró los papeles por video.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **HERMANA), txt="REGISTRO")),
    ("El microchip es del tamaño de un grano de arroz.", "f", cerca("vet", D(x=0, y=0, ang=-90, cara="feliz", **PANCHO), txt="GRANO DE ARROZ")),
    ("Solo guarda un número que lleva a los datos del dueño.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **REFUGIO), txt="1 NÚMERO")),
    ("Si los datos no están al día, no sirve.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="apunta", **REFUGIO))),
    ("El chofer confesó que se lo quedó.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="triste", **CHOFER))),
    ("Y ahí fue cuando Pancho me olió la mano.", "m", dict(lugar="vet", a=[D(x=0.2, y=-0.8, ang=150, cara="sorpresa", **PANCHO), P(x=1.4, y=-0.2, ang=-150, cara="normal", **MATEO)], empuje=0.2)),
    ("Se le paró la cola, y brincó a mis brazos llorando.", "m", dict(lugar="vet", a=[P(x=0.5, y=-0.3, ang=-45, cara="feliz", brazos="carga", **MATEO), D(x=0.8, y=-0.5, z=1.8, s=0.45, ang=-45, cara="feliz", **PANCHO)], fx=("corazones",), sacude=1)),
    ("Volvimos a casa en el mismo camión.", "m", dict(lugar="carretera", a=[O("trailer", -2.0, 0.0, s=0.6, dx=4)], fx=("chispas",))),
    ("Ahora Pancho tiene su chip al día, y un nuevo video viral: el del regreso.", "m", dict(lugar="fachada", a=[D(x=2.2, y=-1.2, ang=-45, cara="feliz", brinco=1, collar=ORO, **PANCHO), P(x=0.8, y=-0.4, ang=-45, cara="feliz", brazos="arriba", **MATEO), P(x=-0.6, y=0.0, ang=-45, cara="feliz", **HERMANA)], fx=("corazones",), dur=1.6)),
]),
]
for h in SAGAS:
    t = h["tomas"]
    if not h["slug"].endswith("3"):
        n = int(h["slug"][-1]) + 1; prev = dict(t[-1][2]); prev["dur"] = 0.9; prev["fx"] = tuple(prev.get("fx", ())) + ("rayas",)
        t.append((f"Parte {'dos' if n == 2 else 'tres'}, mañana.", "m", prev, f"¿QUÉ PASARÁ? PARTE {n} MAÑANA"))
    h["meta"] = 25.0
    h["vel"] = VEL.get(h["slug"], 1.12)
HISTORIAS = SAGAS
