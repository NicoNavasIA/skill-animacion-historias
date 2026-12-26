---
name: anatomia-pieza-por-pieza
description: Crea shorts verticales de anatomía animada donde un animal (o una máquina) se construye pieza por pieza, dibujados solo con código en HTML y canvas. Úsalo cuando el usuario pida un short de anatomía, un animal armado hueso por hueso o una historia de problema y solución animada.
---

# Anatomía pieza por pieza

Un animal se arma desde cero. Cada solución trae un problema nuevo, y su nombre aparece hasta el final. Todo se dibuja con código: sin imágenes, sin video generado y sin librerías.

## Lo que necesitas del usuario
- El tema: un animal o un objeto con un problema difícil de creer.
- La narración en audio, y una lista con el segundo en que empieza y termina cada palabra (`palabras.json`). Si solo hay audio, saca tú los tiempos.
- De 6 a 8 capturas del acabado que quiere, en `ref/`. Copia el acabado, nunca el animal, la composición ni los textos de otro canal.

Si el usuario solo da el tema, escribe primero el guion, espera su aprobación y pídele la voz; los tiempos salen de ese audio.

Formato de `palabras.json`, en segundos: `[{"w":"Pero","t0":4.37,"t1":4.48}]`. El guion manda: alinea los tiempos con `guion.txt` y nunca copies en pantalla lo que oyó el transcriptor. Incluye la lista dentro del código, porque `fetch` no funciona al abrir el archivo directamente.

## 1. La historia
1. Abre con un reto en una frase.
2. Encadena de 5 a 7 pares: «Pero» (algo falla) y «Así que» (la pieza que lo arregla). Cada arreglo provoca la falla siguiente.
3. Di el nombre hasta la última frase.
4. Límite: unas 14 frases y 60 segundos.
5. Comprueba cada dato en una fuente seria. Si las fuentes no coinciden, usa una cifra prudente o quítala.

Mira `ejemplo/guion.txt`.

## 2. La silueta, antes de cualquier detalle
Esta es la revisión que más tiempo ahorra. Dibuja al animal como una mancha de un solo color y contesta:
- ¿Se reconoce sin color ni plumas ni pelo?
- ¿La postura es la que tiene en la vida real? ¿En qué se apoya?
- ¿La cabeza, el pico o el hocico, el cuello y las patas guardan su proporción?
- ¿Alguna parte flota o cuelga sin motivo?

No sigas hasta que las cuatro estén bien. Nuestro primer pájaro carpintero tenía un acabado excelente, pero estaba sentado en el aire y tenía pico de cuervo.

## 3. El acabado
- Corte de perfil, sin piel. El animal ocupa más de la mitad del cuadro, entre el 15 % y el 65 % de la altura. Si debajo queda una zona vacía, acerca la cámara o baja el suelo.
- Músculos en forma de huso: rojo vivo al centro, crema en las puntas, fibras finas que siguen la curva, brillo arriba y sombra abajo.
- Huesos crema con luz de un lado y sombra del otro, y contorno café delgado. Vértebras y costillas, una por una.
- Detrás de las costillas, un hueco vino oscuro con los órganos. Las patas y alas del fondo van más oscuras.
- Fondo claro en cuatro capas: cielo con rayos, paisaje borroso, el lugar donde vive y hojas desenfocadas al frente.

## 4. El movimiento
- Un `index.html` con un solo canvas de 1080x1920 y una función global `window.draw(t)`, con `t` en segundos. Puedes separar el código en varios `.js` locales, siempre que abra sin servidor. Si preparas texturas antes, pon `window.listo=false` y cámbialo a `true` al terminar. El mismo segundo siempre da el mismo dibujo: nada de `Math.random()` sin semilla.
- Empieza con un cuerpo base incompleto y nunca muestres una pieza antes de su frase.
- El problema se ve: algo se rompe, se cae o salta en pedazos. La solución entra de golpe, con destello, rebote corto y polvo.
- La dirección del movimiento coincide con lo que dice la voz: si resbala, primero se desliza; si se va de lado, gira hacia un lado.
- Todo golpe lleva anticipación, impacto y retroceso, y el resto del cuerpo lo acompaña.
- Alterna cuerpo entero y detalle, con un plano nuevo cada 4 a 6 segundos. La cámara siempre avanza un poco.
- La cabeza nunca queda cortada por el borde, salvo en un detalle hecho a propósito.
- El último cuadro se funde con el primero para que el video se repita sin que se note.

## 5. Los textos
- Una palabra a la vez, siempre a la misma altura, cerca del 72 % del cuadro. Letra muy gruesa, blanca, con contorno oscuro.
- La palabra clave de cada frase, en amarillo, en mayúsculas y más grande.
- Arriba, una pregunta tuya durante los primeros dos segundos y medio. Después, solo números o nombres de piezas.
- Ningún texto encima del animal ni a menos de 120 px del borde. En los detalles, encuadra la acción por encima del 65 % de la altura y pon los números en el fondo libre, con una línea hacia la pieza.

## 6. El orden de trabajo
Copia `render.mjs` a la carpeta del video y trabaja ahí.

1. Silueta. 2. Un solo cuadro quieto con todo el acabado, comparado con `ref/`. 3. Los primeros 15 segundos. 4. El resto.

Para mirar tu trabajo:

    node render.mjs fotos index.html panel.jpg 0.5 1 1.5 2
    node render.mjs foto index.html cuadro.png 3.2
    node render.mjs video index.html final.mp4 0 55 voz.mp3

Entrega el video solo con la voz. Si el usuario quiere efectos de sonido, ponlos en los golpes y más bajos que la voz.

## 7. La revisión
Revisa un cuadro cada medio segundo hasta el final. Luego pide que otra sesión, que no haya dibujado nada, compare tu video con las referencias y entregue como máximo ocho defectos, con el segundo exacto y la corrección. Si no puedes abrir otra sesión, revisa tú y dilo en la entrega. Corrige primero la postura y las proporciones, después el movimiento y al final los detalles. Con cinco rondas basta; si todavía no convence, cambia de tema.

## Hazlo tuyo
Cambia la pregunta del inicio, el cierre, los colores y la voz. La cadena de problemas sirve para un volcán, un submarino o un corazón.
