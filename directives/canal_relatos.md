# Directiva: episodio de Relatos del Mezquite

**Objetivo:** sacar un episodio de 75–100 min del canal **Relatos del Mezquite**
(YouTube `UCf9LW3KI_e6cr5w2opQEV_Q`, el antiguo Leonida Clips): radionovela de
rancho mexicano con voces e imágenes generadas con IA, lista para subir.

**Ficha del canal, datos del nicho y la fórmula del canal modelo:**
`D:\Proyectos\Clipper\docs\CANAL_RELATOS.md` (léela antes de empezar). Perfil de voz:
`agents/heraldo/perfiles/relatos-mezquite.md`.
**Quién:** HERALDO cierra el guion, el título, la miniatura y la descripción;
CLAQUETA produce y comprueba. Publicar o programar: siempre Pablo, o con su sí.
**Ritmo:** 1 episodio a la semana al principio (el canal modelo tiene 12 vídeos).
Volumen sin calidad es lo que YouTube desmonetiza como «contenido no auténtico».

## 1. Idea y título

- Partir de la fórmula de títulos de `CANAL_RELATOS.md` §2 y de los últimos
  outliers del nicho (`python src/buscar.py canal <canal>` en Clipper sobre los
  canales de la tabla). Del outlier se toma el **tipo de conflicto**, nunca el
  argumento, los personajes ni el título.
- Escribir 5 títulos, elegir 1. Comprobar que no coincide con ningún vídeo
  existente (búsqueda en YouTube con el título exacto).
- Anotar en el registro de episodios (`CANAL_RELATOS.md` §5) la premisa para no
  repetirla.

## 2. Guion (HERALDO)

- 10.000–12.000 palabras (≈ 125 palabras/min → 80–95 min). Formato de guion con
  etiqueta de personaje por línea (`NARRADOR:`, `ABUELA:`, `FORASTERO:`…), para que
  el paso de voces sea automático.
- Estructura de 7 actos de `CANAL_RELATOS.md` §2: arranque en el clímax, «tres días
  antes…», injusticia con plazo, llegada o revelación, motivo oculto, justicia,
  cierre con moraleja y pregunta al público. CTA de suscripción dicha por un
  personaje a los ~10 min y al final.
- Español de México rural (mijo, ándale, nomás, licenciado), época 1880–1920. Nada
  de violencia gráfica: el canal debe ser apto para anunciantes. Sin personas reales.
- Tabla de personajes con descripción física fija (edad, ropa, rasgos): es la base
  de la coherencia de las imágenes.

## 3. Voces — `execution/relatos_voces.py`

```bash
python execution/relatos_voces.py .tmp/heraldo/relatos-mezquite/epNN [--solo 14]
```

edge-tts (gratis), una voz por personaje (tabla `VOCES` del script; si sale un
personaje nuevo, se añade ahí). Deja `audio/voz.wav` (−16 LUFS) y `audio/tiempos.json`
con el inicio y fin de cada réplica. Probar antes con `--solo 14` y transcribir un
trozo con faster-whisper (en CPU: la GPU da error de `cublas64_12.dll`).
- Si Microsoft devuelve **403** en el handshake, es edge-tts desfasado: `pip install -U edge-tts`.
- El uso comercial de edge-tts no está claro: para monetizar, decidir con Pablo si se
  pasa a un proveedor de pago (ElevenLabs, GenAI Pro…) con el mismo guion.

## 4. Imágenes — `execution/relatos_imagenes.py`

```bash
python execution/relatos_imagenes.py .tmp/heraldo/relatos-mezquite/epNN [--listar]
```

Lee `planos.json` del episodio: `estilo`, `personajes` (descripción física fija, en
inglés) y, por escena, `lugar` y 3–6 `planos`. Genera los planos de escena y un primer
plano de cada personaje que habla en cada escena (~200 imágenes por episodio de 35 min).
- Modelo por defecto **`recraft/recraft-v4.1-flash-v2:free`** de OpenRouter: **0 USD**,
  ~3 s por imagen, fotorrealista y con el estilo del nicho (probado el 2026-11-27: 196/196
  sin fallos). Otro modelo de pago solo con el sí de Pablo.
- Coherencia: el modelo no admite imagen de referencia; la abuela sale bastante igual
  por la descripción fija, los hombres de mediana edad varían más. Mirar las hojas de
  contacto y regenerar (borrar el png y relanzar) las que rompan la historia.

## 5. Montaje — `execution/relatos_montaje.py`

```bash
python execution/relatos_montaje.py .tmp/heraldo/relatos-mezquite/epNN [--solo-min 2]
```

Cada réplica lleva su imagen (primer plano del que habla alternado con planos de la
escena; la escena abre con su plano general), máx. 9 s por imagen, con movimiento lento
en rotación (acercar, alejar, paneo). Cada plano se renderiza aparte con `zoompan` desde
una sola imagen y con los fotogramas exactos; al final el script comprueba con ffprobe
duración y fotogramas y aborta si no cuadran. NVENC por defecto (`--cpu` si falla).
Salida `render/episodio.mp4` (1920×1080, 30 fps). Probar antes con `--solo-min 2`.
Pendiente: música de fondo libre de derechos y fundidos entre escenas.

## 6. Miniatura, descripción y subida

- **Miniatura:** escena IA 1280×720, sin texto, con la víctima señalada por una
  flecha roja y el antagonista o el forastero bien visible (`CANAL_RELATOS.md` §2).
  Dos variantes para la prueba A/B de Studio.
- **Descripción:** promesa de una línea, «para acompañar el cafecito…», CTA y
  pregunta «¿desde dónde nos escuchas?». Última línea: «Historia de ficción narrada
  e ilustrada con inteligencia artificial.»
- En Studio, marcar **«Contenido alterado o sintético: Sí»** (imágenes realistas
  generadas). No marcarlo puede costar la monetización.
- Subir o programar lo hace Pablo, o Alfred con Claude in Chrome y su sí expreso. Si
  el vídeo pasa de los 10 MB que admite `file_upload`, la subida la hace Pablo a mano.

## 7. Cierre

- Registro de episodios de `CANAL_RELATOS.md` §5 y, a los 7 días, sus vistas.
- Nota del día en `memory/` y `agents/claqueta/memory/`.
- Si un episodio pasa de 3× la mediana del canal, anotar qué tenía (conflicto,
  título, miniatura) en `CANAL_RELATOS.md`: guía el siguiente.

## Edge cases

- **Personajes que cambian de cara** entre imágenes: regenerar con la hoja de
  personaje como referencia; no dejar pasar más de 2–3 por episodio.
- **Un título del nicho que ya existe** casi igual: cambiarlo; los títulos copiados
  hunden el CTR y huelen a granja.
- **Aviso de «contenido reutilizado» o «no auténtico»** en Studio: parar la
  producción y avisar a Pablo antes del siguiente episodio.
