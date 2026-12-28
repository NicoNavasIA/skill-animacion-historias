# El pedido del video

Cópialo completo y cambia la pregunta, los objetos y los colores. `golpes.json` sale de `ritmo.py`, y `ref/` es la carpeta con tus capturas.

## Pedido

```text
Vas a programar un short vertical en 3D que responde una pregunta: ¿cuándo una escalera se vuelve rampa? Una pelota baja rebotando por una escalera. Cada escalón es más chico que el anterior, así que los golpes llegan cada vez más rápido, hasta que se juntan en una sola nota. Todo sale de código: three.js para la imagen y Python con numpy para el sonido. 1080x1920, 30 cuadros por segundo, 16 segundos, en bucle perfecto.

MATERIAL
- golpes.json: el segundo exacto de cada golpe, de 1 por segundo a 440 por segundo. La imagen y el sonido leen este mismo archivo. No inventes otros tiempos.
- ref/: cuadros del estilo que busco. Copia el nivel de acabado y el orden de la pantalla. No copies las figuras, los colores ni los textos.

LA REGLA
1. La pelota avanza a velocidad constante. El ancho de cada escalón es esa velocidad por el tiempo entre dos golpes: el primero mide 30 cm, los últimos 0.7 mm. La pendiente nunca cambia. La escalera completa existe desde el inicio; lo que cambia es dónde va la pelota.
2. Entre dos golpes la pelota hace una parábola con gravedad constante. Los primeros rebotes son altos y los últimos casi no se ven. Al tocar se aplasta un poco y recupera su forma.

EL MUNDO
3. Cámara en tres cuartos, un poco desde arriba. La pelota queda casi fija en el centro y la escalera pasa por debajo, bajando hacia la derecha.
4. Pelota de esmalte coral con una franja crema, para que se note que gira. Escalera de piedra color crema, gruesa, con canto claro y costado más oscuro. Fondo violeta índigo con luz suave en el centro; no negro.
5. Luz principal con sombra blanda, luz de contorno y sombra de contacto debajo de la pelota. En los golpes grandes, polvo fino y una sacudida mínima de cámara.

LOS TEXTOS, EN ESPAÑOL
6. Arriba, fijos: una línea chica "Cada escalón es más chico que el anterior." y el título en dos líneas "¿CUÁNDO UNA ESCALERA SE VUELVE RAMPA?". Debajo, el contador en amarillo con la medida del escalón: "30 CM", y al final "0.7 MM".
7. Abajo, los golpes por segundo. A 440: "440 golpes por segundo = la nota la".
8. Letra gruesa y limpia. Ningún texto tapa la pelota ni se sale del cuadro.

LOS TRES ACTOS
9. De 0 a 11 s: baja y acelera. A los 10 s ya parece una rampa lisa.
10. De 11 a 14 s: "CÁMARA LENTA". La cámara se mete hasta el punto de contacto, unas 150 veces más cerca. Los escalones siguen ahí, perfectos. La pelota pasa de uno a otro y cada uno se enciende al tocarlo. Texto: "Nunca. Sigue siendo una escalera."
11. De 14 a 16 s: la cámara sale, la rampa termina, la pelota salta al vacío y cae hacia el primer escalón de una escalera nueva. El último cuadro es igual al primero.

EL SONIDO
12. Cada golpe es un sonido corto y seco de piedra con cuerpo grave. Al juntarse forman solos la nota; no pongas la nota aparte. En cámara lenta vuelven a oírse uno por uno, agudos y pequeños. Aire en el salto. Sin música.

CÓMO TRABAJAR
13. Primero un solo cuadro quieto. Míralo junto a las referencias y corrígelo hasta que tenga el mismo acabado. Después anima.
14. Comprueba con números, no solo con la vista: en cada golpe la pelota toca el escalón, nunca lo atraviesa ni flota, y el cuadro 480 es igual al cuadro 0.
15. Al final revisa un cuadro cada medio segundo, y cuadro por cuadro los tres primeros golpes, la entrada a la cámara lenta y el cierre del bucle. Corrige y vuelve a mirar.
```

## Correcciones después de la revisión

```text
Otra persona comparó tu video con el original y lo dejó pasar con estos retoques. Corrígelos:
1. El inicio es débil: el primer golpe llega hasta el segundo 1. El bucle es circular, así que gira imagen y sonido 29 cuadros: el video abre un cuadro antes del golpe y el salto queda como final.
2. El contador va atrasado: usa el escalón al que va cayendo la pelota, y saca los golpes por segundo del mismo dato.
3. "30 CM" no dice qué mide. Escribe "30 cm de escalón" y ponle encima una línea de medida amarilla, con topes, tan ancha como el escalón que se ve en pantalla. La línea se encoge con él.
4. En la cámara lenta no se reconoce la pelota. Haz que la franja crema cruce el cuadro y señálala una vez con una línea fina: "la pelota".
5. El texto de abajo se pierde sobre la piedra: ponlo sobre una pastilla oscura. Sube "Nunca. Sigue siendo una escalera."; la parte de abajo la tapa la interfaz de los Shorts.
6. La cámara lenta suena débil: sube los golpecitos 4 o 5 dB, dales un poco de cuerpo grave y escribe cuántas veces más lento va, con el número real.
7. Entre 7.3 y 8.6 s la escalera parece girar al revés, como las ruedas en el cine. Más desenfoque de movimiento ahí y que los escalones chicos se fundan un poco antes.
8. "= la nota la" se lee cortado. Escribe "= nota LA".
```
