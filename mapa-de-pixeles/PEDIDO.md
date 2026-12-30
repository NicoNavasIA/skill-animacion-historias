# El pedido del video

Cópialo completo y cambia la pregunta, el país y los colores. `datos.js` sale de `mapa.mjs`, y `ref/` es la carpeta con tus capturas. Este pedido es para preguntas de «¿llega?». Para «¿cabe?», cambia las cuentas (1 a 3) y los tiempos (10 a 15) por lo que dice `SKILL.md`. Los miles van con punto porque el video es de Chile; en México van con coma.

## Pedido

```text
Vas a programar un short vertical en pixel art que responde una pregunta: si acuestas a Chile sobre Europa con la punta norte en Lisboa, ¿llega hasta Moscú? El espectador apuesta en el primer segundo, y cada nota de la música coloca 100 km de Chile sobre el mapa. Todo sale de código: canvas 2D para la imagen y Python con numpy para el sonido. 1080x1920, 30 cuadros por segundo, 20 segundos, en bucle.

MATERIAL
- datos.js: contornos reales en longitud y latitud (Natural Earth) de Chile y de las tierras alrededor de Europa, y las coordenadas de las ciudades. No dibujes ningún mapa de memoria.
- ref/: cuadros del estilo que busco. Copia el nivel de acabado y el orden de la pantalla. No copies las figuras, los colores ni los textos.

LAS CUENTAS, ANTES DE DIBUJAR
1. La Tierra es una esfera de 6371 km de radio. Prohibido girar a Chile sobre un mapa plano: se deforma y la respuesta sale falsa. Pasa cada punto a un vector en 3D, gira la esfera completa para que la punta norte de Chile caiga en Lisboa y la punta sur quede en la línea más corta hacia Moscú, y proyecta después.
2. Proyección equidistante (acimutal) centrada en la mitad de la ruta, con el norte hacia arriba. Chile de pie y Chile acostado van a la misma escala, en los mismos píxeles por kilómetro.
3. Comprueba con números: Lisboa-Moscú = 3906 km, largo de Chile = 4271 km, sobran 365 km. Chile acostado debe medir lo mismo que de pie, con menos de 1 % de diferencia.

EL MUNDO
4. Una cuadrícula de celdas visibles, todas iguales, con relieve: canto claro arriba, sombra abajo. Nada de líneas suaves ni letras vectoriales.
5. Mapa de día: mar turquesa claro con un oleaje de píxeles muy leve, tierra color arena con una costa más clara y sombra dura hacia el mar, y Chile en rojo brasa con las celdas del borde más oscuras. Sin fronteras ni banderas.
6. Chile se tiene que reconocer por la silueta: largo, flaco, recto arriba y roto en islas en el sur. Si parece un gusano, la celda es demasiado grande.

LOS TEXTOS, EN ESPAÑOL
7. Dibuja tu propia letra de píxeles, de 5x7, con acentos y con ¿?. Azul marino sobre una placa crema con marco. El dato importante, en rojo.
8. Arriba, la pregunta en dos o tres líneas: "¿CHILE LLEGA DE LISBOA A MOSCÚ?". Abajo del mapa, el contador grande: "2.300 KM". Con punto de miles.
9. En el mapa, Lisboa y Moscú siempre marcadas. Madrid, París, Praga, Varsovia y Minsk aparecen cuando Chile pasa a su altura. Ninguna etiqueta tapa a Chile, a otra etiqueta ni se sale del cuadro.

LOS TIEMPOS
10. 0 a 2 s: desde el primer cuadro se ven Europa, Chile de pie a la izquierda con su tamaño real y la pregunta completa. Una línea punteada une Lisboa y Moscú.
11. 2 a 2.6 s: placa nueva, "CADA NOTA: 100 KM".
12. Desde 2.67 s, una nota cada 8 cuadros exactos. En cada una, un tramo de 100 km se apaga en el Chile de pie, vuela y cae en su lugar sobre la ruta. Cae justo con la nota, con un rebote corto, y ahí sube el contador.
13. Nota 39: 3.900 KM. La música se detiene un segundo y medio, Moscú parpadea y la placa dice "FALTAN 6 KM. ¿ALCANZA?".
14. Caen las cuatro notas que quedan, la última de 71 km. Destello al pasar Moscú. Contador: "4.271 KM".
15. Final: "SÍ. Y LE SOBRA UNA SUIZA." y el tramo que pasó de Moscú se separa con una llave que dice "365 KM". Se lee al menos 2 segundos. En el último medio segundo Chile vuela de regreso y el último cuadro es igual al primero.

EL SONIDO
16. Chiptune hecho por ti: melodía de onda cuadrada, una nota por tramo, subiendo por una escala mayor para que se sienta el avance. Bajo de triángulo y un golpe suave de ruido al caer. En la pausa, un redoble que sube. Al pasar Moscú, un arpegio de victoria. Alrededor de -14 LUFS y sin tronar en la unión del bucle.

CÓMO TRABAJAR
17. Primero un solo cuadro quieto, el del segundo 8. Míralo junto a las referencias y corrígelo hasta que tenga el mismo acabado. Después anima.
18. Al final revisa un cuadro cada medio segundo, y cuadro por cuadro el arranque, la pausa de Moscú y el cierre del bucle. Corrige y vuelve a mirar.
```

## Correcciones después de la revisión

```text
Otra persona comparó tu video con los originales y lo dejó pasar con estos retoques. Corrígelos:
1. El premio no se entiende: dice "una Suiza" y Suiza no aparece. Al decirlo, separa el tramo que sobró, agrándalo 3 veces y bájalo al espacio vacío del norte de África. Junto a él, a la misma escala, la silueta real de Suiza, roja con cruz blanca. Etiquetas: "365 KM" y "SUIZA: 353 KM".
2. Los primeros dos segundos están quietos. Que Chile se levante un poco, se incline hacia la ruta y vuelva a su lugar; que la línea punteada se encienda de Lisboa a Moscú y la etiqueta de Moscú salte una vez. El cuadro 0 no cambia.
3. Falta la apuesta. Mientras no suena ninguna nota, la placa de abajo dice "¿SÍ O NO?" en vez de "0 KM". También en el último cuadro.
4. La regla se va antes de leerla. "CADA NOTA: 100 KM" se queda hasta el segundo 4.8, con las primeras notas cayendo debajo, y después vuelve la pregunta.
5. Los primeros tramos son tan chicos que no se ve qué cae. Que los primeros cuatro vuelen a 2.5 veces su tamaño y lleguen a su tamaño real al aterrizar. El punto de Lisboa va debajo de Chile.
6. Chile no tiene nombre. Ponle la etiqueta "CHILE" mientras está de pie, y quítala con la primera nota.
7. Los tramos que vuelan tapan los nombres de las ciudades. Las etiquetas van siempre encima.
8. El bucle da un salto en el último cuadro: que Chile llegue a su lugar seis cuadros antes y frenando. La música del inicio está floja: súbela 3 o 4 dB. Sube la placa de abajo 30 píxeles; ahí la tapa la interfaz de los Shorts.
```
