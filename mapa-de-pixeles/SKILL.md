---
name: mapa-de-pixeles
description: Crea shorts verticales en pixel art donde un país real se mueve, se gira o llena otro lugar pieza por pieza, con una nota por pieza, un contador y una respuesta de sí o no, todo con código (canvas 2D para la imagen y Python para el sonido). Úsalo cuando el usuario pida comparar tamaños o distancias en un mapa, del tipo «¿X llega de A a B?», «¿X cabe en Y?» o «¿qué es más grande?».
---

# Mapa de píxeles

Una pregunta de sí o no, una regla corta y una pieza por nota. Nadie habla. El mapa y las medidas son reales.

Hay dos caminos. Elige uno antes de empezar:
- **«¿Llega?»** compara largos. El país se acuesta sobre una ruta y cada nota pone un tramo.
- **«¿Cabe?»** compara áreas. El país se corta en piezas y cada nota rellena un pedazo del otro lugar.

## Lo que necesitas del usuario
- La pregunta. Se contesta con sí o no en un segundo, y el mapa de la pared tiene que haberlo engañado. Ejemplos: «¿Chile llega de Lisboa a Moscú?», «¿México cabe en Groenlandia?».
- Sus colores: mar, tierra o destino, y país. Si no los da, propón tres y dilo. El resto de la tierra va en un tono más oscuro del mar, y el premio en un cuarto color que resalte.
- De 4 a 7 capturas del acabado que le gusta, en `ref/`. Son opcionales. Copia el acabado, nunca las figuras, los colores ni los textos.

Con capturas y un pedido de dos renglones, el resultado salió con los colores del canal de las capturas y con el país acostado completo desde el segundo 4. Se perdió el suspenso.

## 1. La cuenta, antes de dibujar
    node mapa.mjs medir "México" "Groenlandia"
    node mapa.mjs distancia -9.139 38.722 37.617 55.755
    node mapa.mjs parecido 192533 km2
    node mapa.mjs datos datos.js --paises "México,Groenlandia" --caja "-180,20,180,90"

Los nombres van en español o en inglés; `node mapa.mjs lista` los muestra. `datos.js` deja en `window.DATOS` los `paises`, con el nombre tal como lo escribiste, y la `tierra` de la caja (oeste, sur, este, norte). Pide una caja más grande que la pantalla.

| Decide | «¿Llega?» | «¿Cabe?» |
|---|---|---|
| La pieza (30 a 45 en 20 s) | 100 km, un país, una provincia | El área entre 40, redondeada: 50,000 km² |
| La pausa | La pieza que queda más cerca de la meta. Con 39 van 3900 km de 3906: faltan 6 | Cuando quedan de 2 a 4 piezas. Compara lo que falta poner con el hueco |
| El premio | Un país que mida de largo lo que sobra o falta: 365 km son una Suiza (353 km) | Un país con esa área. Si dices que también cabe, tiene que medir menos que el hueco |

Si no hay tensión, en «¿llega?» cambia el tamaño de la pieza. En «¿cabe?» eso no ayuda: si el hueco se ve enorme en la pausa, cambia de pregunta. Para el premio usa `parecido` con `km` o `km2`, y compara largo con largo y área con área.

**Di qué significa «cabe».** México mide 3325 km de punta a punta y Groenlandia 2667: entero no entra, en piezas sí. Ponlo en pantalla desde la primera nota: «MÉXICO, CORTADO EN PIEZAS».

## 2. Gira la Tierra, no el dibujo
Un mapa plano estira lo que está lejos del ecuador. Si giras un país sobre ese mapa, la respuesta puede salir al revés: en Mercator, Chile se queda 6 % corto de Moscú; en la esfera, llega y le sobra. Usa `esfera.js`. La proyección es fiel cerca de su centro: ponlo en medio de la escena, porque a más de 3000 km las áreas ya se estiran. Los dos lugares usan los mismos píxeles por kilómetro.

