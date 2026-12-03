# Calidad visual: reglas de dibujo y recetas técnicas

Las reglas de este archivo son la suma de las **correcciones encontradas en tres rondas** de una prueba hecha con el mismo método. En el primer intento todo estaba de frente, centrado y con la misma luz; el resultado era plano. Lo que sigue es lo que cierra esa diferencia. Aplícalo todo desde la primera ronda.

## 0. Lo que enseñó la prueba
Estas reglas salieron de una prueba hecha con este skill tal como está, sin imágenes de referencia y con una sola frase de petición ("si hubieras nacido como un navegante, 15 s").

Debilidades que se encontraron en esa prueba (no las repitas): en la escena de la tormenta el barco y el mar quedaron simples; en una escena la etiqueta del lugar contradecía el escenario dibujado.

## 1. Luz (el punto más importante)
- **En cada escena hay UNA sola fuente de luz principal** y su dirección está escrita en el plan de escenas: luna, vela, fuego, lámpara, rendija de una puerta, relámpago.
- **Cel-shading:** no degradados suaves, sino **planos de 2 a 4 tonos con bordes duros** (claro, tono base, sombra, sombra profunda). Cada tono es un `path` aparte, con relleno plano.
- Las sombras caen en sentido contrario a la luz; el lado lejano es un solo plano grande de sombra.
- **Luz de contorno (rim light):** en el borde de la silueta que mira a la luz, una franja brillante de 3 a 6 px (fuego → naranja, luna → azul frío, vela → amarillo).
- **Atmósfera:** alrededor de la fuente de luz, un brillo suave (`radialGradient`, baja opacidad, `mix-blend-mode: screen`); en el aire, partículas de polvo, brasas o nieve, y bandas de niebla.
- Una escena oscura también se **lee bien**: el tema se separa del fondo por la luz. Nada de pantalla negra.
- **También en una escena de objetos cercanos** (mesa, mapa, carta) la luz tiene dirección: el lado donde está la vela o la lámpara está iluminado, el borde opuesto y lo que queda detrás de los objetos está en sombra, y las sombras son largas y caen hacia un solo lado. Una mesa "toda cálida pero igual de iluminada" se ve plana.
- Prohibido: la luz de "estudio", con todo igual de iluminado.

## 2. Rostro adulto (semirrealista)
- **Planos de tono** (cada uno en un path aparte, de borde duro): bloque claro de la frente; sombra de las cejas sobre las cuencas de los ojos; cuña de sombra de la nariz que baja de la ceja hacia un lado; plano del pómulo; hueco bajo el pómulo; línea entre nariz y labio; sombra bajo el labio inferior; plano de la barbilla; sombra a lo largo de la mandíbula; cuello en sombra bajo la barbilla.
- La luz llega de un lado: la mitad lejana del rostro (del puente de la nariz a la barbilla) es **un solo plano grande de sombra**; el límite baja por el centro como cortado con un cuchillo.
- Ojos: forma de almendra, línea gruesa y oscura en el párpado superior, iris pequeño y un solo brillo pequeño. Cejas gruesas, de forma angular y oscura.
- Contorno: grueso en la silueta exterior (cabeza, oreja, pelo); fino en el detalle interior (nariz, boca, pliegues) o solo tono.
- Pelo: una masa oscura + una banda clara de brillo. Barba o barba corta: sobre la barbilla, un tono algo más oscuro y ligeramente desvaído.
- La cabeza va un poco **de 3/4**; ningún rostro simétrico de frente. Las orejas son asimétricas en consecuencia.
- En primer plano, efecto 2.5D: divide la cabeza en 4 o 5 capas (pelo/tocado de atrás, oreja, base del rostro, ojos, nariz y boca), dale a cada capa un pequeño desplazamiento distinto y gira unos grados con un ligero `scaleX`.

## 3. Niños y bebés (tiernos)
- Cabeza grande y redonda, cuerpo pequeño; ojos grandes y brillantes (dos puntos de brillo), rubor en las mejillas, boca pequeña.
- Aunque sean tiernos, obedecen a la luz de la escena: el lado de la lámpara está iluminado, el otro en sombra.
- Respira (cuerpo ±1 % de escala) y parpadea.

## 4. Manos
- Cuatro dedos + pulgar, líneas de las articulaciones, uñas; ni puños en bloque ni manos de pala.
- Sujeta de verdad el objeto: los dedos pasan por delante y por detrás.
- El brazo que se estira hacia la cámara se acorta en perspectiva (el extremo cercano es grande).

