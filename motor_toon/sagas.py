# Sagas de 3 partes: cada parte abre con el momento más fuerte y corta en suspenso.
from historias_toon import CU_N, CU_H, CU_S, CU_P
B = lambda n: f"PARTE {n} DE 3"
FIN2 = ("Parte dos, mañana.", "m", dict(bg="#151520", fx=("chispas",), dur=1.2), "CONTINUARÁ... PARTE 2")
FIN3 = ("Parte tres, mañana.", "m", dict(bg="#151520", fx=("chispas",), dur=1.2), "CONTINUARÁ... PARTE 3")
JEFE = dict(lentes=True, ropa=(110, 120, 140), pelo=(40, 40, 45))
TRA = dict(gorra=(40, 90, 170), ropa=(200, 70, 60))
TOM = dict(canas=True, lentes=True, ropa=(150, 120, 90))

SAGAS = [
# ---------------- LOTERÍA ----------------
dict(slug="loteria1", badge=B(1), titulo="Mi perro se comió el boleto de 10 millones 🎟️", tomas=[
    ("¡Ganamos diez millones!", "m", dict(CU_H("feliz", "#ffd23f", ("chispas", "rayas"), br="arriba"), o2=[("boleto", 540, 650, 1.1, {"pop": 0.0})]), "¡GANAMOS 10 MILLONES!"),
    ("Dejé el boleto en la mesa un segundo.", "m", dict(bg="sala", o=[("boleto", 700, 1500, 0.6)], p=[("perro.cafe", 150, 1650, 0.8, "normal", {"dx": 300})])),
    ("Y mi perro se lo comió.", "m", dict(CU_P("cafe", "feliz", "#ffe6a8"), o2=[("boleto", 560, 1450, 0.7, {"dy": 120, "en": 0.6})])),
    ("¡Escúpelo! ¡Escúpelo!", "m", CU_H("grita", "#ff6b6b", ("rayas",), br="arriba")),
    ("Se lo tragó completito.", "m", dict(CU_P("cafe", "feliz", "#ffe6a8"), o2=[("letrero", 540, 700, 1.4, "¡GULP!")])),
    ("Y el boleto vence mañana a las doce.", "m", dict(bg="#c0392b", o=[("letrero", 540, 900, 1.2, "VENCE MAÑANA 12:00")], p=[("hombre", 540, 2650, 2.0, "triste", "abajo", {})])),
    FIN2]),
dict(slug="loteria2", badge=B(2), titulo="Mi perro se comió el boleto de 10 millones 🎟️ (Parte 2)", tomas=[
    ("Mi perro se tragó un boleto de diez millones.", "m", dict(CU_P("cafe", "feliz", "#ffd23f", ("rayas",)), o2=[("boleto", 540, 650, 1.0)])),
    ("Lo llevamos corriendo al veterinario.", "m", dict(bg="vet", fx=("rayas",), p=[("hombre", 300, 1650, 1.0, "sorpresa", "carga", {"dx": 150}), ("perro.cafe", 330, 1350, 0.55, "miedo", {"dx": 150})])),
    ("Hay que esperar a que salga solito.", "m", CU_H("normal", "#bfe8de", lentes=True, ropa=(250, 250, 250))),
    ("Toda la noche lo vigilamos.", "m", dict(bg="noche", p=[("hombre", 300, 1650, 1.0, "sorpresa", "frente", {}), ("perro.cafe", 760, 1650, 0.8, "normal")])),
    ("A las seis de la mañana, se escapó por la reja.", "m", dict(bg="patio", p=[("perro.cafe", 200, 1650, 0.8, "feliz", {"dx": 650, "brinco": 25})])),
    ("Y se metió a la casa de la vecina.", "m", dict(bg="calle", p=[("perro.cafe", 150, 1600, 0.8, "feliz", {"dx": 500, "brinco": 25})])),
    ("Doña Chela encontró el boleto.", "f", dict(bg="sala", o=[("boleto", 760, 1150, 0.7, {"pop": 0.2})], p=[("senora", 430, 1700, 1.1, "malo", "arriba")])),
    ("¡Ahora es mío!", "f", dict(CU_S("malo", "#6a2c70", ("rayas",)), o2=[("boleto", 540, 650, 1.0)])),
    FIN3]),
dict(slug="loteria3", badge=B(3), titulo="Mi perro se comió el boleto de 10 millones 🎟️ (Final)", tomas=[
    ("¡La vecina se quedó con mi boleto de diez millones!", "m", dict(CU_S("malo", "#6a2c70", ("rayas",)), o2=[("boleto", 540, 650, 1.0)])),
    ("Le rogué toda la mañana.", "m", dict(bg="sala", p=[("hombre", 300, 1650, 1.0, "triste", "frente", {}), ("senora", 780, 1650, 1.0, "malo", "abajo")])),
    ("Faltaban cinco minutos para que venciera.", "m", dict(bg="#c0392b", fx=("rayas",), o=[("letrero", 540, 1100, 2.0, "11:55")])),
    ("Y entonces mi perro hizo algo increíble.", "m", CU_P("cafe", "normal", "#ffe6a8")),
    ("Le llevó a Doña Chela su hueso favorito.", "m", dict(bg="sala", o2=[("hueso", 330, 1430, 0.5, {"dx": 250})], p=[("perro.cafe", 250, 1650, 0.8, "feliz", {"dx": 250}), ("senora", 800, 1650, 1.0, "feliz", "abajo")])),
    ("Ella se rió y nos devolvió el boleto.", "f", dict(bg="#ffe8b0", fx=("chispas",), o=[("boleto", 540, 900, 1.0, {"pop": 0.2})], p=[("senora", 540, 1800, 1.2, "feliz", "arriba")])),
    ("¡Lo cobramos justo a tiempo!", "m", dict(CU_H("feliz", "#ffd23f", ("chispas",), br="arriba"), o2=[("letrero", 540, 650, 1.4, "$10,000,000")])),
    ("Y el perro ahora tiene una montaña de huesos.", "m", dict(bg="#f9c6d8", fx=("corazones",), o=[("hueso", 330, 1750, 0.8), ("hueso", 750, 1760, 0.8), ("hueso", 540, 1820, 0.9)], p=[("perro.cafe", 540, 1650, 1.0, "feliz")], dur=1.4))]),
# ---------------- MONSTRUO BAJO LA CAMA ----------------
dict(slug="cama1", badge=B(1), titulo="Algo vive debajo de mi cama 👁️", tomas=[
    ("Esto grabó mi cámara a las tres de la mañana.", "f", dict(bg="nocturna", o=[("cama", 540, 1750, 1.4)], p=[("monstruo", 540, 1700, 0.6)])),
    ("Algo vive debajo de mi cama.", "f", CU_N("sorpresa", "#2a2a40")),
    ("Y mi perro le gruñe todas las noches.", "f", dict(bg="#2a2a40", o=[("cama", 700, 1700, 1.0)], p=[("perro.husky", 280, 1680, 0.8, "normal", {"brinco": 12})])),
    ("Anoche, mi perro se metió debajo de la cama.", "f", dict(bg="#2a2a40", o2=[("cama", 700, 1700, 1.2)], p=[("perro.husky", 200, 1690, 0.7, "normal", {"dx": 500})])),
    (None, "f", dict(bg="#101018", fx=("linterna",), luz=(540, 1650), o=[("cama", 540, 1600, 1.4)], p=[("monstruo", 540, 1780, 0.45)], dur=1.0)),
    ("Y no volvió a salir.", "f", CU_N("grita", "#2a2a40", ("rayas",), br="arriba")),
    FIN2]),
dict(slug="cama2", badge=B(2), titulo="Algo vive debajo de mi cama 👁️ (Parte 2)", tomas=[
    ("Mi perro se metió debajo de la cama y no salió.", "f", dict(bg="#101018", fx=("linterna",), luz=(540, 1650), o=[("cama", 540, 1600, 1.4)], p=[("monstruo", 540, 1780, 0.45)])),
    ("Agarré una lámpara.", "f", CU_N("sospecha", "#2a2a40", br="frente", lupa=True)),
    ("Y me asomé debajo de la cama.", "f", dict(bg="#101018", fx=("linterna",), luz=(540, 1500), p=[("monstruo", 540, 1750, 0.9)])),
    ("¡Tenía unos ojos enormes!", "f", dict(bg="#101018", fx=("rayas",), p=[("monstruo", 540, 2000, 1.6)])),
    ("¡Papá! ¡Papá!", "f", CU_N("grita", "#2a2a40", ("rayas",), br="arriba")),
    ("Y entonces algo salió arrastrándose.", "m", dict(bg="#101018", p=[("monstruo", 540, 1700, 0.6, {"dy": 300})])),
    FIN3]),
dict(slug="cama3", badge=B(3), titulo="Algo vive debajo de mi cama 👁️ (Final)", tomas=[
    ("¡Algo salió de debajo de mi cama!", "f", dict(bg="#101018", fx=("rayas",), p=[("monstruo", 540, 2000, 1.5)])),
    ("Papá prendió la luz.", "m", dict(bg="recamara", fx=("chispas",), p=[("hombre", 540, 2650, 2.3, "sorpresa", "arriba", {})])),
    ("Era un perrito callejero, lleno de lodo.", "f", dict(CU_P("gris", "miedo", "#7a6a55", ("lluvia",)))),
    ("Se metió por la ventana a buscar comida.", "f", dict(bg="recamara", o=[("plato", 700, 1680, 0.8, True)], p=[("perro.gris", 420, 1660, 0.8, "miedo")])),
    ("Y mi perro lo estaba cuidando.", "f", dict(bg="recamara", p=[("perro.husky", 330, 1650, 0.8, "feliz"), ("perro.gris", 760, 1660, 0.65, "feliz")], fx=("corazones",))),
    ("Lo bañamos y quedó precioso.", "f", dict(bg="bano", fx=("chispas",), p=[("perro.gris", 540, 1750, 1.1, "feliz", {"mojado": True})])),
    ("Ahora duermen juntos, debajo de mi cama.", "f", dict(bg="#f9c6d8", fx=("corazones",), o=[("cama", 540, 1750, 1.4)], p=[("perro.husky", 400, 1650, 0.7, "feliz"), ("perro.gris", 700, 1660, 0.6, "feliz")], dur=1.4))]),
# ---------------- JUNTA (VERGÜENZA) ----------------
dict(slug="junta1", badge=B(1), titulo="Mi perro enseñó los calzones de mi papá en su junta 🩲", tomas=[
    ("¡Mi perro enseñó los calzones de mi papá en su junta!", "f", dict(bg="#ffd23f", fx=("rayas",), o=[("compu", 540, 1650, 1.2)], o2=[("calzon", 540, 1250, 1.3, {"pop": 0.0})])),
    ("Mi papá estaba en una junta con su jefe.", "f", dict(bg="sala", o=[("compu", 720, 1650, 0.8), ("letrero", 720, 1450, 0.6, "EN VIVO")], p=[("hombre", 280, 1700, 1.0, "normal", "frente", {"ropa": (240, 240, 245)})])),
    ("Y mi perro entró con algo en la boca.", "f", dict(bg="sala", o2=[("calzon", 330, 1400, 0.45, {"dx": 350})], p=[("perro.manchas", 200, 1650, 0.8, "feliz", {"dx": 350, "brinco": 15})])),
    ("¡Eran los calzones de mi papá!", "f", dict(CU_P("manchas", "feliz", "#ff9ec4", ("rayas",)), o2=[("calzon", 560, 1520, 1.2)])),
    ("Y se subió a la mesa, frente a la cámara.", "f", dict(bg="#9fd3ff", o=[("compu", 540, 1650, 1.2)], o2=[("calzon", 540, 1250, 1.2)])),
    ("Mi papá se puso rojo.", "m", CU_H("sorpresa", "#ff6b6b", ropa=(240, 240, 245))),
    ("Y el jefe dijo...", "m", CU_H("enojado", "#9aa6b8", **JEFE)),
    FIN2]),
dict(slug="junta2", badge=B(2), titulo="Mi perro enseñó los calzones de mi papá en su junta 🩲 (Parte 2)", tomas=[
    ("Mi perro enseñó los calzones de mi papá en plena junta.", "f", dict(bg="#ffd23f", fx=("rayas",), o=[("compu", 540, 1650, 1.2)], o2=[("calzon", 540, 1250, 1.2)])),
    ("¡Señor Ramírez! ¿Qué es eso?", "m", CU_H("grita", "#9aa6b8", ("rayas",), **JEFE)),
    ("Papá corrió para quitárselos.", "f", dict(bg="sala", fx=("rayas",), p=[("perro.manchas", 400, 1650, 0.8, "feliz", {"dx": 500, "brinco": 20}), ("hombre", 100, 1700, 1.0, "grita", "apunta", {"dx": 400, "ropa": (240, 240, 245)})], o2=[("calzon", 530, 1400, 0.45, {"dx": 500})])),
    ("Pero el perro se salió a la calle.", "f", dict(bg="calle", p=[("perro.manchas", 150, 1600, 0.8, "feliz", {"dx": 600, "brinco": 25})], o2=[("calzon", 280, 1350, 0.45, {"dx": 600})])),
    ("Con los calzones como bandera.", "f", dict(CU_P("manchas", "feliz", "#9fd3ff"), o2=[("calzon", 560, 1100, 1.0, {"dy": -60})])),
    ("Y se metió a la casa de... ¡su jefe!", "f", dict(bg="calle", fx=("rayas",), o=[("letrero", 540, 1000, 1.3, "CASA DEL JEFE")], p=[("perro.manchas", 200, 1650, 0.8, "feliz", {"dx": 500})])),
    FIN3]),
dict(slug="junta3", badge=B(3), titulo="Mi perro enseñó los calzones de mi papá en su junta 🩲 (Final)", tomas=[
    ("¡Mi perro se metió a la casa del jefe con los calzones de papá!", "f", dict(bg="calle", fx=("rayas",), o=[("letrero", 540, 1000, 1.3, "CASA DEL JEFE")], o2=[("calzon", 540, 1350, 0.9)])),
    ("Papá tocó la puerta, muerto de pena.", "f", dict(bg="calle", p=[("hombre", 540, 1700, 1.1, "triste", "frente", {"ropa": (240, 240, 245)})])),
    ("El jefe abrió, con los calzones en la mano.", "m", dict(CU_H("sorpresa", "#9aa6b8", br="arriba", **JEFE), o2=[("calzon", 820, 700, 1.0)])),
    ("Y se empezó a reír sin parar.", "m", CU_H("feliz", "#ffd23f", ("chispas",), **JEFE)),
    ("Dijo que fue lo mejor que le pasó en todo el año.", "m", dict(bg="sala", p=[("hombre", 300, 1700, 1.0, "feliz", "arriba", JEFE), ("hombre", 760, 1700, 1.0, "feliz", "abajo", {"ropa": (240, 240, 245)})], fx=("chispas",))),
    ("Ahora mi perro sale en la foto del equipo.", "f", dict(bg="#f9c6d8", fx=("corazones",), o=[("letrero", 540, 800, 1.2, "EMPLEADO DEL MES")], p=[("perro.manchas", 540, 1750, 1.2, "feliz")], dur=1.4))]),
# ---------------- CARRETERA ----------------
dict(slug="carretera1", badge=B(1), titulo="Lo bajaron del carro en la carretera 💔", tomas=[
    ("¡Bájate y no regreses!", "m", dict(bg="carretera", o=[("carro", 700, 1650, 1.0, (90, 90, 100))], p=[("hombre", 300, 1650, 1.0, "malo", ("apunta", "abajo"), {"gorra": (60, 60, 70)}), ("perro.dorado", 520, 1680, 0.7, "miedo")])),
    ("Lo dejaron solo en la carretera.", "m", dict(bg="carretera", o=[("carro", 600, 1650, 1.0, (90, 90, 100), {"dx": 900})], p=[("perro.dorado", 300, 1680, 0.75, "miedo")])),
    ("Corrió detrás del carro.", "m", dict(bg="carretera", fx=("rayas",), o=[("carro", 850, 1650, 0.7, (90, 90, 100), {"dx": 500})], p=[("perro.dorado", 200, 1680, 0.7, "miedo", {"dx": 300, "brinco": 25})])),
    ("Hasta que ya no pudo más.", "m", CU_P("dorado", "miedo", "#8a8fa0")),
    ("Empezó a llover.", "m", dict(bg="carretera", fx=("lluvia",), p=[("perro.dorado", 540, 1680, 0.8, "miedo", {"mojado": True})])),
    ("Y unas luces enormes venían directo hacia él.", "m", dict(bg="#151520", fx=("lluvia",), o=[("faros", 540, 1250, 0.8, {"pop": 0.0})], p=[("perro.dorado", 540, 1800, 0.9, "miedo", {"mojado": True})])),
    FIN2]),
dict(slug="carretera2", badge=B(2), titulo="Lo bajaron del carro en la carretera 💔 (Parte 2)", tomas=[
    ("Unas luces venían directo hacia el perrito.", "m", dict(bg="#151520", fx=("lluvia",), o=[("faros", 540, 1250, 1.0)], p=[("perro.dorado", 540, 1800, 0.9, "miedo", {"mojado": True})])),
    ("¡Era un tráiler!", "m", dict(bg="carretera", fx=("rayas", "lluvia"), o=[("carro", 540, 1650, 1.5, (40, 90, 170))])),
    ("Frenó a centímetros de él.", "m", dict(CU_P("dorado", "miedo", "#151520", ("lluvia",)), o2=[("letrero", 540, 650, 1.3, "¡FRENÓ!")])),
    ("Se bajó un señor enorme.", "m", dict(bg="carretera", fx=("lluvia",), p=[("hombre", 540, 1800, 1.3, "enojado", "abajo", TRA)])),
    ("Lo agarró y lo subió al tráiler.", "m", dict(bg="carretera", fx=("lluvia",), p=[("hombre", 540, 1750, 1.2, "normal", "carga", TRA), ("perro.dorado", 560, 1420, 0.6, "miedo", {"mojado": True})])),
    ("Y lo metió en una jaula.", "m", dict(bg="#3a3a50", o=[("jaula", 540, 1650, 1.3)], p=[("perro.dorado", 540, 1600, 0.6, "miedo")])),
    FIN3]),
dict(slug="carretera3", badge=B(3), titulo="Lo bajaron del carro en la carretera 💔 (Final)", tomas=[
    ("Un trailero se llevó al perrito en una jaula.", "m", dict(bg="#3a3a50", o=[("jaula", 540, 1650, 1.3)], p=[("perro.dorado", 540, 1600, 0.6, "miedo")])),
    ("Manejó toda la noche.", "m", dict(bg="noche", o=[("carro", 200, 1650, 1.0, (40, 90, 170), {"dx": 650})])),
    ("Al amanecer llegó a su casa.", "m", dict(bg="patio", o=[("carro", 600, 1700, 1.2, (40, 90, 170))], p=[("hombre", 180, 1700, 0.9, "feliz", "abajo", TRA)])),
    ("Abrió la jaula y sus hijas gritaron.", "f", dict(bg="sala", o=[("jaula", 760, 1650, 0.9)], p=[("nina", 330, 1650, 1.0, "feliz", "arriba"), ("perro.dorado", 760, 1580, 0.5, "feliz", {"dx": -200})])),
    ("¡Un perrito!", "f", CU_N("feliz", "#ffd7a0", ("chispas",), br="arriba")),
    ("La jaula era para que no se lastimara en el camino.", "m", CU_H("feliz", "#ffe6a8", **TRA)),
    ("Ahora viaja con él a todos lados.", "m", dict(bg="carretera", fx=("corazones",), o=[("carro", 540, 1650, 1.3, (40, 90, 170))], p=[("perro.dorado", 520, 1350, 0.6, "feliz")], dur=1.4))]),
# ---------------- REGRESÓ ----------------
dict(slug="regreso1", badge=B(1), titulo="Mi perro volvió después de 1 año con un mensaje 📩", tomas=[
    ("Perdí a mi perro hace un año. Ayer tocaron la puerta.", "f", dict(bg="#cfd8e8", o=[("letrero", 540, 900, 1.4, "SE BUSCA")], p=[("perro.chihu", 540, 1750, 1.0, "miedo")])),
    ("¿Quién es?", "f", CU_N("sospecha", "#3a3a50")),
    ("¡Era él!", "f", dict(CU_P("chihu", "feliz", "#ffd7a0", ("chispas",)))),
    ("Pero estaba flaquito y traía algo en el collar.", "f", dict(CU_P("chihu", "miedo", "#8a8fa0"), o2=[("letrero", 540, 1700, 0.8, "?")])),
    ("Era un papelito que decía...", "f", dict(bg="#3a3a50", o=[("hoja", 540, 1300, 1.8)])),
    ("¡Ayuda!", "n", dict(bg="#c0392b", fx=("rayas",), o=[("letrero", 540, 1200, 2.2, "AYUDA")])),
    FIN2]),
dict(slug="regreso2", badge=B(2), titulo="Mi perro volvió después de 1 año con un mensaje 📩 (Parte 2)", tomas=[
    ("Mi perro regresó después de un año, con un papel que decía ayuda.", "f", dict(bg="#c0392b", fx=("rayas",), o=[("letrero", 540, 900, 1.6, "AYUDA")], p=[("perro.chihu", 540, 1750, 1.0, "miedo")])),
    ("Me jaló del pantalón.", "f", dict(bg="sala", p=[("nina", 330, 1650, 1.0, "sorpresa", "abajo"), ("perro.chihu", 620, 1680, 0.7, "normal", {"dx": 120, "brinco": 15})])),
    ("Lo seguí hasta el bosque.", "f", dict(bg="parque", o=[("arbol", 850, 1650, 1.0)], p=[("perro.chihu", 300, 1680, 0.6, "normal", {"dx": 400, "brinco": 25}), ("nina", 80, 1650, 0.9, "sospecha", "abajo", {"dx": 350})])),
    ("Había una casita escondida.", "f", dict(bg="#2a3a2a", o=[("arbol", 180, 1650, 1.1), ("casita", 620, 1700, 1.3)])),
    ("La puerta estaba abierta.", "f", CU_N("sospecha", "#2a2a40", br="frente", lupa=True)),
    ("Y adentro, un señor pedía ayuda.", "m", dict(bg="#2a2a40", fx=("linterna",), luz=(540, 1300), p=[("hombre", 540, 1750, 1.1, "triste", "frente", TOM)])),
    FIN3]),
dict(slug="regreso3", badge=B(3), titulo="Mi perro volvió después de 1 año con un mensaje 📩 (Final)", tomas=[
    ("Mi perro me llevó con un señor que pedía ayuda.", "f", dict(bg="#2a2a40", fx=("linterna",), luz=(540, 1300), p=[("hombre", 540, 1750, 1.1, "triste", "frente", TOM)])),
    ("Llamé a una ambulancia.", "f", dict(CU_N("sorpresa", "#ff6b6b", br="arriba"), o2=[("letrero", 540, 650, 1.5, "911")])),
    ("Llegaron justo a tiempo.", "f", dict(bg="calle", fx=("rayas",), o=[("carro", 150, 1650, 1.0, (250, 250, 250), {"dx": 400}), ("letrero", 150, 1150, 0.8, "AMBULANCIA", {"dx": 400})])),
    ("El señor se llama don Tomás.", "m", CU_H("feliz", "#bfe8de", **TOM)),
    ("Él cuidó a mi perro todo este año.", "m", dict(bg="#ffe8b0", fx=("corazones",), p=[("hombre", 350, 1700, 1.0, "feliz", "carga", TOM), ("perro.chihu", 360, 1420, 0.5, "feliz")])),
    ("Y cuando se enfermó, mi perro corrió a buscarme.", "f", dict(bg="calle", fx=("rayas",), p=[("perro.chihu", 100, 1650, 0.8, "normal", {"dx": 800, "brinco": 25})])),
    ("Ahora don Tomás es parte de nuestra familia.", "f", dict(bg="#f9c6d8", fx=("corazones",), p=[("hombre", 330, 1700, 1.0, "feliz", "abajo", TOM), ("nina", 760, 1700, 1.0, "feliz", "arriba"), ("perro.chihu", 540, 1720, 0.7, "feliz")], dur=1.4))]),
]
# el cierre repite la imagen del suspenso, con "¿QUÉ PASARÁ?"
for h in SAGAS:
    t = h["tomas"]
    if t[-1][0] and t[-1][0].startswith("Parte"):
        n = "2" if "dos" in t[-1][0] else "3"
        prev = dict(t[-2][2]); prev["dur"] = 1.3; prev["fx"] = tuple(prev.get("fx", ())) + ("rayas",)
        t[-1] = (t[-1][0], "m", prev, f"¿QUÉ PASARÁ? PARTE {n} MAÑANA")