### «¿Llega?»
```js
const {vector, marco, girar, proyeccion, deRuta, distancia, puntas} = ESFERA;
const [norte, sur] = puntas(DATOS.paises['Chile']);
const A = marco(norte, sur), B = marco(vector([-9.139, 38.722]), vector([37.617, 55.755]));
const largo = distancia(norte, sur), ruta = distancia(B.inicio, vector([37.617, 55.755]));
const mapa = proyeccion(deRuta(B, ruta / 2), [578, 860], 0.22);      // centro de la ruta, píxel, píxeles por km
const pixel = p => mapa.ida(girar(A, B, p));                         // p = vector([lon, lat])
```

### «¿Cabe?»
Cada celda del país ocupa una celda del destino. Aquí `girar(B, A, v)` va al revés: de la pantalla al país.
```js
const {vector, lonLat, marco, girar, proyeccion, dentro} = ESFERA;
const C = 10, W = 1080 / C, H = 1920 / C, PIEZA = 50000, PAIS = 1962286, DESTINO = 2154819;   // km² de medir
const mapa = proyeccion(vector([-41, 59.5]), [785, 1068], 0.26);
const celdas = es => { const s = []; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (es(mapa.vuelta([(x + .5) * C, (y + .5) * C]))) s.push([x, y]); return s; };
const destino = celdas(v => dentro(lonLat(v), DATOS.paises['Groenlandia']));
function llevar(pais, [lon, lat], x, y) {                            // centro del país -> píxel, con el norte arriba
  const A = marco(vector([lon, lat]), vector([lon, lat + 5])), B = marco(mapa.vuelta([x, y]), mapa.vuelta([x, y - 40]));
  return celdas(v => dentro(lonLat(girar(B, A, v)), pais));
}
// el borde redondea: prueba 16 posiciones dentro de una celda y quédate con la más cercana a la proporción real
const meta = destino.length * PAIS / DESTINO, error = s => Math.abs(s.length - meta);
const origen = Array.from({length: 16}, (_, i) => llevar(DATOS.paises['México'], [-102, 24], 465 + i % 4 * C / 4, 1102 + (i >> 2) * C / 4)).reduce((a, b) => error(b) < error(a) ? b : a);
// franjas de 6 celdas para que cada pieza salga casi cuadrada
const fila = (a, b) => a[1] - b[1] || a[0] - b[0], f6 = n => Math.floor(n / 6);
origen.sort((a, b) => f6(a[0]) - f6(b[0]) || fila(a, b));            // de oeste a este
destino.sort((a, b) => f6(b[1]) - f6(a[1]) || a[0] - b[0] || b[1] - a[1]);   // de sur a norte
const corte = k => Math.round(origen.length * Math.min(1, k * PIEZA / PAIS));
const piezas = Array.from({length: Math.ceil(PAIS / PIEZA)}, (_, k) => ({de: origen.slice(corte(k), corte(k + 1)).sort(fila), a: destino.slice(corte(k), corte(k + 1)).sort(fila)}));
```
Si la respuesta es no, las celdas que ya no tienen lugar se quedan en el país: esas son las que sobran.

## 3. El pixel art
- Toda la pantalla es una cuadrícula. 6 píxeles funciona para un país flaco como Chile; con 8 desaparecían las islas del sur. Para un país ancho, 10. Solo las etiquetas chicas pueden usar media celda.
- Decide de qué es cada celda con su centro, una sola vez al cargar.
- Relieve: orilla clara arriba, sombra abajo. Costa más clara y sombra dura hacia el mar. Las celdas del borde del país, más oscuras. La pieza que vuela, más clara, para que se vea sobre lo ya puesto.
- Letra propia de 5x7 celdas, con acentos, Ñ, ¿? y ². Una letra vectorial encima arruina el efecto.
- Miles según el público: coma en México, punto en Chile o España. Igual en todo el video.
- Lugar para dos países anchos: pregunta de `y` 85 a 330, mapa de 365 a 1370, contador de 1385 a 1550. Nada importante más abajo, ni en los 120 píxeles de la derecha en la mitad inferior: ahí van los botones.
- Sin fronteras ni banderas si no hacen falta.

