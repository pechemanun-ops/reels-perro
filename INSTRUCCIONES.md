# Lote semanal automático — todo_sobre_tu_perro123

Corre cada sábado. Hace 35 Reels (5 diarios) para la semana siguiente (lunes a domingo) y los programa en Metricool.

## Pasos
1. Clona este repo. Copia `motor/` a una carpeta de trabajo (`~/serie`). Corre `python motor/verificar_candado.py`; si dice CANDADO ROTO, para y avisa.
2. `bash preparar_voz.sh` (voz Kokoro em_alex).
3. ANTES de elegir temas, revisa en Metricool (getAnalyticsDataByMetrics, Instagram, últimos 14 días) qué Reels tuvieron más compartidos, guardados y alcance. Haz más temas del mismo tipo que los 3 mejores y menos del tipo de los 3 peores. Anota seguidores actuales.
3b. Elige 35 temas NUEVOS de perros que no estén en `temas_usados.txt`. Verifica cada dato con fuentes reales (AKC, ASPCA, VCA, PetMD, Merck Vet Manual, estudios con enlace). Si un dato no se confirma, cambia el tema. NO hagas temas de entrenamiento ni menciones Apapacho: todos con `cta="sigue"`.
4. GANCHO (escena 1): nada de "¿Por qué tu perro…?". Usa una afirmación que contradiga una creencia, un dato concreto o un reto ("Bosteza frente a tu perro y mira si te copia"), verdadero según la fuente. La tarjeta de la escena 1 NO va vacía: 2-4 palabras fuertes. En la revisión de métricas usa IGRE30 (skip rate 3 s) e IGRE28: el gancho con menor skip rate es el modelo de la semana siguiente.
4b. Reescribe solo la lista `VIDEOS` de `contenido.py` (mismo formato; ver SKILL en el chat original o el contenido actual). Agrega los slugs nuevos a `TEMA` y `EMOJIS` de `escenarios.py`.
5. Revisa un cuadro por video: `python serie3.py N --prev` y mira `trabajo2/NN_slug/prev.png`.
6. Renderiza 3 en paralelo con xargs -P 3 en segundo plano (nohup) y revisa avance cada pocos minutos; ~35 videos tardan ~1 hora: `python serie3.py N` para N=0..20. Resultado en `final3/`. Verifica con ffprobe que audio y video duren igual.
7. Copia los 35 mp4 a `videos/AAAA-MM-DD/` (fecha del lunes) en este repo, borra la carpeta de la semana anterior, commit y `git push`.
8. Programa cada uno con Metricool `createScheduledPost`:
   - blogId 8604389, media `https://raw.githubusercontent.com/pechemanun-ops/reels-perro/main/videos/AAAA-MM-DD/NN_slug.mp4`
   - Horario America/Mexico_City (horas con más actividad según Metricool): lunes a sábado 10:00, 11:00, 12:00, 17:00 y 18:00; domingo 10:00, 11:00, 12:00, 18:00 y 19:00. Fecha con -06:00. Antes de programar, confirma con getBestTimeToPostByNetwork y ajusta si cambió.
   - text: gancho + pregunta + "📩 Envíaselo a…" + "💾 Guárdalo…" + CTA "👉 Síguenos: un dato nuevo de perros cada día 🐾" (nunca Apapacho ni entrenamiento) + "📚 Fuente: …" + EXACTAMENTE 5 hashtags terminando en #todosobretuperro. Formato igual a `motor/publicaciones_semana1.json`.
   - firstCommentText "¿Qué dato de perros quieres que expliquemos mañana? 👇", autoPublish true, draft false, instagramData {"type":"REEL","showReelOnFeed":true,"isAiGenerated":true}, videoCoverMilliseconds 1500.
   - Confirma que la respuesta trae media en static.metricool.com. Si falla uno, reintenta una vez.
9. Agrega los 35 slugs a `temas_usados.txt`, commit y push.
9b. Si la cuenta ya tiene 500 seguidores o más, agrega en 1 de cada 3 textos: "🎁 Si te sirvió, mándanos un regalo en el Reel" (Regalos de Instagram se activan con 500 seguidores).
10. Manda al usuario (español, breve) la tabla de la semana programada, los seguidores actuales, los 3 Reels con mejores resultados y cuánto falta para 500 (Regalos), 1.000 (Creator Marketplace) y 10.000 (Suscripciones).

## Formatos (investigación 6 dic 2026)
Mezcla los 35 así y compara en la revisión de métricas (anota el formato de cada video):
- 12 de **lista rápida**: "N cosas de tu perro que casi nadie sabe", un dato por escena, cierre "comenta el número". (Ejemplo de referencia: lista de 15 curiosidades de perros con 2,1 M de vistas en TikTok.)
- 12 de **"habla tu perro" (POV)**: el perro narra en primera persona un dato verificado con humor ("Soy tu perro y no estoy loco cuando…"). (Formato "mascota con voz humana": 2,4 M de vistas, AdAnt oct 2026.)
- 11 de **dato único** con gancho de contradicción.
Si después de 2 semanas un formato tiene claramente menos compartidos/alcance, bájalo a 3 y sube el ganador.