G = dict(loteria=("SE COMIÓ EL BOLETO DE 10 MILLONES", ("boleto", "millones", "comió", "vence", "mío", "huesos", "cobramos", "vecina")),
         cama=("ALGO VIVE DEBAJO DE MI CAMA", ("cama", "ojos", "monstruo", "salir", "algo", "papá", "callejero", "lodo")),
         junta=("ENSEÑÓ LOS CALZONES DE PAPÁ EN SU JUNTA", ("calzones", "junta", "jefe", "rojo", "reír", "calle")),
         carretera=("LO ABANDONARON EN LA CARRETERA", ("carretera", "luces", "tráiler", "jaula", "llover", "frenó", "perrito")),
         regreso=("VOLVIÓ DESPUÉS DE 1 AÑO CON UN MENSAJE", ("ayuda", "año", "collar", "señor", "ambulancia", "tomás", "familia")))
for h in SAGAS:
    g, k = G[h["slug"][:-1]]; h["gancho"] = g; h["clave"] = k
    for it in h["tomas"]:
        for c in ("o", "o2"):
            if c in it[2]: it[2][c] = [(o[0], o[1], o[2] + 130, *o[3:]) if o[0] not in ("cuerda",) and o[2] <= 1000 else o for o in it[2][c]]
HISTORIAS = SAGAS
