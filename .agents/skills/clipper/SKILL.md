---
name: clipper
description: "Convierte un directo largo de YouTube en una recopilación horizontal de 20-35 min, o en Shorts 9:16, con título y descripción listos para subir. Úsala cuando Pablo pase un link de un VOD o directo y pida cortarlo, sacar clips, hacer una recopilación o unos shorts, 'córtame esto', 'saca los mejores momentos', o cuando haya trabajos esperando en la cola de Clipper o lotes de la pestaña Crear esperando a Alfred. Herramienta local en D:\\Proyectos\\Clipper — sin APIs de pago."
---

# Clipper — VOD a vídeo largo y a Shorts

**Shorts verticales de un nicho** (buscar vídeos virales, sacar varios clips 9:16
con subtítulos animados, gancho, título y descripción, render con HyperFrames):
sigue `directives/canal_shorts.md` (`src/buscar.py` + `src/shorts.py`).

Para recopilaciones y para los Shorts de la cola web, sigue de principio a fin la directiva `directives/clipper_shorts.md`. Contiene el
proceso completo y, sobre todo, el criterio para elegir el material, que es la
única parte que no puede hacer el código.

## Qué formato

**Por defecto, recopilación horizontal de 20-35 min.** Medidos los cinco canales
de referencia de Pablo (373 vídeos, `D:\Proyectos\Clipper\docs\CANALES.md`): los
cuatro que funcionan viven del formato largo y sus Shorts rinden 8-10× peor. Las
vistas suben con la duración sin excepción. Los Shorts son el derivado, no el
producto.

## Ruta A — compilación (el producto principal)

1. **Analizar** — `scan` saca los subtítulos. Nunca se descarga el VOD entero.
2. **Elegir los bloques** — leer el **transcript entero**, no los picos. Buscar
   una tesis que el streamer desarrolle sin saberlo y los 18-25 bloques de
   45-150 s que la sostienen. El orden es editorial, no cronológico.
3. **Montar** — `python src/clipper.py compilacion <id> --bloques <fichero> --name <slug>`.
   El comando ajusta los cortes a las pausas del habla, concatena y verifica la
   duración real con ffprobe.
   Opcional: `--enfasis` con zooms, rótulos y congelados al segundo del VOD
   (nada de pegatinas ni sonidos: Pablo los descartó)
   (directiva, A2b). Es una prueba medida por retención: pocos y en los remates.
4. **Escribir** — título con el nombre del streamer primero, 15-20 tags,
   descripción con capítulos, créditos y fair use.

## Ruta B — Shorts

`peaks` (energía del audio) → elegir momentos que despierten algo y tengan
remate → encuadrar (`crop` si la cámara ocupa la pantalla, `pip` si es gameplay
con facecam) → `cut`.

## Ruta C — Clips automáticos (pestaña «Crear» de la web)

Pablo pega una URL en `http://127.0.0.1:8730/#crear` y `src/auto.py` lo hace todo:
subtítulos → `claude -p` elige y puntúa los momentos → render de cada clip con
`shorts.render_clip` → galería ordenada por puntuación. Cada lote vive en
`work/auto/<lote>/lote.json`.

Si `claude -p` no está disponible (sin sesión de la suscripción o sin saldo), el lote
queda en **esperando_alfred** y Pablo te dirá «elige los momentos del lote X». Entonces:

1. `python src/auto.py ver <lote>` (opciones: número, duración, rango, indicaciones).
2. Lee entero `work/auto/<lote>/eleccion.prompt.md`: es el mismo encargo que recibe
   Claude, con los criterios, los picos y el transcript con marcas.
3. Escribe la respuesta `{"clips": [{inicio, fin, puntuacion, motivo, gancho, titulo,
   descripcion, tags}]}` (esquema en `auto.ESQUEMA`) en `.tmp/` de Alfred.
4. Con el servidor en marcha: `POST /api/auto/<lote>/eleccion` con ese JSON
   (`Content-Type: application/json`); renderiza en segundo plano y la web lo enseña.
   Sin servidor: `python src/auto.py elegir <lote> <fichero>` (en segundo plano: tarda
   unos minutos por clip).

Fuentes: YouTube y VODs de Twitch o Kick (en Kick, la URL `kick.com/<canal>/videos/<id>` del navegador). Sin subtítulos, se transcribe el tramo: pide «desde» y «hasta» si el VOD es largo. Opciones `--traducir en|pt|...` (subtítulos y textos en otro idioma) y `--musica auto|<pista>` (biblioteca con licencia en `assets/musica/`).

Para retocar un clip ya hecho (Pablo usa «Editar» en la galería; desde el chat):
`python src/auto.py editar <lote> <slug> [--inicio m:ss] [--fin m:ss] [--gancho ...]
[--titulo ...] [--formato 9:16|1:1|16:9] [--encuadre ...] [--subtitulos ...]`. Si cambia
algo visible, re-renderiza solo ese clip (en segundo plano: tarda unos minutos).

## Reglas que no se saltan

- **La energía no es calidad.** Los picos detectan volumen; en gameplay la banda
  sonora dispara falsos positivos. Verificar siempre leyendo el texto del tramo.
- **Sin contexto no hay clip** (Shorts). Nadie ha visto las 2 h anteriores.
- **45-55 s los Shorts** (suelo 25, techo 65); **20-35 min la compilación**.
- **Verificar la duración del render con ffprobe**, no fotogramas sueltos: los
  defectos de temporización no dan error.
- **Crédito al creador original** siempre en la descripción.
- **Máximo 5 Shorts por VOD.**
- Recordar el **doblaje multilingüe** al subir: es gratis y multiplica el alcance.

## Antes de hablar de dinero

Leer `D:\Proyectos\Clipper\docs\INVESTIGACION.md`. Las recopilaciones sin
transformar están desmonetizadas por la política de contenido no auténtico de
YouTube y el RPM de Shorts es 0,03-0,10 $/1.000 vistas. El camino elegido con
Pablo es el canal transformativo propio, no recortar y subir.