## Otras redes
Antes de programar, llama getBrandSettings. Por cada red conectada además de Instagram, programa el MISMO video a la misma hora en el mismo post (providers con varias redes):
- youtube: youtubeData {"title": título corto + " #shorts", "type": "short", "privacy": "public", "madeForKids": false, "isAiGeneratedContent": true, "category": "PETS_ANIMALS"}
- tiktok: tiktokData {"privacyOption": "PUBLIC_TO_EVERYONE", "isAigc": true, "title": título corto}
- facebook: facebookData {"type": "REEL"}

## Motor v3 (desde 6 dic 2026)
Usa SIEMPRE `serie3.py` (perro_v3.py + escena_v3.py). Varias razas (border, labrador, dalmata, beagle, chihuahua, husky, basenji, galgo) y acciones por escena: acaricia (aparece el humano y lo acaricia), pelota (el humano la lanza y el perro corre), plato (toma agua), olfatea (rastro de olor), corre, salta, saluda.
- La raza se elige sola (RAZA_FIJA por tema o rotación); puedes forzarla con `raza="labrador"` en el dict del video.
- La acción se elige sola por palabras del texto; puedes forzarla con un 4.º elemento en la escena: ("texto", "tarjeta", POSE, "pelota").
- Cada video debe tener al menos 2 acciones distintas y al menos 1 escena con el humano. Revisa el prev.png: el humano no debe tapar el título.

## Arranque (6 dic 2026, tras ver 48 % de omisión a 3 s y 7 s de 22 de tiempo promedio)
- El perro está en cuadro desde el cuadro 0 (sin entrada caminando), acercamiento de cámara 0–0.6 s y golpe de sonido al inicio (ya en serie3.py).
- La tarjeta de la escena 1 se muestra GRANDE al centro (gancho de 2-4 palabras). Debe ser la frase más fuerte del video.
- Voz a speed=1.12; el video debe durar 20 s o menos.
- Sube cada lote a una carpeta NUEVA en videos/ (raw.githubusercontent guarda caché; nunca sobrescribas un archivo ya usado).

## DESDE EL 10 DIC 2026: LOS REELS SON CARICATURAS CON HISTORIA (reemplaza formatos de datos)
Miguel pidió que TODOS los Reels de Instagram sean historias animadas estilo caricatura plana (contorno negro grueso, colores pastel, cortes rápidos ~1 s, texto rojo arriba con borde blanco, voz Kokoro).
- Motor: carpeta `motor_toon/` (toon.py + caricatura*.py + Poppins-Bold.ttf). Copia la carpeta a un directorio de trabajo y corre ahí.
- Cada historia es un dict en un archivo `historias_<semana>.py` con el mismo formato que `motor_toon/historias_toon.py` (lee ese archivo como ejemplo: fondos, personajes `nina/senora/hombre/perro.<variante>/cachorro`, objetos, efectos `rayas/chispas/corazones/lluvia/linterna`).
- Render: `python3 toon.py historias_<semana>.py slug1,slug2,... ` (sale en final_toon/). Vista previa: añade `--prev` y REVISA la imagen antes de renderizar.
- REGLA DEL GANCHO: la toma 1 es el momento más fuerte o intrigante (alguien abandona a un perro, un monstruo come su comida, "¡se llevaron a mi perro!", etc.). Contexto después. Giro final feliz o gracioso. 9 a 11 tomas, 14 a 21 s.
- Temas: rescates, abandono con final feliz, misterios caseros, malentendidos graciosos, perros héroes. Nada de violencia gráfica, nada de entrenamiento canino ni Apapacho. Personajes y historias 100 % originales (no copiar personajes de otras cuentas ni de marcas).
- No repitas historias: ya usadas → poste, monstruo, vecina, pared, caja, robo, calcetines, ventana, gordo, escapa, globos, feo, tresdias, bebe, tarea, cadena, viejito, veinte, escuela, intruso. Añade las nuevas a `temas_usados.txt`.
- Sube los mp4 a una carpeta NUEVA `videos/toonN/` y programa en Metricool con este texto: "<título con emoji>\n\nMíralo hasta el final 👀 ¿Qué hubieras hecho tú?\n\n📩 Mándaselo a alguien que ame a los perros\n👉 Síguenos: una historia de perritos nueva cada día 🐾\n\n#perros #historiasdeperros #perrosdeinstagram #adoptanocompres #todosobretuperro", firstComment "¿Quieren parte 2? 👇", REEL, isAiGenerated true, videoCoverMilliseconds 300.
- Si una historia tiene muchos comentarios pidiendo parte 2, haz la parte 2.

