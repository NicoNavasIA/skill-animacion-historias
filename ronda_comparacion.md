# Ronda de comparación: mira tus fotogramas, escribe la diferencia, corrige

"Hazlo más bonito" no sirve, porque no se sabe qué está mal. En esta ronda **tú** encuentras qué está mal y lo escribes en una frase concreta. La calidad sale de estas rondas.

## Pasos
1. **Toma fotogramas.** De cada escena, uno del inicio, uno del medio y uno del final: `salida/previa/e<N>_<inicio|medio|final>.png`. Además, una hoja de contactos de 1 fotograma por segundo: `salida/fotogramas.jpg`.
2. **Mira a tamaño completo.** Abre cada fotograma uno por uno, a tamaño completo. No decidas con la hoja de contactos pequeña.
3. **Ponlos lado a lado.** Compara cada escena con las reglas de `calidad_visual.md` (y con el fotograma más cercano de `referencia/`, si existe): luz, sombra, ángulo, densidad del escenario, detalle.
4. **Pasa la lista.** Marca la lista de verificación de abajo con ✓ / ✗ para cada escena.
5. **Escribe la diferencia.** En `notas_revision.md`, una frase única y concreta por cada ✗:
   - Bien: "Escena 3: la cámara está a la altura de los ojos y de frente → baja el horizonte, agranda la mano en primer plano al doble, reduce las cruces."
   - Bien: "Escena 1: el rostro está igual de iluminado por todas partes → luz desde la izquierda, la mitad derecha del rostro como un solo plano de sombra, luz de contorno naranja en el borde izquierdo."
   - Mal: "La escena 3 debería ser mejor." (No escribas notas vagas.)
6. **Corrige.** Empieza por la escena más débil. Después de corregir, vuelve a tomar el fotograma de esa escena y mírala de nuevo; no digas "listo" sin ver que mejoró.
7. **Repite.** Mínimo 2 rondas. Cuando no quede ningún ✗ en la lista, o cuando se cumplan 3 rondas, pasa al render final.

## Lista de verificación (por escena)
**Luz**
- ¿Se ve claramente la fuente de luz principal y coincide con la dirección del plan de escenas?
- ¿Las sombras caen en sentido contrario a la luz? ¿Los planos de tono tienen bordes duros (no degradado suave)?
- ¿Hay luz de contorno en el borde que mira a la luz?
- En un primer plano de adulto, ¿la mitad lejana del rostro está en sombra?

**Cámara**
- ¿El encuadre es de frente y centrado? (✗)
- ¿El ángulo es intencional: ángulo bajo, POV, sobre el hombro, 3/4, primer plano?
- ¿La cámara se mueve? ¿Hay paralaje entre las capas?

**Escenario**
- ¿Hay capa de primer plano, de plano medio y de fondo?
- ¿Hay al menos 6 objetos que cuenten algo? ¿Quedó alguna zona vacía de un solo color?

**Personaje**
- ¿Las proporciones son correctas (adulto semirrealista, bebé tierno y de cabeza grande)?
- ¿Las manos tienen dedos y sujetan de verdad el objeto?
- ¿La expresión del rostro se lee de un vistazo?

**Claridad**
- ¿Quien mira el fotograma durante 1 segundo entiende qué pasa? En una escena oscura, ¿el tema se separa por la luz?
- ¿La etiqueta del lugar y el lugar dibujado concuerdan (geografía, época, escenario)?

**Técnica**
- ¿Hay texto cortado en el borde, etiquetas encimadas u objetos que se salen del encuadre?
- ¿Hay algo que tiemble, salte o esté en la capa equivocada?
- ¿Las partículas forman un patrón de líneas?
- ¿La luz o la llama dentro de una ventana se sale de la ventana?

**Originalidad**
- ¿Parece copia de otro trabajo? ¿Hay marca de agua o logotipo de otro canal?

## Correcciones que pide el usuario
- **1 ronda = 1 corrección.** Cambia solo lo que se dijo; no toques otras escenas ni elementos.
- Guarda el recorte de antes y después lado a lado (`salida/antes_despues_<tema>.jpg`) y muéstralo.
- No borres el video anterior; guárdalo como `salida/video_v1.mp4`, por ejemplo.

## INFORME.md
- Qué hiciste (escena por escena, breve).
- En cada ronda, los puntos que salieron con ✗ y cómo los corregiste.
- Duración total.
- El punto que sigue siendo el más débil y lo que subiría la calidad un escalón más.
