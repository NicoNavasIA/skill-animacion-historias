# Los pedidos del video

Van completos y en orden, con lo que salió mal en cada uno. El pedido 2 tiene un error en el ritmo: si lo copias, cambia los puntos 6 a 10 por los de la corrección final. `ref/` es la carpeta con tus capturas.

## Pedido 1: dos renglones
Se tardó menos de cuatro minutos.

```text
Haz un short vertical animado con código, en el estilo de las imágenes de ref/: cinco ecuaciones que se dibujan y suenan una por una, y al final todas juntas forman una cumbia. Título: y = cumbia. Con sonido.
```

**Qué salió mal.** Imitó al canal de las capturas: el mismo gris, la misma letra, la misma palabra en rojo. La música se reconocía, pero sonaba a consola vieja. GPT-6.3 Astra, que sí puede escuchar, le puso 6 de 10.

## Pedido 2: completo
Catorce minutos en Claude Code. También se lo di igual a Gemini 4 Neon, que se tardó diecisiete y medio.

```text
Vas a programar un short vertical donde cinco ecuaciones se dibujan y suenan una por una, y al final tocan juntas una cumbia. La línea que se ve ES el sonido: si sube, el tono sube. Todo sale de código: canvas 2D para la imagen y Python con numpy para el sonido. 1080x1920, 30 cuadros por segundo, 27 segundos exactos (810 cuadros), en bucle.

MATERIAL
- ref/: cuadros del estilo que busco. Copia la claridad y el orden de la pantalla: un contador, una gráfica, una fórmula y nada más. No copies los colores, el fondo, el letrero de la esquina ni las fórmulas.

LA REGLA QUE NO SE ROMPE
1. Una sola fuente. funciones.py define cada ecuación y(x), con x en pulsos. De ahí salen la curva (curvas.js) y el sonido. Lo que no está en la ecuación no suena: cero muestras, cero grabaciones.
2. Tono: f = 220 · 2^(y/12) Hz, o sea que y va en semitonos desde La3. El oscilador sigue la curva muestra por muestra, con fase continua. Donde la ecuación no existe, hay silencio y no hay línea.
3. La fórmula escrita en pantalla es la misma que se calcula. Si simplificas una, simplificas las dos.
4. Comprueba con números: mide el tono del audio de cada ecuación contra su curva en varios puntos y anota la diferencia en semitonos.

LA MÚSICA
5. 100 pulsos por minuto: un pulso son 18 cuadros y un compás de cuatro son 72. Acordes del final, uno por compás: La menor, Re menor, Mi7, La menor.
6. 1/6 Güiro. Un raspado largo y dos cortos cada dos pulsos: largo en 0, cortos en 1 y en 1.5. El raspado es una línea que tiembla tan rápido que se vuelve mancha: los dientes del güiro.
7. 2/6 Bajo. Tumbao de cumbia: la raíz en el pulso 1, silencio, y en los pulsos 3 y 4 la tercera y la quinta. Cada nota cae desde arriba y se queda. Grave y redondo, pero que se oiga en un teléfono: agrégale armónicos.
8. 3/6 Tambora. Golpe grave en cada pulso con una caída exponencial de tono, y un golpe extra antes de cerrar el compás.
9. 4/6 Conga. Un golpe seco en el pulso 2 y dos abiertos en 4 y 4.5. Ese "tum-tum" es lo que hace que suene a cumbia.
10. 5/6 Acordeón. La melodía completa es un número, y cada cifra es una corchea: 05535085 06646054 05524032 32101000. El 0 es silencio; del 1 al 9 son los grados de La menor armónica desde La4. La ecuación saca la cifra con división y módulo. Dos voces apenas desafinadas entre sí para que suene a acordeón.
11. 6/6 Las cinco juntas, cuatro compases. Mezcla: bajo y tambora sostienen, el güiro se oye siempre, la melodía manda.

LOS TIEMPOS, EN CUADROS
12. Güiro 0 a 72. Bajo 72 a 216, dos compases. Tambora 216 a 288. Conga 288 a 360. Acordeón 360 a 504, dos compases. De 504 a 522, silencio total, la hoja vacía y el contador ya en 6/6. De 522 a 810, todas juntas. El primer raspado se oye en el cuadro 0.
13. Cada curva se dibuja de izquierda a derecha con la punta exactamente donde va el sonido.

LA IMAGEN
14. Una hoja de cuaderno de matemáticas: papel crema, cuadrícula azul claro, margen rojo a la izquierda y agujeros de espiral. Los ejes con tinta azul marino. Cada ecuación tiene su plumón: güiro verde, bajo morado, tambora rojo, conga naranja, acordeón rosa fuerte. Trazo grueso, de 9 a 12 píxeles, con la textura mínima de un plumón. En la punta, un punto sólido que salta un poco con cada golpe.
15. Arriba, "y = cumbia", con "cumbia" escrita en grande y con carácter. Debajo, "cada sonido es una ecuación". Después el contador, "1/6", y el nombre del instrumento. Bajo la gráfica, la fórmula bien compuesta (fracciones, exponentes, llaves), de 34 píxeles o más y en tres líneas como máximo. Nada importante en los 300 píxeles de abajo ni en los 130 de la derecha: ahí van los botones.
16. El premio, en 6/6: las cinco curvas a la vez, cada una en su franja y en su color, y el cuaderno baila. Con cada golpe de tambora la cuadrícula hace una onda que sale de la punta y las curvas ya dibujadas saltan con su propio instrumento. Las líneas se deforman, nada tiembla al azar. La fórmula es y = y₁ + y₂ + y₃ + y₄ + y₅, cada término con su color, y se enciende cuando suena.
17. El cierre: en los últimos ocho cuadros la hoja se pasa y debajo está la hoja del principio. El último cuadro conecta con el primero.

EL SONIDO
18. Estéreo, 48 kHz, alrededor de -13 LUFS, pico de -1 dB. Sin chasquidos al empezar y terminar cada nota. Nada de reverberación larga.

CÓMO TRABAJAR
19. Primero el sonido. Si no suena a cumbia con las cinco juntas, lo demás no importa. Revisa el ritmo con el espectrograma y con la lista de golpes.
20. Después un solo cuadro quieto, el 640. Míralo junto a las referencias y corrígelo hasta que tenga el mismo orden. Luego anima.
21. Al final mira un cuadro cada medio segundo, y cuadro por cuadro el arranque, el silencio y el cierre del bucle. Corrige y vuelve a mirar.
```