## DESDE EL 11 DIC 2026: SAGAS DE 3 PARTES (reemplaza historias sueltas)
- Cada semana: 5 historias × 3 partes = 15 Reels, más 20 partes de la siguiente tanda si hay hueco (5 por día).
- Partes 1 el primer día (los 5 horarios), partes 2 al día siguiente, partes 3 el tercero. Mismo orden de horarios.
- Motor: `motor_toon/sagas.py` (lista SAGAS; barra fija arriba con el gancho "gancho", palabras clave en amarillo "clave", badge "PARTE N DE 3"). Render: `python3 toon.py sagas.py slug1,slug2`.
- Reglas: la parte 1 abre con la frase más fuerte (premio, monstruo, vergüenza, abandono, misterio), sin intro.
  Cada parte dura 11–18 s y CORTA en el momento de más suspenso; el cierre repite esa imagen con "¿QUÉ PASARÁ? PARTE N MAÑANA".
  Partes 2 y 3 abren resumiendo el suspenso en la primera frase. La 3 cierra con final feliz o gracioso.
- Caption: "<título> (Parte N de 3)" + pedir que lo manden a alguien + "Comenta qué crees que pasa".
- Historias sueltas ya hechas y no publicadas (robo, calcetines, ventana, gordo, escapa, globos, feo, tresdias, bebe, tarea, cadena, viejito, veinte, escuela, intruso) quedan de reserva en videos/toon1/.
- 10 dic: badge solo "PARTE N" (sin "DE 3"), voz a velocidad 1.25, cierre 0.9 s (videos ~10–16 s).
- PRIORIDAD: historias que hagan SENTIR (abandono, injusticia, villano, rescate). Datos del 10 dic: "Amarrado a un poste" 719 vistas, "La vecina malvada" 487, "Monstruo" 155, Reels de datos ~115–143.

## DESDE EL 10 DIC 2026 (noche): FORMATO OFICIAL = 3D CON SCULTA
- Motor: `motor_3d/toon3d.py` + historias en `motor_3d/sagas3d.py`. Necesita Sculta: `npm install sculta-3d` (repo wrong-nebula/sculta) y la variable SCULTA con la ruta a `node_modules/.bin/sculta`.
- Render: `python3 toon3d.py sagas3d.py slug1,slug2` (vista previa: `--prev`). Salida en final_3d/.
- Lugares disponibles: calle, carretera, sala, sala2, cocina, recamara, patio, vet, oficina, banco, bosque, cabana, interior, fachada, hospital, bano (con noche=True).
- Cámaras: iso (lugar completo), medio, cerca (vista front = cara). Efectos 2D: lluvia, rayas, corazones, chispas, nocturna, linterna, rojo; sacude, empuje; txt = cartel.
- REGLA: cada saga con personajes PROPIOS (no repetir la misma niña/señor en varias sagas). Usar muchos lugares distintos por parte.
- 10 dic: duración oficial 25 s por parte (toon3d.py rellena hasta 'meta' = 25).

## ESCENARIOS 3D DETALLADOS (10 dic 2026, noche)
- Guardados en `motor_3d/escenarios/`: barrio.py (barrio completo + fachada), cocina.py, cuartos.py (sala, bano, recamara).
- toon3d.py los usa automáticamente para los lugares calle, fachada, sala, sala2, cocina, bano, recamara. Exporta ESCENARIOS=<ruta a motor_3d/escenarios>.
- CÁMARA: los planos "iso" se renderizan a 2048 px y la cámara recorta en vertical siguiendo a los personajes, con acercamiento lento (zoom por lugar en `componer`). Render a 10 fps, cámara a 30 fps.
- Las mesas/muebles ocupan espacio: en cocina la mesa está en (3.0,-2.2); en sala la mesa de centro en (0.2,2.3) y el sillón en y≈4. Pon a los personajes en x -3..2, y -3..1.


## DESDE EL 14 DIC 2026: REGRESO A HISTORIAS 2D SUELTAS (motor_toon)
Miguel lo pidio: los Reels 2D de historia (villano/injusticia/rescate) hacian ~1,500 vistas; datos, 3D y sagas ~130. Usa motor_toon/toon.py con historias como motor_toon/historias_s3.py (10 tomas, 14-19 s, gancho fuerte en la toma 1, final feliz). 2 por dia (13:00 y 19:00). Nada de datos, sagas ni 3D salvo que Miguel lo pida.

- 15 dic: PUBLICAR CON BUFFER (Metricool llegó al límite de la cuenta y todo da ERROR). Buffer gratis: máximo 10 programados. Prueba: closet1 y novio1 (3D) el 15 y 17 dic; si superan a las 2D, subir sus partes 2 y 3.
