# Videos largos de YouTube — Todo sobre tu perro

Cada día se publican 5 videos largos (8:30 a 10 min) en el canal de YouTube "Todo sobre tu perro" por Metricool.
Una tarea programada corre cada día y deja listo el lote del DÍA SIGUIENTE. Esta es la receta completa.

## Reglas que no se rompen
- Cada dato del guion sale de una fuente real que encontraste en la búsqueda de ese día (AKC, VCA, PDSA, Kennel Club,
  Purina, PetMD, Britannica, universidades, estudios con DOI). Si no se puede confirmar, no va. Nada inventado.
- Conversiones con números redondeados a lo que dice la fuente (pulgadas→cm ×2.54, libras→kg ×0.4536, °F→°C).
- Los 5 videos del día usan 5 formatos distintos (ver abajo). Nunca dos iguales el mismo día, nunca la misma raza dos veces.
  Esto es para que YouTube no los vea como contenido repetitivo hecho con plantilla (política de contenido no auténtico).
- Duración final entre 8:30 y 10:30 min (mid-rolls necesitan 8 min). Unas 1,800–2,000 palabras por guion (1,500 palabras dieron 7–8 min en el día 1).

## Formatos (motor: largo/motor_largo.py)
- `datos`: "10 datos de X que casi nadie sabe". Tarjetas @10 … @1. Voz ef_dora.
- `historia`: historia real de la raza o de un perro famoso de la raza, con tarjetas de año. Voz em_alex, filtro antiguo.
- `mitos`: "N mitos de X". Tarjetas @MITO n y @REALIDAD. Voz em_santa.
- `antes`: "Antes de tener un X": lo bueno, lo difícil, checklist final. Voz ef_dora.
- `documental`: "Todo sobre X" con secciones. Voz em_alex.
Gancho: primera frase con un dato concreto y verificable que contradiga lo que la gente cree, más una promesa para el final.
Cierre: pregunta para comentarios + "suscríbete, cada día una raza diferente".

## Pasos de cada día
1. Clona el repo. Lee `largo/calendario.md` y toma la fila del día siguiente (5 razas con formato y hora).
2. Fotos: escribe en `herramientas/pedido_fotos.txt` una línea por raza `Categoria de Commons|carpeta|60|busqueda en ingles`
   (agrega una segunda línea con subcategorías si la raza tiene pocas fotos). Commit y push: GitHub Actions deja cada raza
   en la rama `fotos-<carpeta>`. Clona cada rama, haz una hoja de contacto y BORRA las fotos que no sean de la raza,
   que tengan personas en primer plano, carteles, radiografías o la misma escena repetida. Vuelve a subir la rama con
   force push (orphan, como hace el workflow). Mínimo 30 fotos buenas por raza.
3. Investiga cada raza con WebSearch (historia, tamaño, vida, salud, datos curiosos con estudios). Escribe los 5 guiones
   en `largo/guiones/NN_slug.txt` (NN = número consecutivo del calendario).
4. Escribe `largo/lote.txt` con `slug|carpeta` (una línea por video) y haz push: el workflow "Render videos largos"
   genera voz y video en paralelo y sube cada uno a la rama `video-<slug>` con `<slug>.mp4` y `<slug>_capitulos.txt`.
   Espera con `gh run watch`. Si un job falla, lee el log, corrige y vuelve a lanzar.
5. Revisa cada video: duración con ffprobe y 3 cuadros (inicio, mitad, tarjeta).
6. Título: 10 opciones por video con la skill yt-package (`title.py`), escoge la de mejor puntaje con número o nombre,
   máximo 60 caracteres. Portada: texto de 2–3 palabras DISTINTO al título.
   Portada con ChatGPT por Zapier (acción generate_image de ChatGPT (OpenAI), 1536x1024, calidad medium) si la cuenta de
   OpenAI tiene saldo; si responde "no credits", usa `python3 largo/portada.py foto.jpg "LINEA1|LINEA2" "#color" salida.jpg`.
   Sube las portadas a `largo/portadas/` en main.
7. Programa en Metricool (blogId 8604389, solo provider youtube):
   - media: `https://raw.githubusercontent.com/pechemanun-ops/reels-perro/video-<slug>/<slug>.mp4`
   - videoThumbnailUrl: `https://raw.githubusercontent.com/pechemanun-ops/reels-perro/main/largo/portadas/<slug>.jpg`
   - youtubeData: {title, type:"video", privacy:"public", madeForKids:false, isAiGeneratedContent:true,
     category:"PETS_ANIMALS", tags: 10–12 en español}
   - text (descripción): 2 líneas de gancho; "📲 Síguenos en Instagram para un dato nuevo de perros cada día:
     https://www.instagram.com/todo_sobre_tu_perro123/"; capítulos del archivo _capitulos.txt (cada capítulo debe durar 10 s o más: en "mitos" deja solo las líneas MITO y quita las REALIDAD); pregunta para comentarios;
     "🔔 Suscríbete…"; "Fuentes: …" (las que usaste); "Narración con voz sintética."; "Fotos: Wikimedia Commons con
     licencias libres. Créditos: https://github.com/pechemanun-ops/reels-perro/blob/fotos-<carpeta>/creditos.csv";
     5–8 hashtags terminando en #todosobretuperro.
   - Confirma que la respuesta trae media en static.metricool.com.
8. Marca la fila del calendario como hecha, commit y push.
9. Manda al usuario (español, corto) la tabla del día programado con título y hora.

## Horarios (America/Mexico_City)
10:00, 13:00, 15:00, 16:30 y 18:00, según "mejor hora" de Metricool para YouTube. Antes de programar, revisa
getBestTimeToPostByNetwork y ajusta si cambió.
