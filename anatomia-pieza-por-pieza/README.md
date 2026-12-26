# Anatomía pieza por pieza

El método con el que armé un pájaro carpintero hueso por hueso, solo con código. Está probado con Claude Code (Opus 5.6).

![Pájaro carpintero hecho con código](ejemplo/vista.jpg)

**¿Solo quieres el pedido del video?** Está en [`PEDIDO.md`](PEDIDO.md), listo para copiar.

## Antes de empezar
Necesitas Node.js, ffmpeg y Google Chrome. Compruébalo con `node -v` y `ffmpeg -version`.

## Uso
1. Copia esta carpeta en `.claude/skills/anatomia-pieza-por-pieza/` dentro de tu proyecto. Con otra IA, ponla en la carpeta y pídele que lea `SKILL.md`.
2. Crea una carpeta para tu video. Pon ahí tu audio, `render.mjs` y una carpeta `ref/` con 6 a 8 capturas del acabado que te gusta.
3. En esa misma carpeta ejecuta `npm install playwright-core`.
4. Pide: «Usa la skill anatomia-pieza-por-pieza y hazme un short de [tu animal]».

Si no encuentra Chrome, define la variable `CHROME` con la ruta del programa.

## Contenido
- `PEDIDO.md`: el pedido que aparece en el video
- `SKILL.md`: el método completo
- `render.mjs`: convierte la animación en video
- `ejemplo/`: el guion y los tiempos del pájaro carpintero

Toma el estilo como referencia, pero no copies los personajes, las escenas ni los textos de otros canales.