## 4. Los tiempos (20 s a 30 cuadros por segundo)
| Segundo | Qué pasa |
|---|---|
| 0 | La pregunta completa y los dos lugares con su nombre. Abajo, «¿SÍ O NO?». |
| 0.2 a 1.3 | El país se levanta, se inclina y vuelve; se enciende la ruta o el borde del destino. Un inicio quieto parece una foto. |
| 2.0 a 4.8 | La regla: «CADA NOTA: 100 KM» o «50,000 KM²». Se queda mientras caen las primeras piezas. |
| 2.67 en adelante | Una pieza cada 8 cuadros exactos. Vuela, cae con la nota y sube el contador. |
| La pausa | La música se corta 1.6 s: «FALTAN 6 KM. ¿ALCANZA?» o «QUEDAN 4 PIEZAS. ¿CABEN?». |
| La respuesta | «SÍ.» o «NO.» sola, y después lo que sobra o falta. |
| El premio | Lo que sobró junto a la silueta real de lo que mide lo mismo, los dos agrandados por igual. Al menos 2.5 s. |
| Último medio segundo | Todo regresa. Los últimos 6 cuadros son iguales al cuadro 0. |

- Las primeras cuatro piezas vuelan más grandes que su tamaño real; si no, nadie ve qué está cayendo.
- Las etiquetas se dibujan al final, encima de todo lo que vuela.
- Los cuadros se cuentan con enteros: `cuadro = Math.round(t * 30)`. Con decimales, una nota puede caer un cuadro tarde.

## 5. El sonido
Escribe `sonido.py` con numpy y `wave`: 48 kHz, estéreo, tan largo como el video.
- Melodía de onda cuadrada en una escala mayor. Grupos de cuatro notas que suben, y cada grupo empieza un grado más arriba. Bajo de triángulo y un golpe suave de ruido en cada caída.
- En la pausa, un redoble que sube. Al llegar, un acorde repartido.
- Usa los mismos números de cuadro que la imagen. Volumen cerca de -14 LUFS (`ffmpeg -i sonido.wav -af ebur128 -f null -`).

## 6. El orden de trabajo
En la carpeta del video: copia `mapa.mjs`, `esfera.js` y `render.mjs`, y ejecuta `npm install world-atlas topojson-client playwright-core` y `pip install numpy`.

Haz un `index.html` cuyo primer canvas sea 2D de 1080x1920. `window.draw(t)` dibuja el segundo `t`, y el mismo `t` siempre da el mismo cuadro. Pon `window.listo=false` al inicio y `true` cuando esté todo. Carga `datos.js` y `esfera.js` con `<script src>`, porque `fetch` no funciona al abrir el archivo directamente.

1. La cuenta. 2. Un solo cuadro quieto, a la mitad del recorrido. 3. Las primeras cinco piezas. 4. Todo lo demás. 5. El sonido.

    node render.mjs foto index.html cuadro.png 8
    node render.mjs fotos index.html panel.jpg 0 0.5 1 1.5
    node render.mjs video index.html final.mp4 0 20 sonido.wav
    ffmpeg -y -ss 12 -i final.mp4 -vf "scale=270:-1,tile=8x2" -frames:v 1 seguidos.jpg

El último saca 16 cuadros seguidos desde el segundo 12.

## 7. La comprobación, con números
Escribe `comprobar.mjs`, que use el mismo código de la página y confirme:
- «¿Llega?»: el país mide lo mismo de pie que girado, con menos de 1 % de diferencia, y coincide con `medir`.
- «¿Cabe?»: celdas del país entre celdas del destino da lo mismo que área entre área, con menos de 1 % de diferencia. Si el premio también cabe, sus celdas entran en el hueco.
- Las piezas suman el total y ninguna quedó vacía.
- Ninguna etiqueta choca con otra, con el contador ni con las piezas quietas.
- Los últimos cuadros son iguales al cuadro 0.

Después mira cuadros seguidos: el arranque, las tres primeras piezas, la pausa, la llegada y la unión del bucle.

## 8. La revisión
Abre un chat nuevo, que no haya dibujado nada, y dale los paneles de cuadros y las referencias, si hay. Pídele como máximo ocho defectos, con el segundo exacto y la corrección. A nosotros nos encontró que el video decía «una Suiza» y Suiza no aparecía. Con cinco rondas basta. Si todavía no convence, cambia de pregunta.
