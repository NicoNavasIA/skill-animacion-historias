# Música con ecuaciones

El método con el que hice «y = cumbia»: cinco ecuaciones que se dibujan y suenan una por una, y al final tocan juntas. Ningún instrumento está grabado. Está probado con Claude Code (Opus 5.6) para escribir y con Gemini 4 Neon y GPT-6.3 Astra para escuchar.

**Probado para cumbia y reguetón. Los demás ritmos son experimentales:** el video sale bien, pero la música puede no reconocerse. Esto contestó Gemini 4 Neon a ciegas:

| Género | Le atinó |
|---|---|
| Cumbia | 6 de 6 |
| Reguetón | 3 de 3 |
| Otro reguetón, hecho por una IA que solo tenía esta skill | 8 de 9 |
| Norteña | 1 de 3 |
| Bachata | 0 de 8 |
| Huayno | 0 de 14 |

La IA que escucha es un juez débil. Pregúntale al menos tres veces y, si puedes, que lo oiga también alguien que baile ese género.

![Las cinco ecuaciones de la cumbia, juntas](ejemplo/vista.jpg)

El short completo, con sonido: [`ejemplo/cumbia.mp4`](ejemplo/cumbia.mp4).

## Antes de empezar
Necesitas Python 3, Node.js, ffmpeg y Google Chrome. Compruébalo con `python --version`, `node -v` y `ffmpeg -version`. Si en Windows no responde `python`, usa `py -3`.

También necesitas un oído: una IA que acepte audio, como Gemini. La que escribe la música no la puede escuchar.

## Uso
1. Copia esta carpeta en `.claude/skills/musica-con-ecuaciones/` dentro de tu proyecto. Con otra IA, ponla en la carpeta y pídele que lea `SKILL.md`.
2. Pide: «Usa la skill musica-con-ecuaciones y hazme un short: y = reguetón». Dile también tus colores.
3. Cuando te dé `clip.wav`, súbelo a Gemini en tres chats nuevos con la pregunta de `oido.txt`. No le digas qué género es. Si le atina, que siga con la imagen.

Para oír la cumbia sin pedirle nada a nadie: `pip install numpy` y `python musica.py`. Cambia un número en `cancion.py`, ejecútalo otra vez y compara.

Si no encuentra Chrome, define la variable `CHROME` con la ruta del programa.

## Contenido
- `SKILL.md`: el método completo
- `PEDIDO.md`: los pedidos que usé en el video, en orden, con lo que salió mal en cada uno
- `cancion.py`: el ritmo, los acordes, la melodía y los colores; es lo que cambias
- `musica.py`: convierte las ecuaciones en sonido y en curvas
- `pagina.html`: la plantilla de la imagen
- `render.mjs`: convierte la animación en video
- `oido.txt`: las preguntas para la IA que escucha
- `ejemplo/`: el short, una imagen y la canción de reguetón

La plantilla toca la misma cumbia del video, pero la hoja es más sencilla. El cuaderno con espiral y el letrero dibujado a mano los hizo Claude para ese video, con el pedido de `PEDIDO.md`. Haz tu propia hoja: no copies la mía ni la de otros canales.