**Qué salió mal.** La hoja quedó muy bien y el tono, casi perfecto: una centésima de semitono de error. La música empeoró, 4 de 10 en las dos IA. Gemini, sin pistas, dijo banda sinaloense, música de videojuego y reguetón, una cosa distinta cada vez.

La culpa era del pedido. Escribí dónde cae cada golpe, pero no cómo suena, no puse nada a contratiempo y, lo peor, **escribí el ritmo a media velocidad**: el güiro (punto 6) da su vuelta cada dos pulsos y el bajo y los tambores (puntos 7 a 9), cada cuatro. En ese momento no me di cuenta.

## Pedido 3: lo que dijo el oído
`d2` es la carpeta del pedido 2 y `d4` su copia para corregir.

```text
Tú no puedes oír, así que otra inteligencia artificial escuchó tu cumbia. Le puso 4 de 10: "suena a videojuego viejo, a banda de juguete". La imagen se queda. La música se rehace en d4, que es una copia de d2. Sigue siendo una sola fuente: funciones.py manda en el sonido, en la curva y en la fórmula.
1. Falta el relleno a contratiempo, que es lo que mece a una cumbia. La conga y la tambora se juntan en una sola ecuación, "tambores": grave en los pulsos 1 y 3, seco en el 2, abiertos en 4 y 4.5. La ecuación 4 ahora es "teclado": un acorde corto en cada medio pulso (0.5, 1.5, 2.5, 3.5), tres líneas a la vez. La menor: 0, 3, 7. Re menor: 0, 5, 8. Mi7: -1, 5, 7. Siguen siendo cinco ecuaciones, 27 segundos y los mismos cuadros.
2. La melodía era puro golpecito. Ahora la cifra 9 significa "la nota sigue". Del 1 al 8: sol#4, la4, si4, do5, re5, mi5, fa5, la5. N = 69064690 79075790 69053543 29902468. Las notas largas se dibujan largas.
3. El acordeón sonaba a trompeta de alarma. Dos lengüetas desafinadas ±5 centésimas, ataque de 15 ms, salida de 70 ms, casi nada arriba de 4 kHz, un vibrato leve (5 Hz) en las notas largas, y 4 dB menos.
4. El bajo zumbaba como motor. Fundamental de seno o triángulo entre 55 y 110 Hz, segundo armónico a -12 dB, ataque de 6 ms. Que la raíz dure casi dos pulsos y las otras dos uno: que camine, no que pique.
5. El güiro sonaba a estática. Largo de unos 250 ms y dos cortos de 80 ms, con los cortos 3 dB abajo. Cada diente es un clic separado, entre 2 y 7 kHz, unos 30 dientes en el largo. Se tiene que oír siempre.
6. Los tambores, con cuerpo: el grave redondo, el seco como un aro de madera, los abiertos con un tono claro de conga que dure 150 ms. Acentos distintos en cada golpe, hasta 2 dB.
7. Que la mezcla suene llena en un teléfono: bajo y teclado sostienen, la melodía manda sin gritar.
```

