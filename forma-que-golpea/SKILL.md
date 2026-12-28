---
name: forma-que-golpea
description: Crea shorts verticales en 3D donde una figura cambia un poco con cada golpe, los golpes se aceleran hasta volverse una nota y el final cierra en bucle, todo con código (three.js para la imagen y Python para el sonido). Úsalo cuando el usuario pida un short satisfactorio de geometría, física o transformación, del tipo «¿cuándo X se vuelve Y?».
---

# Forma que golpea

Una regla, una pregunta y un golpe que se repite cada vez más rápido. Nadie habla. La imagen y el sonido salen de la misma lista de tiempos.

## Lo que necesitas del usuario
- La pregunta: «¿Cuándo X se vuelve Y?». X y Y deben ser lo mismo con otro nombre, y el cambio tiene que ser gradual. Ejemplos: escalera y rampa, goteo y chorro, montón y granos sueltos.
- Sus colores: objeto, suelo y fondo. Si no los da, propón tres y dilo.
- De 4 a 6 capturas del acabado que le gusta, en `ref/`. Son opcionales. Copia el acabado, nunca las figuras, los colores ni los textos.

Con capturas y sin colores propios, el resultado sale igual al canal de las capturas. A nosotros nos pasó en el primer intento.

## 1. La regla
Escribe en una frase qué cambia con cada golpe: «cada escalón es más chico que el anterior». Si necesitas dos frases, busca otra idea. Después decide:
- **Qué se mide.** Un número real con su unidad: `30 cm de escalón`, no solo `30`.
- **La respuesta.** Lo que el espectador ve al final y no esperaba. En la escalera es «nunca»: de cerca, los escalones siguen ahí. Comprueba que sea verdad.

## 2. El ritmo, antes de dibujar
    python ritmo.py --de 1 --a 440 --sube 9 --sostiene 1 --lenta 3 --factor 125 --sigue 1.5 --dur 16

En Windows, si `python` no responde, usa `py -3`.
Crea `golpes.json` y `golpes.js`. Cada golpe trae el segundo del video (`t`), el segundo de la física (`u`), los segundos desde el golpe anterior (`espera`) y si cae en la cámara lenta (`lenta`). Anima con `u`: durante la cámara lenta, `u = inicio_lenta + (t - inicio_lenta) / factor`. No inventes otros tiempos.
- El primer golpe cae en el primer cuadro o en el segundo. Un segundo de espera al inicio es el error más caro.
- Con velocidad constante, el tamaño del paso es `velocidad × espera`. Así la imagen acelera sola y las medidas son reales.
- Pasando de unos 20 golpes por segundo, el oído deja de separarlos. A 440 suena la nota la. Si a esa velocidad las piezas quedan demasiado finas, usa `--a 220`: también es la, una octava abajo.
- `--factor` es cuántas veces más lento va la cámara lenta. Entre 3 y 5 golpes por segundo se oyen sueltos: con 440, un factor de 125.
- `--sigue` es cuánto dura el tono después de la cámara lenta. Deja de 1 a 1.5 segundos sin golpes al final, para que la cámara regrese y la escena se reinicie.

Luego `python sonido.py` escribe `sonido.wav`. Cambia el material (piedra, madera, metal o agua) en la línea `QUE`. No agregues la nota aparte ni pongas música encima.

## 3. La escena
- Un `index.html` con un canvas 2D de 1080x1920 como primer canvas del documento. Ahí copias el canvas de WebGL (`preserveDrawingBuffer: true`) y encima dibujas los textos.
- `window.draw(t)` dibuja el segundo `t`, y el mismo segundo siempre da el mismo cuadro. Nada de estado guardado entre cuadros ni `Math.random()` sin semilla. Pon `window.listo=false` al inicio y `true` cuando todo esté cargado.
- Importa three.js con ruta relativa: `./node_modules/three/build/three.module.js`. Los tiempos se cargan con `<script src="golpes.js">`, porque `fetch` no funciona al abrir el archivo directamente.
- Cámara en tres cuartos y un poco desde arriba, para que se vea la cara superior del suelo. Con la cámara muy baja, la escalera parece una tabla.
- El objeto queda casi fijo en el centro y el suelo pasa por debajo. Ocupa cerca de un tercio del ancho.
- Tres luces: principal con sombra blanda, relleno suave y contorno. Más una sombra de contacto debajo del objeto.
- Entre dos golpes, una parábola con gravedad constante. Al tocar, un aplastamiento corto.
- Si lo que cae son piezas, como gotas o granos, el recipiente queda fijo. Cada pieza sale en `u - raíz(2 × altura / gravedad)` para tocar justo en `u`.

## 4. Los textos
Arriba, la regla en letra chica y la pregunta en dos líneas. Cerca, el número que cambia. Abajo, los golpes por segundo sobre una pastilla oscura. Nada importante por debajo de `y = 1550`: ahí van los botones de los Shorts. Ningún texto toca el objeto. Durante el tono sostenido muestra el valor de `--a`, no `1 / espera`, que salta por el redondeo. Cambia esta distribución si quieres que el video se reconozca como tuyo.

## 5. El premio y el bucle
- Después del tono, cámara lenta de unos 3 segundos en el punto de contacto. Los golpes vuelven a oírse uno por uno y cada parte se enciende al tocarla. Escribe cuántas veces más lento va, con el número real. La respuesta aparece un segundo después de entrar, en un espacio libre; si el objeto llega hasta arriba, corre la cámara a un lado.
- De cerca, el objeto puede quedar como una pared de color. Deja a la vista una franja o una curva para que se reconozca.
- El último cuadro es igual al primero. Dibuja los primeros golpes también en `t + duración`, porque su caída empieza antes del corte, y oculta los números mientras no haya golpes. Si el inicio queda flojo, gira el bucle: mueve imagen y sonido la misma cantidad de cuadros.

## 6. El orden de trabajo
Copia `ritmo.py`, `sonido.py` y `render.mjs` a la carpeta del video.

1. Ritmo. 2. Un solo cuadro quieto con todo el acabado. 3. Los tres primeros golpes. 4. Todo lo demás. 5. Sonido.

Para mirar tu trabajo:

    node render.mjs foto index.html cuadro.png 3.2
    node render.mjs fotos index.html panel.jpg 0 0.5 1 1.5
    node render.mjs video index.html final.mp4 0 16 sonido.wav

## 7. La comprobación, con números
Escribe un programa corto que confirme:
- En cada golpe, la distancia entre el objeto y el suelo es cero. Entre golpes nunca lo atraviesa. Si el objeto es más grande que el escalón, se apoya en los bordes, no en el centro.
- El cuadro final y el cuadro 0 son iguales, y el sonido no truena en la unión.
- El número en pantalla coincide con el paso que se está viendo.

Después mira cuadros seguidos, no solo sueltos: los tres primeros golpes, la entrada y la salida de la cámara lenta y la unión del bucle. Si entre 20 y 60 golpes por segundo el suelo parece ir hacia atrás, sube el desenfoque de movimiento en ese tramo: promedia de 8 a 16 instantes por cuadro con `globalAlpha = 1 / (i + 1)`.

Para ver cuadros seguidos en una sola imagen:

    ffmpeg -ss 11 -i final.mp4 -vf "scale=270:-1,tile=8x3" -frames:v 1 tira.jpg

## 8. La revisión
Pide que otra sesión, que no haya dibujado nada, compare tu video con las referencias y entregue como máximo ocho defectos, con el segundo exacto y la corrección. Con cinco rondas basta. Si todavía no convence, cambia de pregunta.
