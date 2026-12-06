"""Candado: comprueba que los scripts de la plantilla no han sido modificados.
Uso: python verificar_candado.py   -> imprime OK o qué archivo cambió."""
import hashlib, os, sys
d = os.path.dirname(os.path.abspath(__file__)); malos = []
for linea in open(os.path.join(d, "CANDADO.sha256")):
    h, nombre = linea.split()
    if hashlib.sha256(open(os.path.join(d, nombre), "rb").read()).hexdigest() != h: malos.append(nombre)
if malos: sys.exit("CANDADO ROTO, archivos modificados: " + ", ".join(malos))
print("CANDADO OK: la plantilla está intacta.")
