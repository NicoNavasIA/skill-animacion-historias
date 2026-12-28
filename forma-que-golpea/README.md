# Forma que golpea

El método con el que hice «¿Cuándo una escalera se vuelve rampa?», un short en 3D donde la imagen y el sonido salen de código. Está probado con Claude Code (Opus 5.6). El pedido de `PEDIDO.md` también lo probé en Gemini 4 Neon.

![Una pelota baja por una escalera que se vuelve rampa](ejemplo/vista.jpg)

## Antes de empezar
Necesitas Node.js, Python 3, ffmpeg y Google Chrome. Compruébalo con `node -v`, `python --version` y `ffmpeg -version`. Si en Windows no responde `python`, usa `py -3`.

## Uso
1. Copia esta carpeta en `.claude/skills/forma-que-golpea/` dentro de tu proyecto. Con otra IA, ponla en la carpeta y pídele que lea `SKILL.md`.
2. Crea una carpeta para tu video y copia ahí `ritmo.py`, `sonido.py` y `render.mjs`.
3. En esa misma carpeta ejecuta `npm install three playwright-core` y `pip install numpy`.
4. Pide: «Usa la skill forma-que-golpea y hazme un short: ¿cuándo [X] se vuelve [Y]?». Dile también tus tres colores.

Si no encuentra Chrome, define la variable `CHROME` con la ruta del programa.

## Contenido
- `SKILL.md`: el método completo
- `PEDIDO.md`: el pedido que usé en el video, listo para copiar
- `ritmo.py`: calcula el segundo de cada golpe
- `sonido.py`: convierte esos golpes en sonido
- `render.mjs`: convierte la animación en video

Toma el estilo como referencia, pero no copies las figuras, los colores ni los textos de otros canales.
