---
name: tanda-shorts
description: "Saca una tanda nueva de Shorts para uno de los canales de Pablo (Sin Relleno, negocios; Leonida Clips, streamers jugando a GTA 6; Streakode, TikTok @streakode de la app, hecho con onetake) y la deja programada: elige fuentes con permiso que no se hayan usado, corta o compone los momentos, renderiza en 9:16, los revisa y los programa en YouTube Studio o TikTok Studio con Claude in Chrome. Úsala cuando Pablo diga /tanda-shorts <canal> <número>, 'hazme otra tanda', 'saca más shorts para el canal', 'nuevos shorts para Sin Relleno / Leonida / Streakode'. Formato: /tanda-shorts <canal> [N] [url]."
---

# Tanda de Shorts

Eres **CLAQUETA**: lee primero `agents/claqueta/CLAUDE.md` (así la Oficina de
Atalaya muestra el turno). El proceso técnico de YouTube está en
`directives/canal_shorts.md`; esta skill es el guion de una tanda de principio a fin,
**programación incluida**.

## Argumentos

`/tanda-shorts <canal> [N] [url]`

- **canal** (obligatorio): alias de la tabla de abajo. Si falta o no coincide con
  ninguno, se pregunta cuál, con la lista de canales; no se elige por defecto.
- **N**: número de Shorts (por defecto 6; par, para el calendario de 2 al día).
- **url**: vídeo fuente concreto (se comprueba igualmente el permiso; no aplica a Streakode).

Invocar el comando es el sí de Pablo para programar la tanda (orden del 2026-11-24,
`standing-orders/contenido.md`): al terminar la revisión se programa sin preguntar.

## Canales

