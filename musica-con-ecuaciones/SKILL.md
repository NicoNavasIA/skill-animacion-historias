---
name: musica-con-ecuaciones
description: Crea shorts verticales donde cada instrumento es una ecuación que se dibuja y suena al mismo tiempo, y al final todas juntas forman un género (y = cumbia, y = reguetón), todo con código (Python para el sonido, canvas 2D para la imagen). Úsalo cuando el usuario pida «matemáticas que se oyen», «funciones que suenan», «música con ecuaciones» o un video del tipo «y = [género]».
---

# Música con ecuaciones

Una línea que se dibuja y suena. Si sube, el tono sube. Un contador (1/6, 2/6...), una gráfica, una fórmula, y el premio al final: todas las ecuaciones tocando juntas un género que la gente reconoce.

## Alcance
**Probado: cumbia y reguetón. Todo lo demás es experimental.** Si el usuario pide otro ritmo, díselo antes de empezar y enséñale esta tabla. Son escuchas a ciegas con Gemini 4 Neon, sin decirle el género:

| Género | Le atinó | Estado |
|---|---|---|
| Cumbia (`cancion.py`) | 6 de 6 | Probado |
| Reguetón (`ejemplo/cancion-regueton.py`) | 3 de 3 | Probado |
| Otro reguetón, hecho solo con esta skill | 8 de 9 (la otra, house) | Probado |
| Norteña | 1 de 3 (polka norteña); las otras 2, cumbia | Experimental |
| Bachata | 0 de 8, en tres versiones | Experimental |
| Huayno | 0 de 14, en cinco rondas | Experimental |

La IA que escucha es un juez débil: inventa instrumentos y tiende a decir cumbia. Pregúntale al menos tres veces, cada una en un chat nuevo, y no tomes su «sí» como prueba definitiva.

Funciona mejor cuando la seña del género está en la percusión. Cuando está en el timbre de la cuerda o en el soplo de la quena, estas ecuaciones se quedan cortas.

## Las dos reglas
Mandan sobre todo lo demás:
1. **Una sola fuente.** La ecuación da la curva, la fórmula escrita y el sonido. Lo que no está en la ecuación no se dibuja ni suena. Nada de grabaciones ni muestras.
2. **Tú no puedes oír.** Puedes medir el tono con tres decimales y aun así haber escrito otro género. El sonido se aprueba con una prueba a ciegas, antes de dibujar.

## Lo que necesitas del usuario
- El género y, si la tiene, una canción que le guste como ejemplo de ese género. Solo para escucharla: no copies su melodía.
- Sus colores. Si no los da, propón fondo, tinta y un color por instrumento, y dilo. No uses los del ejemplo ni los del canal que lo inspiró.
- La duración. De 20 a 30 segundos si no dice nada.
- Quién va a oír: una IA que acepte audio (Gemini, por ejemplo) o él mismo.

## Archivos
| Archivo | Para qué |
|---|---|
| `ejemplo/cancion-regueton.py` | Otro género ya probado. Para usarlo, cópialo como `cancion.py` |
| `cancion.py` | Lo único que cambias para otro género: tempo, acordes, células, cifras, colores. Trae la cumbia |
| `musica.py` | Las ecuaciones y los instrumentos. De aquí salen `sonido.wav`, `clip.wav` y `curvas.js` |
| `pagina.html` | La imagen. Lee `curvas.js`; no tiene números propios |
| `render.mjs` | Saca cuadros y el video |
| `oido.txt` | Las dos preguntas para la IA que escucha |

Trabaja en una carpeta nueva con una copia de los cinco. Necesitas `pip install numpy` y `npm install playwright-core`. Si en Windows no responde `python`, usa `py -3`.

## 1. El sonido primero

### Las unidades
- `x` va en pulsos. `y` va en semitonos desde La3: `f = 220 · 2^(y/12)`. Do4 = 3, Re4 = 5, Mi4 = 7, La4 = 12, La2 = −12.
- `u` son los pulsos desde que entró cada nota.

### Los instrumentos son familias de curvas
| `tipo` | La curva | Sirve para |
|---|---|---|
| `raspa` | Tiembla tan rápido que se vuelve mancha | Güiro, güira, maracas, platillo |
| `golpes` | Cae de golpe: `salto·e^(−caida·u) + fondo` | Bombo, tambora, conga, bongó, caja. `cuerpo`: `cuero`, `conga`, `madera` |
| `bajo` | Cae y se queda en la raíz, la tercera, la quinta o la octava | Bajo, tuba |
| `acordes` | Tres líneas quietas a la vez | Teclado, rasgueo de guitarra o charango |
| `melodia` | Escalones que salen de un número | Acordeón, flauta, requinto, guitarra |

