# Mapa de píxeles

El método con el que hice «¿Chile llega de Lisboa a Moscú?», un short en pixel art con mapas y distancias reales, donde la imagen y el sonido salen de código. Está probado con Claude Code (Opus 5.6). El pedido de `PEDIDO.md` también lo probé en Gemini 4 Neon.

![Chile acostado sobre Europa, de Lisboa a Moscú](ejemplo/vista.jpg)

## Antes de empezar
Necesitas Node.js, Python 3, ffmpeg y Google Chrome. Compruébalo con `node -v`, `python --version` y `ffmpeg -version`. Si en Windows no responde `python`, usa `py -3`.

## Uso
1. Copia esta carpeta en `.claude/skills/mapa-de-pixeles/` dentro de tu proyecto. Con otra IA, ponla en la carpeta y pídele que lea `SKILL.md`.
2. Crea una carpeta para tu video y copia ahí `mapa.mjs`, `esfera.js` y `render.mjs`.
3. En esa misma carpeta ejecuta `npm install world-atlas topojson-client playwright-core` y `pip install numpy`.
4. Pide: «Usa la skill mapa-de-pixeles y hazme un short: ¿[país] llega de [ciudad] a [ciudad]?», o «¿[país] cabe en [país]?». Dile también tus tres colores.

Para medir un país sin hacer ningún video: `node mapa.mjs medir "México"`. Para saber qué países miden casi lo mismo que un número: `node mapa.mjs parecido 192533 km2` (o `365 km`).

Si no encuentra Chrome, define la variable `CHROME` con la ruta del programa.

## Contenido
- `SKILL.md`: el método completo
- `PEDIDO.md`: el pedido que usé en el video, con las correcciones, listo para copiar
- `mapa.mjs`: saca el contorno de cualquier país y mide largo, área y distancias, y busca países de tamaño parecido
- `esfera.js`: gira un país sobre la esfera sin deformarlo
- `render.mjs`: convierte la animación en video

Los mapas son de Natural Earth (dominio público), a través del paquete `world-atlas`. Las fronteras son las de esa fuente.

Toma el estilo como referencia, pero no copies las figuras, los colores ni los textos de otros canales.