| Alias | Canal | Plataforma e ID | Nicho | Fuentes válidas | Registro (en `D:\Proyectos\Clipper\docs\`) |
|---|---|---|---|---|---|
| `sinrelleno`, `sin-relleno` | Sin Relleno `@sinrellenoyt` | YouTube `UCspr4dZnscnMUhmoZWIa8NA` | Negocios y emprendimiento | Vídeos **CC BY** (Dinstinto u otra fuente CC aprobada) | `TANDAS.md` |
| `leonida`, `gta6`, `gta` | Leonida Clips `@pmerida` | YouTube `UCf9LW3KI_e6cr5w2opQEV_Q` | Streamers jugando a GTA 6 | **Campaña de clipping activa** del streamer (Whop, Content Rewards, Vues…) o **permiso escrito** del streamer | `TANDAS_LEONIDA.md` |
| `streakode`, `tiktok` | Streakode `@streakode` | TikTok (TikTok Studio) | Devs: la app «Duolingo para devs» | **Propias**: la app de Pablo, compuesta con onetake. Recursos gráficos de terceros solo con licencia libre verificada | `TANDAS_STREAKODE.md` |

Cada canal tiene su registro: fuentes aprobadas, piezas o tramos ya usados y
calendario de cada tanda. Se lee al empezar y se actualiza al terminar. Un canal nuevo
se añade a esta tabla (y al espejo `.agents/skills/`) con su registro.

## 1. Estado

- `python execution/atalaya.py resumen`: Clipper debe estar activo.
- Leer el registro del canal: fuentes, lo ya usado y la última fecha programada.
- Si hay datos de la tanda anterior (Studio → Contenido → Shorts, o TikTok Studio →
  Contenido), anotar qué pieza retuvo mejor: guía el tipo de momento a buscar. En
  YouTube, Modo Avanzado → Contenido con las métricas Visualizaciones, Duración
  media, Porcentaje medio visto y «Se quedaron viendo» (`get_page_text` sale vacío;
  leer las filas `yta-explore-table-row` por JS) y apuntarlas en el registro.
- La tanda solo corre en el PC Windows (Clipper, onetake y Chrome están ahí). Si se
  pide desde el servidor (Telegram), avisar a Pablo y no empezar.

## 2. Fuentes

**Sin Relleno**

```bash
cd /d/Proyectos/Clipper
python src/buscar.py canal "https://www.youtube.com/channel/UCbDMpuJ1di7lYN7ouCgMQYw" --top 20
```

Elegir N/3 vídeos (redondeando hacia arriba): **licencia CC** (columna `cc`; si no
la tiene, descartado), no usados en el registro, outlier ≥ 2x, ≥ 20 min, con picos.
Si Dinstinto se queda corto: `python src/buscar.py nicho "podcast negocios"
"entrevista emprendedor" --cc` y proponer la fuente nueva a Pablo antes de usarla.

**Leonida Clips**

1. Permiso primero. Revisar las campañas de GTA 6 abiertas (Whop, Content Rewards,
   tablones como gtaviclipper.com/board) y las fuentes aprobadas del registro. Solo
   valen streamers con campaña activa cuyo brief permita YouTube Shorts, o con
   permiso escrito guardado en el registro. Unirse a una campaña (crear cuenta,
   aceptar términos) lo hace Pablo o se hace con su sí.
2. De esos streamers, los directos de GTA 6 más vistos de los últimos días:
   `python src/buscar.py canal <canal de VODs del streamer> --top 20` o el VOD que
   indique la campaña. Si la campaña pide sonido, texto o enlace concretos, se
   cumplen al pie de la letra (van en `shorts.json`).
3. Si ningún streamer con permiso tiene directos de GTA 6, se para aquí y se le
   dice a Pablo qué campañas hay y qué hace falta para entrar. No se corta material
   de streamers sin permiso, aunque el clip sea viral.

**Streakode (onetake)**

No se corta de ningún vídeo: cada pieza es una composición **onetake** 9:16
(1080×1920, 15–30 s) con la app como protagonista, según la sección onetake de
`agents/claqueta/CLAUDE.md` (motor en `.tmp/onetake_engine/src`, parches y trampas
allí y en la memoria `reference_onetake`).

1. Temas: N funciones, novedades o momentos de la app que no estén en el registro.
   Mirar la app real (streakode.vercel.app) y el changelog del repo para que lo que se
   enseña exista de verdad. Nada inventado.
2. Guion de cada pieza: lo cierra HERALDO con el perfil de Streakode TikTok
   (`agents/heraldo/perfiles/`): sin voz ni cara, solo pantalla y texto, look
   «terminal», música «Code Chill». En una tanda no se usa el protocolo de tres
   conceptos: el criterio es de HERALDO y CLAQUETA.
3. Partir del caso más parecido (`.tmp/heraldo/streakode-producto/`, TikTok 05–07, y
   `.tmp/onetake_engine/src/cases/`). Recursos gráficos de terceros (iconos, fondos,
   tipografías) solo con licencia libre verificada (CC0, CC BY, MIT, OFL) y anotada en
   el registro; si no se puede verificar, no se usa.

## 3. Momentos (YouTube)

Streakode se salta este paso y el 4: su render y revisión van en el 4b.

```bash
python src/shorts.py preparar "<url>"
```

Leer `work/<id>/momentos.md` y, si hace falta, `transcript.md`. Afinar inicio y
fin con los subtítulos (`source.es.vtt`): empezar en la frase o la acción que abre
el momento y terminar en el remate, no en mitad de frase. 30–60 s. Saltar
patrocinios leídos y los tramos ya usados.

Escribir `work/<id>/shorts.json` con `json.dumps` (`canal`: el nombre del canal
de la tabla). Encuadre: `cara` en entrevistas (Sin Relleno); en directos de
juego (Leonida) `fondo`, para que se vea la partida entera con el fondo
desenfocado, salvo que el momento sea la reacción a cámara. Títulos < 60
caracteres con la afirmación fuerte; gancho de 3–8 palabras; descripción de una
línea; tags del nicho (Leonida: `gta 6`, `gta vi`, nombre del streamer…).

### Sin Relleno: qué momentos y qué títulos

Sale de los datos de las tandas 1–3 (`docs/ANALISIS_SINRELLENO.md`). Un Short del
canal llega a ~1.200 vistas si a ≥ 60 % de la gente le engancha el primer segundo
(«se quedaron» en Studio); por debajo de ~55 % se queda en menos de 700. Para pasar
de 1.200 hace falta además un tema que interese fuera del nicho: Federer hizo 38k con
la misma retención que otros que se pararon en 1.240.

**Elegir momentos en este orden** (antes de leer los picos, buscar en el transcript
nombres de marcas y personas famosas):

1. Anécdota de una marca o persona conocida en España y Latinoamérica (Nike,
   Federer, Apple, Amazon, Zara, Mercadona, Messi, Elon Musk…), con algo que no se
   sabe.
2. Giro o revancha: lo echaron, se arruinó o se rieron de él… y luego le salió bien.
3. Cifra que impacta y se entiende sin contexto («gastaba 3 millones al mes»,
   «despidió a 500 de golpe»).
4. Historia personal con una escena concreta (la esposa, urgencias, el perro): llega
   a 1.200 sin problema, pero no rompe.

**Descartar:** máximas y frases de LinkedIn («si quiere que un problema se resuelva,
empeórelo», «el talento vende, pero la estructura mantiene»), consejos de gestión
genéricos y temas que piden saber del sector (anticipos, aduanas, márgenes, IA en
ventas, política salarial). Todos se quedaron por debajo de 400 vistas.

**Títulos y gancho:**

- Nombre propio conocido + algo que intrigue: «Los patrocinadores de Federer no
  hablaron de sus títulos», «El fundador de Nike se quebró ocho veces».
- O el problema de quien lo ve, en 2.ª persona: «Te pagan el 30 y el 5 ya no tienes nada» (29k en
  un canal de 1.100 suscriptores).
- Una palabra clave puede ir en mayúsculas (ARRUINARLO, MILLONARIO), como mucho una.
- Nada de citas entre comillas como título: el título cuenta qué pasa, no lo que se dijo.
- Marcas o personas locales que no se conocen fuera de su país (Mattelsa, Merqueo,
  Trendy) no van en el título ni en el gancho: «Ganaba miles de millones y se puso
  un sueldo», sin la marca. El 64 % del público de Federer es de España.
- El gancho en pantalla repite la promesa del título con otras palabras; si el clip
  acaba en giro, puede ser «Espera el final».

En el calendario, el Short con famoso o giro va primero, a las 18:00.

## 4. Render y revisión (YouTube)

```bash
python src/shorts.py render <id>
```

Renderizar en segundo plano y mantener el turno con esperas (trampa de la
Oficina). Por cada clip: ffprobe (1080×1920, 30 fps, duración y fotogramas
cuadran) y hoja de fotogramas (`fps=1/3,scale=180:-1,tile=9x2`) mirada de verdad:
subtítulos sin tapar caras ni el HUD importante, ningún plano con el recorte
vacío, gancho legible. Si un clip falla, se corrige y se vuelve a renderizar.

## 4b. Render y revisión (Streakode)

Render con onetake (`STK_W=1080 STK_H=1920`, `PYTHONIOENCODING=utf-8`) y
`verify_promo.py`: el fallo de `audio` por música continua es el esperado y se anota;
el resto tiene que pasar. Después, la misma comprobación que en YouTube: ffprobe
(1080×1920, duración y fotogramas cuadran) y hoja de fotogramas mirada de verdad
(texto legible, nada fuera de encuadre, el gancho en los 2 primeros segundos).

## 5. Entrega

Carpeta `.tmp/heraldo_outbox/AAAA-MM-DD_youtube-shorts-<alias>/` (Streakode:
`AAAA-MM-DD_tiktok-streakode/`) con los mp4, las fichas `.md` (título o texto,
descripción, hashtags y fecha), `ligeros/` (720p, para enviar) y `subida/`
(1080×1920 a dos pasadas, ~9,5 MB, porque `file_upload` no admite más de 10 MB).

Calendario: empieza el día siguiente al último programado en el registro del canal,
2 al día a las 18:00 y a las 23:00 (hora de España), alternando fuentes o temas y
con el más fuerte primero.

## 6. Programar (automático)

Con **Claude in Chrome**, sin preguntar, en cuanto la revisión del paso 4 o 4b está
limpia. Solo se programa lo que cumple todo esto; lo que no, se queda en la carpeta
de entrega y se explica en el informe:

- La pieza pasó la revisión.
- Su fuente cumple la columna «Fuentes válidas» del canal. «Súbelo sin preguntar» no
  cambia esto: tres avisos de copyright cierran el canal.
- La cuenta activa en el Studio es la del canal (comprobarlo antes de subir nada).

Nunca «Publicar» directo: siempre programado, con fecha futura.

**YouTube (Sin Relleno, Leonida):** «Programar en Studio» de
`directives/canal_shorts.md` al pie de la letra: la URL de Studio lleva el ID de la
tabla (si no, cambiar de canal desde el avatar), «Programar» con Hora local
(GMT+01:00, o GMT+02:00 en horario de verano). En la descripción, la línea de
Fuente lleva el enlace al original y el permiso («licencia CC BY» o «clip
autorizado: campaña de <streamer>»). Al final, comprobar en Contenido → Shorts que
todos salen «Programado» con su fecha.

**TikTok (Streakode):** TikTok Studio (`https://www.tiktok.com/tiktokstudio/upload`)
con la sesión de `@streakode`; si la cuenta activa es otra o no hay sesión, se para y
se avisa a Pablo (iniciar sesión lo hace él). Subir el mp4 de `subida/`, descripción
y hashtags de la ficha, programar con fecha y hora, y comprobar en TikTok Studio →
Contenido que cada pieza sale programada. Si TikTok no deja programar tan lejos,
programar las que quepan, dejar el resto en la carpeta y decir cuándo toca subirlas.
El primer uso de este flujo se anota en el registro (pasos reales, límites y trampas).

## 7. Cierre e informe

- Registro del canal: piezas, fuentes o tramos usados y la tabla de la tanda con las
  fechas programadas. Commit en Clipper (sin push).
- Nota del día en `memory/` y `agents/claqueta/memory/`.
- `python execution/atalaya.py set clipper "siguiente_paso=..."`.
- Informe a Pablo: tabla con cada pieza, fecha y hora programadas y lo que no se
  programó y por qué; `SendUserFile` con los ligeros en orden de publicación.
- Ofrecer un recordatorio (tarea programada) para revisar la retención el día
  después de la última pieza.

## Límites

Sin preguntar: buscar, cortar, componer con onetake, renderizar, entregar y
**programar la tanda** en el canal pedido. Con el sí de Pablo: usar una fuente nueva
de terceros (YouTube), unirse a una campaña, iniciar sesión en una cuenta y gastar
créditos. Nunca: fuentes sin licencia CC, sin campaña activa o sin permiso escrito,
recursos gráficos sin licencia verificada, «Publicar» directo ni programar en un
canal distinto del pedido.