`timbre` para `acordes` y `melodia`: `acordeon`, `cuerda`, `charango`, `viento`, `tecla`. Con `viento` a veces se oye un acordeón: no trae soplo, porque el soplo no está en la ecuación. En `acordes`, `rasgueo=.02` hace que cada cuerda entre un poco después.

Para otro instrumento, cambia los números: una maraca es una `raspa` corta con muchos dientes (`w1=90`, `dura` .1, `a=52`), un bombo electrónico es un golpe con `fondo=-24` y `caida` 14. Para un bombo de cuero, `fondo=-14` y `salto=5`: con el electrónico en cada pulso, todo se oye como house.

### La melodía es un número
`paso` es cuántas cifras caben en un pulso (2 = corcheas). El 0 calla, el 9 alarga la nota anterior y del 1 al 8 son las notas de `M`. Las cifras tienen que llenar compases completos. Combina notas largas y cortas; con puras corcheas iguales suena a videojuego. Inventa la melodía, no uses una que exista.

### La velocidad de la célula
Este fue nuestro peor error. Pedimos el güiro de la cumbia con una vuelta cada dos pulsos. Va en cada pulso. Todo estaba afinado y en su lugar, a media velocidad, y la IA que escucha oía reguetón. Cambiar timbres y volúmenes no lo arregló; cambiar la velocidad, sí.

No es la única causa posible: con la canción de esta carpeta, ya bien armada, la versión a media velocidad todavía se reconoció como cumbia dos de tres veces. Por eso se prueba y no se adivina.

1. Antes de escribir, describe la célula con palabras: qué instrumento marca el pulso, dónde cae el acento, cuál rellena el contratiempo y cuánto dura una vuelta **en segundos**.
2. Escríbela en `cancion.py` y ejecuta `python musica.py`. Imprime un compás dibujado con `x` y los golpes por segundo. Compáralo con lo que describiste.
3. Cada género tiene una seña, el golpe que lo delata. Ponla en el instrumento que mejor se oiga. En la cumbia es el largo-corto-corto del güiro y el acorde a contratiempo.
4. No dejes la seña de otro género. Nuestra bachata llevaba el largo-corto-corto en la güira: una versión se oyó como cumbia tres de tres veces y otra como salsa.

### La prueba a ciegas
`clip.wav` es la parte final sin nada más. Dásela a una IA que escuche, con la prueba 1 de `oido.txt`, en **tres chats nuevos**. No le digas el género, no dejes el nombre en el archivo y no la hagas en el chat donde se escribió. Una sola respuesta no sirve: el mismo audio nos dio tres géneros distintos en tres intentos.

| Resultado | Qué hacer |
|---|---|
| 3 de 3, o 2 de 3 y la otra es un género vecino | Sigue con la imagen |
| Vacía o cortada | No cuenta. Repítela |
| La misma respuesta equivocada | Revisa primero la velocidad y después la seña. `python musica.py velocidades` hace tres versiones (igual, doble y mitad); prueba las tres a ciegas. Si el ritmo lo lleva el rasgueo, pon `ritmo=True` en esa parte para que también cambie |
| Respuestas distintas cada vez | No hay ritmo reconocible: falta el bajo o el contratiempo, o la melodía tapa todo |

**El oído también se equivoca.** Inventa instrumentos: en un clip sin güiro describió «el güiro largo-corto-corto». Créele más al género que al «por qué», y revisa en `cancion.py` que exista lo que menciona. Con acordeón y bajo tiende a decir cumbia. Por eso haz dos controles: una grabación real de tu género (si no la reconoce, no sirve de juez) y un clip de otro género hecho con esta plantilla (si también le pone el tuyo, su «sí» vale poco). Lo mejor es que además lo oiga una persona que baile ese género.

Con cuatro rondas basta. Si no le atina, párate antes de dibujar, díselo al usuario con los resultados tal cual y pregúntale si sigue con la imagen. No escribas «ya suena a huayno» si nadie lo escuchó.

Cuando el género se reconoce, usa la prueba 2 para pulir: pone tu clip junto a una referencia. Un 7 solo no dice nada; un 7 cuando la referencia saca 9, sí. A nosotros nos quedó 7.5 contra 9.

