# Tanda 2 (11 dic 2026): 5 sagas con gancho fuerte. Personajes propios por saga; escenarios reciclados.
from sagas3d import P, D, O, cerca
B = lambda n: f"PARTE {n}"
# ---- personajes ----
LALO = dict(tipo="h", ropa=(0.5, 0.3, 0.7), pant=(0.2, 0.2, 0.28), piel=1, pelo=(0.1, 0.07, 0.05))
VECINO = dict(tipo="h", ropa=(0.2, 0.35, 0.25), pant=(0.25, 0.2, 0.15), piel=0, bigote=True, pelo=(0.3, 0.2, 0.1))
POLI = dict(tipo="h", ropa=(0.12, 0.18, 0.35), pant=(0.1, 0.12, 0.2), gorra=(0.1, 0.15, 0.3), piel=2)
ROCKY = dict(c=(0.55, 0.4, 0.25), c2=(0.15, 0.12, 0.1), orejas="paradas")
MAMA = dict(tipo="m", ropa=(0.85, 0.2, 0.3), piel=2, pelo=(0.08, 0.06, 0.05))
TEO = dict(tipo="h", s=0.85, ropa=(0.5, 0.52, 0.55), pant=(0.2, 0.3, 0.5), piel=2, pelo=(0.08, 0.06, 0.05))
NOVIO = dict(tipo="h", ropa=(0.85, 0.78, 0.6), pant=(0.4, 0.3, 0.2), lentes=True, bigote=True, piel=0, pelo=(0.4, 0.3, 0.2))
LUNA = dict(c=(0.16, 0.16, 0.18), c2=(0.35, 0.35, 0.38))
NOV2 = dict(tipo="h", ropa=(0.12, 0.12, 0.14), corbata=(0.95, 0.95, 0.95), pant=(0.1, 0.1, 0.12), piel=1, pelo=(0.1, 0.07, 0.05))
NOVIA = dict(tipo="m", ropa=(0.98, 0.98, 0.98), piel=0, pelo=(0.6, 0.35, 0.15))
CURA = dict(tipo="h", ropa=(0.1, 0.1, 0.1), corbata=(0.97, 0.97, 0.97), canas=True, piel=0)
VETB = dict(tipo="h", bata=True, pant=(0.3, 0.5, 0.75), piel=2, bigote=True, pelo=(0.05, 0.05, 0.05))
PADRINO = dict(c=(0.96, 0.95, 0.9), c2=(0.85, 0.8, 0.7), collar=(0.1, 0.1, 0.1))
CARLA = dict(tipo="m", ropa=(0.95, 0.8, 0.2), piel=0, pelo=(0.9, 0.75, 0.35))
VETC = dict(tipo="m", ropa=(0.4, 0.75, 0.7), piel=1, pelo=(0.1, 0.07, 0.05))
NIEVE = dict(c=(0.55, 0.55, 0.6), c2=(0.95, 0.95, 0.97), orejas="paradas", s=0.45)
AZUL, CAFE = (0.25, 0.55, 0.95), (0.4, 0.25, 0.1)
RUBEN = dict(tipo="h", ropa=(0.55, 0.75, 0.9), canas=True, lentes=True, piel=1)
TERE = dict(tipo="s", ropa=(0.3, 0.6, 0.35), piel=1, pelo=(0.15, 0.1, 0.08))
PADRE = dict(tipo="h", ropa=(0.08, 0.08, 0.1), corbata=(0.97, 0.97, 0.97), piel=2, pelo=(0.05, 0.05, 0.05))
VETD = dict(tipo="h", bata=True, pant=(0.6, 0.3, 0.3), piel=0, lentes=True, canas=True)
BASEN = dict(c=(0.78, 0.45, 0.2), c2=(0.96, 0.94, 0.9), orejas="paradas")
VEC3 = dict(tipo="m", ropa=(0.9, 0.5, 0.2), piel=0, pelo=(0.3, 0.15, 0.08))
VEC4 = dict(tipo="h", ropa=(0.35, 0.45, 0.6), piel=2, gorra=(0.8, 0.2, 0.2))