## 5. Escenario
- **Tres capas:** primer plano (un objeto desenfocado en el borde del encuadre), plano medio (el personaje), fondo (cuarto, calle, cielo). Con el movimiento de cámara las capas se desplazan a distinta velocidad (paralaje).
- En cada escena **al menos 6 a 10 objetos que cuenten algo**: muebles, ventana, lámpara, patrón del papel tapiz, repisa, libros, juguetes, mapa, cuerdas…
- Texturas con línea fina: ladrillo, veta de la madera, arrugas de la tela, piedra.
- Nada de fondos vacíos de un solo color.

## 6. Cámara (dirección)
- **Prohibido el encuadre de frente, centrado y a la altura de los ojos.** En cada escena elige un ángulo con intención y escríbelo en el plan:
  - ángulo bajo (fuerza, drama): baja el horizonte y agranda el tema del primer plano;
  - POV / mirada desde dentro (encierro, curiosidad);
  - sobre el hombro, 3/4, primer plano, plano cenital de objetos.
- La cámara nunca se detiene: acercamiento lento (5–12 %), desplazamiento, paralaje. En un golpe, una sacudida corta (2–4 fotogramas).
- En una apertura de 15 s, al menos 3 de las 5 escenas tienen un tipo de ángulo distinto.

## 7. Movimiento
- Movimiento secundario: tela, antena, pelo, cuerda, llama; se retrasa uno o dos fotogramas respecto al movimiento principal.
- Caminata: salto vertical en cada paso + balanceo de hombros y brazos + faldón del abrigo; no una figura que se desliza de una pieza.
- Partículas (polvo, chispas, nieve, tierra): acordes con la física (gravedad, pérdida de velocidad) y con posiciones **seudoaleatorias basadas en hash**. Las fórmulas de módulo como `i % n` crean un patrón de líneas en pantalla; no las uses.
- En movimiento rápido, una estela corta (motion streak) o un ligero desenfoque.

## 8. Efectos y capa final
- Viñeta (bordes un poco más oscuros) y un ligero grano de película (ruido que cambia cada 2 fotogramas, con baja opacidad).
- En el momento del golpe, líneas radiales de impacto al estilo cómic, astillas y polvo.
- La llama, la luz, etc. dentro de una ventana se recortan con la forma de la ventana (`clipPath`); no se salen.

## 9. Línea y color
- El contorno no es negro puro sino café muy oscuro o azul marino (por ejemplo `#1a1410`). Silueta exterior de 4 a 6 px en 1080p, detalle interior de 1,5 a 2,5 px.
- Paleta según la escena: azules de noche + naranja cálido de interior, naranja-amarillo del fuego, amarillo de vela. En cada escena un color dominante + un acento contrario. Saturación moderada.

## 10. Texto y etiquetas
- Título: serif grande, color crema, contorno oscuro grueso; puede salirse en parte del borde del encuadre. Debajo, una línea pequeña en cursiva.
- Etiqueta: tarjeta blanca de esquinas redondeadas con marco oscuro fino + flecha curva; no se pone sobre el rostro del personaje.
- Pastilla de lugar arriba a la derecha: pequeña, oscura y semitransparente, en mayúsculas con espaciado.
- Sin marca de agua ni logotipo o nombre de otro canal.

## 11. Recetas técnicas (Remotion + SVG)
- Cada escena es un `<Sequence>`; dentro, un solo SVG con `viewBox="0 0 1920 1080"`.
- Las capas van en `<g transform>`; paralaje = un coeficiente de desplazamiento distinto por capa.
- Tiempos con `interpolate(frame, […], […], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(…) })`.
- Brillo: `radialGradient` + baja opacidad + `mix-blend-mode: screen`.
- Plano de tono: `path` aparte, `fill` plano; usa degradados solo en la atmósfera.
- Línea discontinua que se dibuja sola: abre la línea dentro de una `mask` con `strokeDashoffset`; el aspecto discontinuo queda en la línea principal. Para que se lea sobre fondo claro, un `feDropShadow` ligero.
- Grano: `feTurbulence` (`seed` cambia cada 2 fotogramas) + baja opacidad.
- Seudoaleatorio: `const h = (n) => { const x = Math.sin(n * 127.1) * 43758.5453; return x - Math.floor(x); }`.
- Las piezas repetidas de mucho detalle (dientes, ladrillos, hojas) se dibujan con un ciclo, pero cada una un poco distinta (tamaño, ángulo, tono).

## 12. Lista de prohibiciones
Monigote de palitos, muñeco geométrico, emoji, fondo vacío y liso, escena con todo igual de iluminado, encuadre centrado y de frente, mano en bloque, rostro "de plástico" con degradados suaves, subtítulos en pantalla, diseño de personaje copiado.
