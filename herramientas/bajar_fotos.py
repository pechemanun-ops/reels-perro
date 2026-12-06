"""Descarga fotos con licencia libre de Wikimedia Commons.
Uso: python bajar_fotos.py "Siberian Husky" carpeta 45
Guarda NN.jpg y creditos.csv (archivo, autor, licencia, enlace)."""
import csv, json, os, re, sys, time, urllib.parse, urllib.request

tema, carpeta, cuantas = sys.argv[1], sys.argv[2], int(sys.argv[3])
busqueda = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] else tema
ANCHO = os.environ.get("ANCHO", "1920")
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "reels-perro-bot/1.0 (https://github.com/pechemanun-ops/reels-perro)"}
LIBRES = ("cc0", "cc by", "cc-by", "public domain", "pd")

def api(**p):
    p.update(format="json", formatversion="2")
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(p), headers=UA)
    return json.load(urllib.request.urlopen(req, timeout=60))

def limpiar(html):
    return re.sub(r"<[^>]+>", "", html or "").strip()

def candidatos():
    vistos = set()
    consultas = [
        dict(generator="categorymembers", gcmtitle="Category:" + tema, gcmtype="file", gcmlimit="300"),
        dict(generator="categorymembers", gcmtitle="Category:" + tema + "s", gcmtype="file", gcmlimit="300"),
        dict(generator="search", gsrsearch=busqueda + " filetype:bitmap", gsrnamespace="6", gsrlimit="200"),
    ]
    for q in consultas:
        r = api(action="query", prop="imageinfo", iiprop="url|size|mime|extmetadata",
                iiurlwidth=ANCHO, **q)
        for pg in (r.get("query") or {}).get("pages", []):
            if pg["title"] in vistos or "imageinfo" not in pg: continue
            vistos.add(pg["title"]); yield pg

os.makedirs(carpeta, exist_ok=True)
filas, n = [], 0
for pg in candidatos():
    ii = pg["imageinfo"][0]; md = ii.get("extmetadata", {})
    lic = limpiar(md.get("LicenseShortName", {}).get("value", ""))
    if ii.get("mime") != "image/jpeg" or ii.get("width", 0) < 1200 or ii.get("height", 0) < 800:
        continue
    if not lic.lower().startswith(LIBRES) or "nc" in lic.lower().split() or "-nc" in lic.lower():
        continue
    url = ii.get("thumburl") or ii["url"]
    n += 1; nombre = f"{n:02d}.jpg"
    try:
        req = urllib.request.Request(url, headers=UA)
        open(os.path.join(carpeta, nombre), "wb").write(urllib.request.urlopen(req, timeout=60).read())
    except Exception as e:
        print("fallo", url, e); n -= 1; continue
    filas.append([nombre, limpiar(md.get("Artist", {}).get("value", "")) or "desconocido", lic,
                  ii.get("descriptionurl", "")])
    print(nombre, lic, pg["title"])
    time.sleep(0.5)
    if n >= cuantas: break

with open(os.path.join(carpeta, "creditos.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["archivo", "autor", "licencia", "enlace"]); w.writerows(filas)
print("total", n)