Si tú no tienes cómo mandar audio a otra IA, detente aquí, dale al usuario `clip.wav` y el texto de la prueba, y espera sus tres respuestas.

### Lo que arregló cada queja
| Queja | Arreglo |
|---|---|
| Suena a videojuego | Notas largas con el 9, segunda voz `M2`, timbre `acordeon` o `cuerda` |
| El bajo zumba o no se oye en el teléfono | Entre `baja=24` y `12`; notas que llenen el pulso. El segundo armónico ya va incluido |
| El güiro parece estática | Menos dientes: 14 en un raspado de 0.15 s |
| Suena tieso | Acentos distintos en cada golpe (hasta 3 dB) y el acorde 15 ms tarde |
| La melodía tapa todo | `volumen=-2` en esa parte |

## 2. Los tiempos
`sola` es cuántos pulsos toca cada instrumento sin los demás. El total es la suma de las solas, más `PAUSA`, más `JUNTAS`. Con 100 pulsos por minuto, un pulso son 0.6 s.

- La parte final es el premio: al menos un tercio del video.
- La melodía y el bajo piden unos 4 segundos cada uno; los demás, 2. En un video de menos de 15 s, al menos 2 segundos para la melodía y 1 segundo para la percusión.
- Plan que ya funcionó para 12 a 15 s: tres acordes, `JUNTAS=12`, solas de 2, 2, 2 y 4 pulsos, `PAUSA=1`. A 94 pulsos por minuto son 14.7 s.
- La pausa de un pulso antes del final no se quita: hoja vacía y contador ya en el último número.
- La vuelta de cada instrumento tiene que caber entera en `JUNTAS`. El programa avisa si no.

## 3. La imagen
`node render.mjs foto pagina.html cuadro.png 9` saca un cuadro. Empieza por uno de la parte final y otro con la fórmula más larga.

- Los colores van en `PALETA` y en `color` de cada parte. Cada color se tiene que leer sobre el fondo, también en letra chica.
- Para un aspecto propio, cambia las funciones `hoja`, `titulo` y `trazo` de `pagina.html`: un pizarrón, un plano azul, una servilleta. Ese es el lugar para ser original; con la plantilla sin tocar, tu video se parece a los demás.
- `hoja(g, onda)`: `onda` mueve la cuadrícula y solo existe en la parte final. `titulo(g, sec)`: `sec.ks` viene vacío en la pausa. El título y el lema terminan arriba de 395, porque el contador va en 462. Si cambias `LETRA`, revisa que tenga ⌊ y ⌋.
- Cambia también `LEMA`: es la frase del ejemplo.
- No copies el fondo, la tipografía ni el letrero de otro canal. Con capturas de un canal y un pedido de dos renglones, a nosotros nos salió el mismo canal otra vez.
- Cada franja salta como una sola pieza con su golpe. Si la nota se inclina, parece que el tono se resbala.
- Nada importante debajo de 1620 ni a la derecha de 950 en la mitad de abajo: ahí van los botones.
- Los `AVISO` que salen en el render son letras demasiado chicas o fórmulas que se pasan. Arréglalos.

## 4. El orden
1. `cancion.py` y `python musica.py`. Lee los avisos.
2. La prueba a ciegas, máximo cuatro rondas. Si no pasa, pregunta antes de seguir.
3. `python musica.py medir`. El tono contra la curva debe quedar en menos de 0.1 semitonos de mediana, y fuera de las ecuaciones el volumen es 0.
4. Un cuadro quieto del final. Después los demás.
5. `node render.mjs fotos pagina.html panel.jpg 0 0.5 1 1.5 2`: mira un cuadro cada medio segundo.
6. El video, con la línea que imprime `musica.py`.
7. Mira el arranque, la pausa y los últimos ocho cuadros, donde entra la hoja del principio. El último cuadro es igual al primero.
8. Repite la prueba 1 con el audio del video ya hecho: `ffmpeg -i final.mp4 -ss [el segundo que imprime musica.py] -vn clip-final.wav`.

Si otra sesión que no dibujó nada revisa los cuadros, mejor: dale el panel y pídele máximo ocho defectos con su segundo exacto. A nosotros nos encontró que en un teléfono las notas del final parecían migajas.

## Al entregar
Di qué contestó la IA que escuchó, las veces que se equivocó incluidas, y qué quedó débil.