SAGAS = [
# ===== 1. LADRÓN EN EL CLÓSET =====
dict(slug="closet1", badge=B(1), gancho="MI PERRO LE LADRABA AL CLÓSET", clave=("clóset", "solo", "puerta", "ladraba"), titulo="Mi perro le ladraba al clóset… y yo vivo solo 🚪", tomas=[
    ("Mi perro no dejaba de ladrarle al clóset… y yo vivo solo.", "m", dict(lugar="recamara", noche=True, a=[D(x=-2.6, y=-1.6, ang=180, cara="enojado", brinco=1, **ROCKY)], sacude=1)),
    ("Eran las tres de la mañana.", "m", dict(lugar="recamara", noche=True, a=[P(x=1.0, y=-1.0, ang=-45, cara="cerrados", **LALO)], txt="3:00 AM")),
    ("Me levanté medio dormido.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="triste", **LALO), noche=True)),
    ("Le dije: ya cállate, Rocky.", "m", dict(lugar="recamara", noche=True, a=[P(x=0.8, y=-1.2, ang=180, cara="enojado", brazos="apunta", **LALO), D(x=-2.6, y=-1.6, ang=180, cara="enojado", **ROCKY)])),
    ("Pero él no se movía de ahí.", "m", cerca("recamara", D(x=0, y=0, ang=-90, cara="enojado", tiembla=1, **ROCKY), noche=True)),
    ("Tenía el pelo erizado.", "m", cerca("recamara", D(x=0, y=0, ang=-90, cara="enojado", **ROCKY), noche=True, fx=("rayas",))),
    ("Me acerqué a la puerta del clóset.", "m", dict(lugar="recamara", noche=True, a=[P(x=0.5, y=-1.5, ang=180, camina=1, dx=-1.8, cara="sorpresa", **LALO)], fx=("linterna",))),
    ("Y escuché una respiración.", "m", dict(lugar="recamara", noche=True, a=[P(x=-1.3, y=-1.5, ang=180, cara="sorpresa", **LALO)], fx=("linterna",), sacude=1)),
    ("Entonces, la puerta se abrió sola.", "n", dict(lugar="recamara", noche=True, a=[P(x=-1.3, y=-1.5, ang=-45, cara="grita", brazos="arriba", **LALO)], fx=("rayas",), sacude=1)),
]),
dict(slug="closet2", badge=B(2), gancho="MI PERRO LE LADRABA AL CLÓSET", clave=("clóset", "hombre", "vecino", "llave"), titulo="Mi perro le ladraba al clóset… y yo vivo solo 🚪", tomas=[
    ("La puerta del clóset se abrió sola a las tres de la mañana.", "m", dict(lugar="recamara", noche=True, a=[P(x=-1.3, y=-1.5, ang=-45, cara="grita", brazos="arriba", **LALO)], fx=("rayas",))),
    ("Adentro había un hombre.", "n", dict(lugar="recamara", noche=True, a=[P(x=-4.2, y=-1.6, ang=0, cara="malo", **VECINO), P(x=-1.3, y=-1.5, ang=180, cara="grita", **LALO)], fx=("linterna",), sacude=1)),
    ("Y tenía la cara de mi vecino.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="malo", **VECINO), noche=True)),
    ("Don Ernesto, el de enfrente.", "m", cerca("fachada", P(x=0, y=0, ang=-90, cara="feliz", brazos="abajo", **VECINO))),
    ("El que siempre me saludaba.", "m", dict(lugar="fachada", a=[P(x=2.6, y=-1.0, ang=-45, cara="feliz", brazos="arriba", **VECINO)])),
    ("Traía mi cartera y mi celular.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="malo", brazos="frente", **VECINO), noche=True, txt="¡MI CARTERA!")),
    ("Corrió hacia la ventana.", "n", dict(lugar="recamara", noche=True, a=[P(x=-3, y=-1, ang=90, camina=1, dy=2.5, cara="malo", **VECINO)], fx=("rayas",))),
    ("Pero Rocky fue más rápido.", "m", dict(lugar="recamara", noche=True, a=[D(x=0, y=-2.5, ang=150, camina=1, brinco=1, dx=-2, dy=2, cara="enojado", **ROCKY)], fx=("rayas",), sacude=1)),
    ("Y se le aventó encima.", "m", cerca("recamara", D(x=0, y=0, ang=-90, cara="enojado", brinco=1, **ROCKY), noche=True, sacude=1)),
]),
dict(slug="closet3", badge=B(3), gancho="MI PERRO LE LADRABA AL CLÓSET", clave=("policía", "llave", "héroe", "Rocky"), titulo="Mi perro le ladraba al clóset… y yo vivo solo 🚪", tomas=[
    ("Mi perro acorraló al ladrón que estaba en mi clóset.", "m", dict(lugar="recamara", noche=True, a=[P(x=-3.5, y=0.5, ang=-45, cara="sorpresa", brazos="arriba", **VECINO), D(x=-1.5, y=-1.0, ang=150, cara="enojado", **ROCKY)])),
    ("No lo dejó moverse ni un centímetro.", "m", cerca("recamara", D(x=0, y=0, ang=-90, cara="enojado", tiembla=1, **ROCKY), noche=True)),
    ("Yo llamé a la policía.", "m", cerca("recamara", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **LALO), noche=True, txt="911")),
    ("Llegaron en cinco minutos.", "m", dict(lugar="calle", noche=True, a=[O("carro", -6, -1.1, s=0.8, col=(0.1, 0.15, 0.35), dx=5), P(x=2.0, y=-3.0, ang=180, camina=1, dx=-1.5, **POLI)], fx=("rayas",))),
    ("Le encontraron una copia de mi llave.", "n", cerca("fachada", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **POLI), noche=True, txt="LLAVE COPIADA")),
    ("Llevaba meses entrando a mi casa.", "m", dict(lugar="sala", noche=True, a=[P(x=-1.5, y=0, ang=-45, cara="triste", **LALO)], fx=("rojo",))),
    ("Y solo Rocky se había dado cuenta.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="feliz", **ROCKY))),
    ("Los policías le dieron una medalla.", "n", dict(lugar="fachada", a=[P(x=0.8, y=-0.6, ang=-45, cara="feliz", **POLI), D(x=2.4, y=-1.4, ang=-45, cara="feliz", brinco=1, collar=(0.95, 0.8, 0.2), **ROCKY)], fx=("chispas",), txt="PERRO HÉROE")),
    ("Ahora duermo tranquilo, porque Rocky cuida la puerta.", "m", dict(lugar="recamara", noche=True, a=[D(x=-2.6, y=-1.6, ang=-30, cara="cerrados", mueve=0, collar=(0.95, 0.8, 0.2), **ROCKY)], fx=("corazones",), dur=1.6)),
]),
# ===== 2. MORDIÓ AL NOVIO DE MI MAMÁ =====
dict(slug="novio1", badge=B(1), gancho="MI PERRO MORDIÓ AL NOVIO DE MI MAMÁ", clave=("mordió", "novio", "regalar", "nunca"), titulo="Mi perro mordió al novio de mi mamá 😳", tomas=[
    ("Mi perro nunca muerde a nadie… hasta que llegó él.", "m", dict(lugar="sala", a=[D(x=-0.5, y=-1.0, ang=-30, cara="enojado", tiembla=1, **LUNA), P(x=1.6, y=0.2, ang=-120, cara="sorpresa", brazos="arriba", **NOVIO)], sacude=1)),
    ("Mi mamá llevaba tres meses saliendo con Arturo.", "m", dict(lugar="fachada", a=[P(x=1.6, y=-0.6, ang=-45, cara="feliz", **MAMA), P(x=3.0, y=-1.2, ang=-45, cara="feliz", **NOVIO)])),
    ("Un día lo invitó a cenar.", "m", dict(lugar="cocina", a=[P(x=-1.5, y=0.3, ang=-30, cara="feliz", brazos="frente", **MAMA), P(x=0.8, y=-0.8, ang=150, cara="feliz", **NOVIO)])),
    ("Luna, mi perra, no le quitaba los ojos de encima.", "m", cerca("cocina", D(x=0, y=0, ang=-90, cara="enojado", **LUNA))),
    ("Le gruñía cada vez que se acercaba a la bolsa de mi mamá.", "m", dict(lugar="sala", a=[P(x=0.6, y=0.6, ang=150, cara="normal", brazos="frente", **NOVIO), D(x=-1.0, y=-1.2, ang=0, cara="enojado", tiembla=1, **LUNA)])),
    ("Y de repente…", "m", dict(lugar="sala", a=[D(x=-1.0, y=-1.2, ang=30, cara="enojado", **LUNA)], dur=1.0)),
    ("¡Lo mordió!", "n", cerca("sala", P(x=0, y=0, ang=-90, cara="grita", brazos="arriba", **NOVIO), fx=("rayas",), sacude=1)),
    ("Mi mamá estaba furiosa.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="enojado", brazos="apunta", **MAMA), fx=("rojo",))),
    ("Dijo: mañana regalo a esa perra.", "f", dict(lugar="sala", a=[P(x=0.5, y=0.3, ang=-45, cara="enojado", brazos="apunta", **MAMA), D(x=-1.4, y=-1.4, ang=-30, cara="triste", mueve=0, **LUNA), P(x=-2.5, y=0.6, ang=-30, cara="triste", **TEO)])),
]),
dict(slug="novio2", badge=B(2), gancho="MI PERRO MORDIÓ AL NOVIO DE MI MAMÁ", clave=("regalar", "mochila", "cartera", "perra"), titulo="Mi perro mordió al novio de mi mamá 😳", tomas=[
    ("Mi mamá iba a regalar a mi perra por morder a su novio.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="triste", mueve=0, **LUNA), fx=("rojo",))),
    ("Esa noche no pude dormir.", "m", dict(lugar="recamara", noche=True, a=[P(x=1.0, y=-1.0, ang=-45, cara="triste", **TEO), D(x=-0.3, y=-1.6, ang=-30, cara="triste", mueve=0, **LUNA)])),
    ("A la mañana siguiente, Arturo regresó con flores.", "m", dict(lugar="fachada", a=[P(x=2.6, y=-1.2, ang=-45, cara="feliz", brazos="frente", **NOVIO)], fx=("chispas",))),
    ("Dejó su mochila en el sillón.", "m", dict(lugar="sala", a=[P(x=0.2, y=1.0, ang=-30, cara="feliz", **NOVIO), O("caja", 1.8, 2.8, s=0.35)])),
    ("Y Luna fue directo hacia ella.", "m", dict(lugar="sala", a=[D(x=-2.5, y=-1.5, ang=30, camina=1, dx=2.8, dy=2.0, cara="enojado", **LUNA)])),
    ("La jaló con los dientes.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="enojado", tiembla=1, **LUNA), sacude=1)),
    ("Arturo se puso pálido.", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="sorpresa", **NOVIO))),
    ("¡Deja eso, perra tonta!", "n", cerca("sala", P(x=0, y=0, ang=-90, cara="grita", brazos="apunta", **NOVIO), fx=("rayas",), sacude=1)),
    ("Y de la mochila se cayó… la cartera de mi mamá.", "m", dict(lugar="sala", a=[P(x=0.8, y=0.4, ang=-60, cara="sorpresa", brazos="arriba", **MAMA), D(x=-0.6, y=-1.0, ang=-30, cara="normal", **LUNA)], txt="¡SU CARTERA!", sacude=1)),
]),
dict(slug="novio3", badge=B(3), gancho="MI PERRO MORDIÓ AL NOVIO DE MI MAMÁ", clave=("ladrón", "estafa", "Luna", "heroína"), titulo="Mi perro mordió al novio de mi mamá 😳", tomas=[
    ("En la mochila del novio de mi mamá estaba su cartera.", "m", cerca("sala", P(x=0, y=0, ang=-90, cara="sorpresa", **MAMA), txt="¡SU CARTERA!")),
    ("Y también sus tarjetas, y las de otras tres mujeres.", "m", dict(lugar="sala", a=[P(x=-0.8, y=0.3, ang=-45, cara="sorpresa", **MAMA), P(x=1.4, y=-0.8, ang=-45, cara="triste", **TEO)], txt="4 CARTERAS")),
    ("Arturo intentó salir corriendo.", "n", dict(lugar="fachada", a=[P(x=2.0, y=-1.0, ang=-90, camina=1, dy=-1.6, cara="sorpresa", **NOVIO)], fx=("rayas",))),
    ("Pero Luna se le paró enfrente.", "m", dict(lugar="fachada", a=[P(x=2.0, y=-1.6, ang=-90, cara="sorpresa", brazos="arriba", **NOVIO), D(x=2.0, y=-3.0, ang=90, cara="enojado", tiembla=1, **LUNA)], sacude=1)),
    ("Los vecinos llamaron a la policía.", "m", dict(lugar="calle", a=[P(x=-1.5, y=1.8, ang=-45, cara="sorpresa", **VEC3), P(x=1.5, y=1.8, ang=-45, cara="enojado", brazos="apunta", **VEC4)])),
    ("Resultó que estafaba a mujeres en toda la ciudad.", "m", cerca("calle", P(x=0, y=0, ang=-90, cara="triste", **NOVIO), txt="ESTAFADOR")),
    ("Mi mamá abrazó a Luna y le pidió perdón.", "f", dict(lugar="sala", a=[P(x=-0.4, y=0.2, ang=-45, cara="triste", brazos="carga", **MAMA), D(x=0.6, y=-1.0, ang=-45, cara="feliz", **LUNA)], fx=("corazones",))),
    ("Los perros sienten cuando alguien no es de confianza.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="feliz", **LUNA))),
    ("Ahora Luna escoge a quién dejamos entrar a la casa.", "m", dict(lugar="fachada", a=[D(x=2.4, y=-1.2, ang=-45, cara="feliz", brinco=1, collar=(0.95, 0.8, 0.2), **LUNA), P(x=0.8, y=-0.4, ang=-45, cara="feliz", **MAMA), P(x=-0.6, y=0.0, ang=-45, cara="feliz", **TEO)], fx=("corazones",), dur=1.6)),
]),
# ===== 3. LA BODA =====
dict(slug="boda1", badge=B(1), gancho="SE TRAGÓ LOS ANILLOS EN MI BODA", clave=("anillos", "tragó", "boda", "200"), titulo="Mi perro se tragó los anillos en mi boda 💍", tomas=[
    ("Mi perro llevaba los anillos… y se los tragó frente a doscientos invitados.", "m", cerca("patio", D(x=0, y=0, ang=-90, cara="feliz", **PADRINO), fx=("rayas",), txt="¡GULP!")),
    ("Era el día de mi boda.", "m", dict(lugar="patio", a=[P(x=-0.8, y=0.6, ang=-45, cara="feliz", **NOV2), P(x=0.6, y=0.0, ang=-45, cara="feliz", **NOVIA), P(x=-0.2, y=2.2, ang=-60, **CURA)], fx=("chispas",))),
    ("Mi perro Copito era el encargado de los anillos.", "m", dict(lugar="patio", a=[D(x=-3.5, y=-2.0, ang=20, camina=1, dx=3, dy=1.2, cara="feliz", **PADRINO), O("caja", -2.2, -2.0, z=1.35, s=0.18, dx=3, dy=1.2)])),
    ("Caminó por el pasillo y todos aplaudieron.", "m", dict(lugar="patio", a=[D(x=-1.0, y=-1.0, ang=20, camina=1, dx=1.2, cara="feliz", **PADRINO), P(x=-3.5, y=1.5, ang=-30, cara="feliz", brazos="arriba", **VEC3), P(x=3.0, y=1.8, ang=-120, cara="feliz", brazos="arriba", **VEC4)], fx=("corazones",))),
    ("El padre dijo: los anillos, por favor.", "n", cerca("patio", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **CURA))),
    ("Y Copito abrió la boca…", "m", cerca("patio", D(x=0, y=0, ang=-90, cara="sorpresa", **PADRINO), empuje=0.2)),
    ("¡Y se los tragó!", "m", cerca("patio", D(x=0, y=0, ang=-90, cara="feliz", **PADRINO), fx=("rayas",), sacude=1, txt="¡GULP!")),
    ("Mi novia se puso a llorar.", "f", cerca("patio", P(x=0, y=0, ang=-90, cara="triste", **NOVIA))),
    ("Y el padre preguntó: ¿y ahora qué hacemos?", "n", dict(lugar="patio", a=[P(x=-0.8, y=0.6, ang=-45, cara="sorpresa", **NOV2), P(x=0.6, y=0.0, ang=-45, cara="triste", **NOVIA), P(x=-0.2, y=2.2, ang=-60, cara="sorpresa", brazos="arriba", **CURA), D(x=1.8, y=-1.4, ang=-45, cara="feliz", **PADRINO)])),
]),
dict(slug="boda2", badge=B(2), gancho="SE TRAGÓ LOS ANILLOS EN MI BODA", clave=("anillos", "veterinario", "vestidos", "radiografía"), titulo="Mi perro se tragó los anillos en mi boda 💍", tomas=[
    ("Mi perro se tragó los anillos a mitad de mi boda.", "m", cerca("patio", D(x=0, y=0, ang=-90, cara="feliz", **PADRINO), txt="¡GULP!")),
    ("Salimos corriendo al veterinario.", "m", dict(lugar="calle", a=[O("carro", -6, -1.1, s=0.8, col=(0.97, 0.97, 0.97), dx=8)], fx=("rayas",))),
    ("Yo de traje, mi novia de vestido.", "m", dict(lugar="vet", a=[P(x=-2.5, y=-1, ang=0, camina=1, dx=2, cara="sorpresa", **NOV2), P(x=-3.3, y=0.2, ang=0, camina=1, dx=2, cara="triste", **NOVIA), D(x=-1.4, y=-1.8, ang=0, camina=1, dx=2, cara="feliz", **PADRINO)])),
    ("El veterinario no lo podía creer.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="sorpresa", **VETB))),
    ("Le tomó una radiografía.", "m", dict(lugar="vet", a=[O("mesa", 0.5, 1.5, col=(0.75, 0.78, 0.82)), D(x=0.3, y=1.5, z=1.6, ang=-30, s=0.45, cara="feliz", **PADRINO), P(x=2.6, y=-0.2, ang=150, **VETB)])),
    ("Y ahí estaban los dos anillos.", "m", cerca("vet", D(x=0, y=0, ang=-90, cara="feliz", **PADRINO), txt="2 ANILLOS")),
    ("Dijo: hay que esperar a que salgan solitos.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **VETB))),
    ("Mi novia me miró y dijo…", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", **NOVIA), empuje=0.2)),
    ("¿Y si nos casamos aquí mismo?", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **NOVIA), fx=("chispas",))),
]),
dict(slug="boda3", badge=B(3), gancho="SE TRAGÓ LOS ANILLOS EN MI BODA", clave=("veterinario", "padrino", "casamos", "anillos"), titulo="Mi perro se tragó los anillos en mi boda 💍", tomas=[
    ("Mi novia quería casarse en el veterinario.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="feliz", **NOVIA))),
    ("Llamamos al padre y a los invitados.", "m", dict(lugar="calle", a=[O("carro", -6, -1.1, s=0.8, col=(0.95, 0.75, 0.2), dx=7), O("carro", -9, -1.1, s=0.8, col=(0.3, 0.6, 0.9), dx=7)])),
    ("Llegaron todos a la sala de espera.", "m", dict(lugar="vet", a=[P(x=-2.5, y=0.5, ang=-30, cara="feliz", **VEC3), P(x=-1.0, y=1.5, ang=-45, cara="feliz", **VEC4), P(x=1.8, y=1.8, ang=-60, cara="feliz", **CURA)], fx=("chispas",))),
    ("El veterinario prestó unos anillos de juguete.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="feliz", brazos="frente", **VETB), txt="ANILLOS DE JUGUETE")),
    ("Y Copito fue el padrino.", "m", dict(lugar="vet", a=[P(x=-0.8, y=0.6, ang=-45, cara="feliz", **NOV2), P(x=0.6, y=0.0, ang=-45, cara="feliz", **NOVIA), D(x=-0.2, y=-1.4, ang=-45, cara="feliz", brinco=1, **PADRINO)], fx=("corazones",))),
    ("El padre dijo: los declaro marido y mujer.", "n", cerca("vet", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **CURA), fx=("chispas",))),
    ("Dos días después, los anillos aparecieron.", "m", dict(lugar="patio", a=[D(x=0, y=-0.5, ang=-45, cara="feliz", **PADRINO)], txt="¡APARECIERON!")),
    ("Los lavamos muy, muy bien.", "m", dict(lugar="bano", a=[P(x=-0.5, y=0.2, ang=-45, cara="feliz", brazos="frente", **NOV2)], fx=("chispas",))),
    ("Y Copito sale en todas las fotos de la boda.", "m", dict(lugar="patio", a=[P(x=-0.8, y=0.6, ang=-45, cara="feliz", **NOV2), P(x=0.6, y=0.0, ang=-45, cara="feliz", **NOVIA), D(x=-0.2, y=-1.4, ang=-45, cara="feliz", **PADRINO)], fx=("corazones",), dur=1.6)),
]),
# ===== 4. OJOS AZULES =====
dict(slug="ojos1", badge=B(1), gancho="MI PERRO TENÍA LOS OJOS AZULES… Y YA NO", clave=("ojos", "azules", "café", "ciego"), titulo="Mi perro tenía los ojos azules… y ya no 👀", tomas=[
    ("Compré a mi perro por sus ojos azules… y un día amaneció con otros ojos.", "f", cerca("sala", D(x=0, y=0, ang=-90, cara="normal", ojos=CAFE, **NIEVE), fx=("rayas",), sacude=1)),
    ("Se llama Nieve.", "f", cerca("sala", D(x=0, y=0, ang=-90, cara="feliz", ojos=AZUL, **NIEVE), fx=("chispas",))),
    ("Lo escogí entre todos sus hermanitos por esos ojos.", "f", dict(lugar="patio", a=[D(x=-1.0, y=-0.5, ang=-45, ojos=AZUL, **NIEVE), D(x=0.4, y=-1.2, ang=-60, ojos=AZUL, c=(0.4, 0.35, 0.3), orejas="paradas", s=0.42), D(x=1.4, y=0.2, ang=-30, ojos=AZUL, c=(0.85, 0.85, 0.85), orejas="paradas", s=0.42), P(x=-2.6, y=0.8, ang=-30, cara="feliz", **CARLA)])),
    ("Pagué el doble porque eran azules.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="feliz", **CARLA), txt="$$$ x2")),
    ("Pero a las pocas semanas, algo cambió.", "f", dict(lugar="sala", a=[D(x=0, y=-1.0, ang=-45, cara="normal", ojos=(0.3, 0.42, 0.55), **NIEVE)])),
    ("Uno de sus ojos se veía más oscuro.", "f", cerca("sala", D(x=0, y=0, ang=-90, cara="normal", ojos=(0.3, 0.35, 0.4), **NIEVE), empuje=0.3)),
    ("Y al día siguiente, los dos.", "f", cerca("sala", D(x=0, y=0, ang=-90, cara="normal", ojos=CAFE, **NIEVE), empuje=0.3)),
    ("Me asusté muchísimo.", "f", cerca("sala", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="arriba", **CARLA), sacude=1)),
    ("¿Y si se estaba quedando ciego?", "f", dict(lugar="sala", a=[P(x=-0.8, y=0.3, ang=-45, cara="triste", **CARLA), D(x=0.8, y=-1.0, ang=-45, cara="normal", ojos=CAFE, **NIEVE)], fx=("rojo",))),
]),
dict(slug="ojos2", badge=B(2), gancho="MI PERRO TENÍA LOS OJOS AZULES… Y YA NO", clave=("ojos", "ciego", "veterinaria", "azules"), titulo="Mi perro tenía los ojos azules… y ya no 👀", tomas=[
    ("Los ojos azules de mi perro se estaban volviendo cafés.", "f", cerca("sala", D(x=0, y=0, ang=-90, cara="normal", ojos=CAFE, **NIEVE))),
    ("Lo metí al carro y salí corriendo.", "f", dict(lugar="calle", a=[O("carro", -6, -1.1, s=0.8, col=(0.95, 0.8, 0.2), dx=8)], fx=("rayas",))),
    ("En el camino le busqué en internet.", "f", cerca("calle", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="frente", **CARLA))),
    ("Y todo decía: enfermedad.", "f", cerca("calle", P(x=0, y=0, ang=-90, cara="triste", **CARLA), fx=("rojo",), txt="¿ENFERMEDAD?")),
    ("Llegamos con la veterinaria.", "f", dict(lugar="vet", a=[P(x=-2.0, y=-0.8, ang=0, camina=1, dx=1.5, brazos="carga", cara="triste", **CARLA), D(x=-1.2, y=-0.8, z=2.0, ang=0, dx=1.5, ojos=CAFE, **NIEVE), P(x=2.6, y=1.0, ang=-150, **VETC)])),
    ("Le revisó los ojos con una lucecita.", "f", dict(lugar="vet", a=[O("mesa", 0.5, 1.5, col=(0.75, 0.78, 0.82)), D(x=0.3, y=1.5, z=1.6, ang=-30, ojos=CAFE, **NIEVE), P(x=2.4, y=0.0, ang=150, brazos="frente", **VETC)], fx=("linterna",))),
    ("Se quedó callada un momento.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", **VETC), empuje=0.2)),
    ("Y luego me miró muy seria.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="enojado", **VETC), empuje=0.2)),
    ("Y dijo: tengo que decirle algo de sus ojos.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **VETC), sacude=1)),
]),
dict(slug="ojos3", badge=B(3), gancho="MI PERRO TENÍA LOS OJOS AZULES… Y YA NO", clave=("azules", "cachorros", "12 semanas", "melanina"), titulo="Mi perro tenía los ojos azules… y ya no 👀", tomas=[
    ("La veterinaria me iba a decir qué tenían los ojos de mi perro.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", **VETC))),
    ("Y se empezó a reír.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **VETC), fx=("chispas",))),
    ("Me dijo: casi todos los cachorros nacen con ojos azules.", "f", dict(lugar="vet", a=[D(x=-0.8, y=-0.6, ang=-45, ojos=AZUL, s=0.4, c=(0.85, 0.6, 0.3)), D(x=0.6, y=-1.2, ang=-60, ojos=AZUL, s=0.4, c=(0.2, 0.2, 0.22)), D(x=1.6, y=0.2, ang=-30, ojos=AZUL, s=0.4, c=(0.97, 0.97, 0.95))], txt="OJOS AZULES AL NACER")),
    ("Al nacer, sus ojos todavía no tienen pigmento.", "f", cerca("vet", D(x=0, y=0, ang=-90, ojos=AZUL, **NIEVE), txt="SIN MELANINA")),
    ("Y en sus primeras semanas, el color cambia.", "f", cerca("vet", D(x=0, y=0, ang=-90, ojos=(0.3, 0.38, 0.45), **NIEVE), empuje=0.2)),
    ("La mayoría ya tiene ojos cafés a las doce semanas.", "f", cerca("vet", D(x=0, y=0, ang=-90, ojos=CAFE, cara="feliz", **NIEVE), txt="12 SEMANAS")),
    ("Solo algunos se quedan azules para siempre.", "f", dict(lugar="patio", a=[D(x=0, y=-0.5, ang=-45, ojos=AZUL, c=(0.5, 0.5, 0.55), c2=(0.95, 0.95, 0.97), orejas="paradas")])),
    ("Me sentí tonta por haber pagado el doble.", "f", cerca("vet", P(x=0, y=0, ang=-90, cara="triste", **CARLA))),
    ("Pero Nieve sigue siendo el perro más bonito del mundo.", "f", dict(lugar="sala", a=[P(x=-0.6, y=0.2, ang=-45, cara="feliz", brazos="carga", **CARLA), D(x=0.6, y=-1.0, ang=-45, cara="feliz", ojos=CAFE, brinco=1, **NIEVE)], fx=("corazones",), dur=1.6)),
]),
# ===== 5. EL PERRO QUE NO LADRA =====
dict(slug="basenji1", badge=B(1), gancho="MI PERRO NUNCA HA LADRADO", clave=("ladrado", "ruido", "fantasma", "3"), titulo="Mi perro nunca ha ladrado… y a las 3 AM hizo esto 👻", tomas=[
    ("Mi perro nunca ha ladrado… y a las tres de la mañana hizo este ruido.", "m", dict(lugar="recamara", noche=True, a=[D(x=-1.0, y=-1.2, ang=-30, cara="sorpresa", **BASEN)], fx=("nocturna",), txt="¡AUUU-OOOO!", sacude=1)),
    ("Lo adoptamos hace un mes.", "m", dict(lugar="fachada", a=[P(x=1.6, y=-0.6, ang=-45, cara="feliz", **RUBEN), P(x=0.2, y=0.0, ang=-45, cara="feliz", **TERE), D(x=2.8, y=-1.6, ang=-45, cara="feliz", **BASEN)])),
    ("Desde el primer día, ni un solo ladrido.", "m", cerca("sala", D(x=0, y=0, ang=-90, cara="normal", **BASEN))),
    ("Pensamos que era mudo.", "m", dict(lugar="sala", a=[P(x=-1.0, y=0.3, ang=-45, cara="triste", **RUBEN), P(x=0.6, y=0.8, ang=-60, cara="triste", **TERE), D(x=0.4, y=-1.2, ang=-45, **BASEN)])),
    ("Hasta esa noche.", "m", dict(lugar="fachada", noche=True, a=[])),
    ("Mi esposa me despertó temblando.", "f", cerca("recamara", P(x=0, y=0, ang=-90, cara="sorpresa", brazos="arriba", **TERE), noche=True, sacude=1)),
    ("Se escuchaba como alguien cantando… o llorando.", "f", dict(lugar="sala", noche=True, a=[D(x=-1.0, y=-0.8, ang=-30, cara="sorpresa", **BASEN)], fx=("linterna",), txt="¿QUÉ ES ESO?")),
    ("Los vecinos prendieron las luces.", "m", dict(lugar="calle", noche=True, a=[P(x=-1.5, y=1.8, ang=-45, cara="sorpresa", **VEC3), P(x=1.5, y=1.8, ang=-45, cara="sorpresa", brazos="arriba", **VEC4)])),
    ("Y todos dijeron lo mismo: esa casa está embrujada.", "n", dict(lugar="fachada", noche=True, a=[P(x=3.0, y=-1.8, ang=150, cara="sorpresa", brazos="apunta", **VEC4)], txt="CASA EMBRUJADA", sacude=1)),
]),
dict(slug="basenji2", badge=B(2), gancho="MI PERRO NUNCA HA LADRADO", clave=("fantasma", "padre", "embrujada", "ruido"), titulo="Mi perro nunca ha ladrado… y a las 3 AM hizo esto 👻", tomas=[
    ("Los vecinos creen que mi casa está embrujada.", "m", dict(lugar="fachada", noche=True, a=[], txt="CASA EMBRUJADA")),
    ("Cada noche, a las tres, el mismo ruido.", "m", dict(lugar="sala", noche=True, a=[D(x=-1.0, y=-0.8, ang=-30, cara="sorpresa", **BASEN)], fx=("nocturna",), txt="3:00 AM")),
    ("Mi esposa ya no quería dormir en la casa.", "f", cerca("recamara", P(x=0, y=0, ang=-90, cara="triste", **TERE), noche=True)),
    ("Así que llamamos al padre de la iglesia.", "m", dict(lugar="fachada", noche=True, a=[P(x=2.8, y=-1.4, ang=180, camina=1, dx=-0.8, **PADRE)])),
    ("Entró con su libro y su agua bendita.", "n", dict(lugar="sala", noche=True, a=[P(x=0.6, y=-0.6, ang=-45, brazos="frente", **PADRE)], fx=("linterna",))),
    ("Revisó la cocina.", "n", dict(lugar="cocina", noche=True, a=[P(x=-1.0, y=-0.5, ang=0, camina=1, dx=1.2, brazos="frente", **PADRE)], fx=("linterna",))),
    ("Revisó el baño.", "n", dict(lugar="bano", noche=True, a=[P(x=0.2, y=0.0, ang=-30, brazos="frente", **PADRE)], fx=("linterna",))),
    ("Y en el cuarto, el ruido empezó otra vez.", "m", dict(lugar="recamara", noche=True, a=[P(x=1.2, y=-1.2, ang=-45, cara="sorpresa", brazos="arriba", **PADRE)], fx=("linterna",), sacude=1, txt="¡AUUU-OOOO!")),
    ("El padre se dio la vuelta muy despacio…", "n", cerca("recamara", P(x=0, y=0, ang=-90, cara="sorpresa", **PADRE), noche=True, fx=("linterna",), empuje=0.3)),
]),
dict(slug="basenji3", badge=B(3), gancho="MI PERRO NUNCA HA LADRADO", clave=("basenji", "ladran", "cantan", "fantasma"), titulo="Mi perro nunca ha ladrado… y a las 3 AM hizo esto 👻", tomas=[
    ("El padre buscaba al fantasma de mi casa.", "n", cerca("recamara", P(x=0, y=0, ang=-90, cara="sorpresa", **PADRE), noche=True, fx=("linterna",))),
    ("Y detrás de él… estaba mi perro.", "m", dict(lugar="recamara", noche=True, a=[D(x=-0.6, y=-1.4, ang=-30, cara="feliz", **BASEN), P(x=1.2, y=-0.6, ang=-120, cara="sorpresa", **PADRE)], fx=("linterna",))),
    ("Con la cabeza para arriba, cantando.", "m", cerca("recamara", D(x=0, y=0, ang=-90, cara="feliz", cab=0.3, **BASEN), noche=True, txt="¡AUUU-OOOO!")),
    ("Al día siguiente fuimos al veterinario.", "m", dict(lugar="vet", a=[P(x=-1.8, y=-0.6, ang=0, camina=1, dx=1.2, **RUBEN), D(x=-0.8, y=-1.4, ang=0, camina=1, dx=1.2, **BASEN), P(x=2.6, y=1.0, ang=-150, **VETD)])),
    ("Y él se rió muchísimo.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="feliz", brazos="arriba", **VETD), fx=("chispas",))),
    ("Nos dijo: su perro es un basenji.", "m", cerca("vet", D(x=0, y=0, ang=-90, cara="feliz", **BASEN), txt="BASENJI")),
    ("Es una raza que casi no ladra.", "m", cerca("vet", P(x=0, y=0, ang=-90, cara="normal", brazos="frente", **VETD))),
    ("En vez de ladrar, hacen un sonido como de canto.", "m", cerca("vet", D(x=0, y=0, ang=-90, cara="feliz", cab=0.3, **BASEN), txt="NO LADRA: CANTA")),
    ("Ahora los vecinos vienen a las tres de la mañana a escucharlo.", "m", dict(lugar="fachada", noche=True, a=[D(x=2.6, y=-1.4, ang=-45, cara="feliz", cab=0.3, **BASEN), P(x=0.6, y=-0.6, ang=-45, cara="feliz", **RUBEN), P(x=-0.8, y=0.0, ang=-45, cara="feliz", **TERE), P(x=4.2, y=-2.6, ang=150, cara="feliz", brazos="arriba", **VEC3)], fx=("corazones",), dur=1.6)),
]),
]
for h in SAGAS:
    t = h["tomas"]
    if not h["slug"].endswith("3"):
        n = int(h["slug"][-1]) + 1; prev = dict(t[-1][2]); prev["dur"] = 0.9; prev["fx"] = tuple(prev.get("fx", ())) + ("rayas",)
        t.append((f"Parte {'dos' if n == 2 else 'tres'}, mañana.", "m", prev, f"¿QUÉ PASARÁ? PARTE {n} MAÑANA"))
    h["meta"] = 25.0
HISTORIAS = SAGAS
