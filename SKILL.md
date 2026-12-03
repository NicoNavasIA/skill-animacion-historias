---
name: skill-animacion-historias
description: Dibuja SOLO CON CÓDIGO (Remotion + SVG) una animación 2D con calidad de dibujo animado que cuenta la vida de un personaje hablándole al espectador de tú ("si hubieras nacido como X…"). Incluye la creación de la historia, el plan de escenas, escenarios ricos, luz cinematográfica de una sola dirección, cámara viva y una ronda de revisión en la que mira sus propios fotogramas y los corrige. No usa modelos de generación de imágenes ni imágenes de stock. Funciona igual con Claude (Claude Code) y Gemini (Antigravity). Úsalo cuando el usuario diga "usa este skill", "animación de la historia de vida", "si hubieras nacido como X" o "haz un dibujo animado con código".
---

# Animación de historias (dibujada con código)

El usuario solo te dice su idea y su personaje. Tú armas la historia, planeas las escenas, lo dibujas todo con código, revisas tus propios fotogramas, los corriges y entregas el video. **El usuario no necesita juntar imágenes de referencia:** las reglas de calidad están en esta carpeta.

Meta: que quien vea un fotograma piense "esto es trabajo de un estudio de animación". No se entrega un fotograma plano, vacío, tomado de frente y con la misma luz en todas partes.

## Archivos de esta carpeta
- `historia.md`: cómo se arma la historia (lenguaje de "tú", fórmula de apertura, capítulos, semillas, ritmo). **Léelo antes del plan de escenas.**
- `calidad_visual.md`: reglas de dibujo y recetas técnicas (luz, sombra del rostro, personaje, manos, escenario, cámara, movimiento, efectos). **Léelo COMPLETO antes de escribir código.**
- `ronda_comparacion.md`: la ronda en la que miras tus fotogramas, los corriges y usas la lista de verificación. **Aplícala después de la primera vista previa.**
- `referencia/` (opcional): si el usuario quiere un estilo concreto, aquí pone los fotogramas que eligió. Si existe, úsalos como vara de calidad: **toma el estilo y la calidad como ejemplo; no copies el personaje ni la composición.**

## Reglas de oro
1. **Solo código.** Nada de modelos de generación de imágenes, imágenes de stock ni dibujos descargados de internet. Todo se dibuja con SVG / Canvas / CSS.
2. **Trabajo original.** No copies el diseño de personajes, las escenas, el logotipo ni la marca de agua de otro canal. Aprende del estilo y haz tu propio dibujo.
3. **No pidas aprobaciones intermedias** (salvo que el usuario diga lo contrario) y trabaja solo en la carpeta que te dieron.
4. **Persona o hecho real:** usa hechos conocidos. No pongas en pantalla una fecha, un lugar o un nombre del que no estés seguro. **La etiqueta del lugar y el lugar dibujado no deben contradecirse:** si en la ciudad de la etiqueta no hay mar, no dibujes mar; arma el escenario según la geografía real del lugar.
5. **Sin subtítulos en pantalla.** El texto de la narración es para la voz; en pantalla solo van etiquetas y títulos.
6. **Caracteres especiales del español** (á é í ó ú ñ ¿ ¡) deben verse en la fuente que uses; al pasar a mayúsculas usa la configuración regional `es-MX`.

## Flujo
1. **Idea.** Pide al usuario el personaje y la idea. Si falta algo, pregunta como máximo una vez; si dijo "elige tú", elige tú. Si no dio duración: **15 s** (5 escenas × ~3 s), ideal para una apertura o una prueba. Si pide un video largo, mira `historia.md` → Capítulos.
2. **Historia y plan.** Escribe el texto de narración (`narracion.txt`) según `historia.md` y saca el plan de escenas (`plan_escenas.md`). Para cada escena anota: tiempo · qué se ve · ángulo y movimiento de cámara · **fuente de luz principal y su dirección** · etiqueta. No empieces a programar sin el plan.
3. **Instalación.** Proyecto de Remotion (Node 18+): `npm i remotion @remotion/cli react react-dom` o `npx create-video@latest --blank`. Composición de 1920×1080 a 30 fps.
4. **Dibujo.** Aplica `calidad_visual.md`. Cada escena en su propio archivo; las piezas comunes (brillo de luz, grano, viñeta, etiqueta, mano, partes del rostro) van como componentes.
5. **Vista previa.** De cada escena toma un fotograma del inicio, uno del medio y uno del final (`npx remotion still <entrada> <composición> salida/previa/e1_medio.png --frame=N`) y arma una hoja de contactos de 1 fotograma por segundo (`salida/fotogramas.jpg`).
6. **Ronda de revisión.** `ronda_comparacion.md`: pasa tus fotogramas por la lista de verificación, escribe las diferencias en frases concretas y corrige empezando por la escena más débil. **Mínimo 2 rondas.**
7. **Render y entrega.** `npx remotion render … salida/video.mp4` (H.264). Entrega: `salida/video.mp4`, `salida/fotogramas.jpg` y `INFORME.md` (qué hiciste, qué corregiste en cada ronda, duración, el punto que sigue siendo el más débil).

## Después de la entrega
- Si el usuario pide una corrección: **1 ronda = 1 corrección.** Cambia solo lo que dijo, sin tocar otras escenas; muestra un recorte de antes y después.
- Si el usuario dice "no quedó" pero no sabe decir qué: encuentra tú, con la lista de `ronda_comparacion.md`, qué punto falla y pregúntale ("¿es la luz, la cámara o el personaje?").
- Si la descripción no alcanza y el usuario quiere un estilo concreto: sugiérele poner unos cuantos fotogramas de ese estilo en la carpeta `referencia/`. Es opcional, no un paso obligatorio.