**Qué salió mal.** Mejoró el sonido, no el género. Con la prueba a ciegas, Gemini contestó reguetón cuatro de cuatro veces. El ritmo seguía a media velocidad, porque aquí repetí el mismo error en el punto 1.

## Pedido 4: lo que dijo el ojo
Salió de otra sesión que no había dibujado nada.

```text
Otra sesión, que no dibujó nada, comparó tu video con los originales y lo dejó pasar con estos retoques de imagen. Corrígelos en d4:
1. En 6/6 la melodía se pierde: las notas se ven como migajas en un teléfono. Trazo de 8 píxeles y la franja más alta para el acordeón. El güiro, más bajito y al 60 %. Franjas: güiro 560 a 620, acordeón 650 a 870, teclado 900 a 1000, tambores 1030 a 1135, bajo 1160 a 1260. Halo de la punta: 18 píxeles.
2. Hay un cuarto de pantalla vacío abajo. Baja el eje x de 1175 a 1275 y las fórmulas 100 píxeles, sin pasar de 1600.
3. La onda del cuaderno inclina las notas largas y parece que el tono se resbala. Cada nota de bajo, acordeón y teclado se mueve como una sola pieza. Solo se doblan la cuadrícula, los ejes, el güiro y los tambores.
4. En 5/6 el acordeón usa media gráfica. Ajusta el rango vertical a las notas que de verdad toca.
5. Entre golpes, los cinco términos de la fórmula se apagan a la vez y la suma se borra. Apagado al 75 %; el círculo es la señal de encendido.
6. El primer trazo queda encima del eje y. Dibuja el eje 20 píxeles a la izquierda del cero.
7. En 6/6 las puntas de los trazos están cortadas. Redondas en todo el video.
```

**Cómo quedó.** Los siete puntos se corrigieron. En la parte final las notas todavía se ven apretadas.

## Corrección final: el ritmo a su velocidad
No hay un texto original para este paso: probé versiones del ritmo y pasé la buena a la ecuación. Estos son los números que quedaron. Úsalos en lugar de los puntos 6 a 10 del pedido 2.

```text
6. 1/6 Güiro. Un raspado largo y dos cortos en CADA pulso: el largo entra en 0 y dura 0.26; los cortos entran en 0.5 y 0.75 y duran 0.12. Unos 14 dientes en el largo, que se oigan separados.
7. 2/6 Bajo. Una vuelta cada DOS pulsos: la raíz entra en 0 y dura casi un pulso, la tercera en 1 y la quinta en 1.5. Cada nota cae desde arriba y se queda. Redondo, sin zumbido, con un segundo armónico para que se oiga en un teléfono.
8. 3/6 Tambores. Una vuelta cada DOS pulsos: grave en 0, aro seco en 1 y dos abiertos de conga en 1.5 y 1.75.
9. 4/6 Teclado. Un acorde corto a contratiempo en cada pulso: entra en 0.525 y se apaga en 0.8. Tres líneas a la vez. La menor: 0, 3, 7. Re menor: 0, 5, 8. Mi7: -1, 5, 7. La menor: 0, 3, 7.
10. 5/6 Acordeón. La melodía es un número y cada cifra es una corchea: 69064690 79078765 05765313 29064329. El 0 calla, el 9 alarga la nota anterior y del 1 al 8 son sol#4, la4, si4, do5, re5, mi5, fa5 y la5. Una segunda voz más abajo y más suave. Dos lengüetas apenas desafinadas.
```

**Cómo quedó.** Hice tres versiones con el ritmo corregido. En nueve escuchas a ciegas, Gemini dijo cumbia ocho veces y reguetón una. No es un juez perfecto: después le dijo cumbia también a una norteña y a una bachata mías. Astra puso la música de un video del canal original en 9 y la mía en 7.5.

## Pregunta para el oído
Un chat nuevo, solo el audio de la parte final, sin decirle qué es. Repítela tres veces. Está en `oido.txt`, lista para copiar.

## Si vas a usar otro género
No cambies solo la palabra «cumbia». Cambian el tempo, las células, los acordes y la melodía. Empieza por el sonido, pásalo por la pregunta de arriba y deja el dibujo para después. `SKILL.md` lo explica paso por paso.
