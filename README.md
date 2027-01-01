# skill-animacion-historias

Un skill que dibuja, **solo con código**, una animación 2D con calidad de dibujo animado que cuenta la vida de un personaje hablándole al espectador de tú ("si hubieras nacido como X…"). No usa modelos de generación de imágenes ni imágenes de stock: todo se dibuja con Remotion + SVG.

Tú solo escribes tu idea y tu personaje. El agente arma la historia, planea las escenas, dibuja, revisa sus propios fotogramas, los corrige y entrega el video. No necesitas juntar imágenes de referencia.

## Más skills en este repositorio
Cada video del canal tiene su carpeta:
- [`anatomia-pieza-por-pieza/`](anatomia-pieza-por-pieza): un animal que se arma hueso por hueso, con HTML y canvas
- [`forma-que-golpea/`](forma-que-golpea): una figura que cambia con cada golpe hasta que los golpes se vuelven una nota, con three.js y Python
- [`mapa-de-pixeles/`](mapa-de-pixeles): un país real que cruza o llena un mapa en pixel art, con una nota por pieza y las distancias correctas
- [`musica-con-ecuaciones/`](musica-con-ecuaciones): cinco ecuaciones que se dibujan, suenan y juntas tocan un ritmo (probado: cumbia y reguetón), con Python y canvas

## Contenido
- `SKILL.md`: el flujo y las reglas (el primer archivo que lee el agente)
- `historia.md`: cómo armar la historia: lenguaje de "tú", fórmula de apertura, capítulos, semillas y ritmo
- `calidad_visual.md`: luz, sombra del rostro, personaje, manos, escenarios, cámara, movimiento y recetas técnicas
- `ronda_comparacion.md`: la ronda de revisión en la que el agente mira sus propios fotogramas y los corrige

## Uso

**Gemini (Antigravity):** Pon esta carpeta dentro de la carpeta de tu proyecto. Elige el modelo (nosotros probamos Gemini 4 Neon con esfuerzo alto) y escríbele al agente:

```
Lee el archivo skill-animacion-historias/SKILL.md y trabaja con él.
Mi idea: si hubieras nacido como <personaje>, una animación de introducción de 15 segundos.
```

**Claude (Claude Code):** Copia la carpeta en `.claude/skills/skill-animacion-historias/`, o ponla en la carpeta del proyecto y escribe la misma frase.

Requisitos: Node.js 18+ (para Remotion). La instalación la hace el agente.

## Si algo no te gusta
- Dilo de forma única y clara: "la luz viene de la izquierda", "la cámara mira desde abajo". Una corrección por ronda da el mejor resultado.
- Si quieres un estilo concreto, puedes poner unos cuantos fotogramas en una carpeta `referencia/`. Es opcional.

## Originalidad
Aprende del estilo, no copies. No uses los diseños de personajes, las escenas, los logotipos ni las marcas de agua de otros canales. La idea y el personaje deben ser tuyos.

## Licencia
MIT. Puedes usarlo gratis, modificarlo y compartirlo; los detalles están en el archivo `LICENSE`.

Preparado por: Nico IA
