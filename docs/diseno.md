# Diseño de la solución · Centro Horizonte

## Problema y alcance

Centro Horizonte es una institución educativa ficticia que recibe consultas sobre cursos, inscripciones, horarios y constancias. El prototipo ayuda al equipo administrativo a identificar qué consultas se pueden responder con la documentación y cuáles requieren revisión humana.

El proceso comienza cuando se ejecuta el programa. Usa consultas sintéticas de `inbox/` y deja los resultados en un archivo local. Una derivación queda registrada para que una persona pueda revisarla.

## Recorrido de una consulta

[Diagrama en PDF](./diagrama-flujo-centro-horizonte.pdf) · [Diagrama editable en draw.io](./diagrama-flujo-centro-horizonte.drawio)

1. **Python** carga los resultados anteriores y revisa los archivos `.txt`. Usa el nombre sin extensión como identificador. Por ejemplo, `consulta_004.txt` se identifica como `consulta_004`. Si el caso ya está resuelto o derivado, sigue con el próximo archivo. En los demás casos, envía a n8n el identificador y la pregunta.
2. **n8n** recibe la consulta por un webhook, que es la dirección donde Python envía los datos. Lee la base de conocimiento y se la envía a Gemini junto con la pregunta.
3. **Gemini** identifica el tema principal y propone una respuesta respaldada por la base o un motivo de derivación. El nodo **Formatear respuesta** convierte el texto de Gemini en un objeto con `JSON.parse()`. Luego **Respond to Webhook** devuelve ese objeto a Python en JSON con el identificador original de la consulta.
4. **Python** comprueba que el resultado tenga los campos esperados, que el identificador coincida y que los datos sean coherentes con el estado. Guarda el resultado por identificador en `data/state.json`.

## Decisiones

| Situación | Resultado esperado |
| --- | --- |
| La base permite contestar todas las partes y el caso se puede atender automáticamente. | `resolved`. La consulta 004 pregunta si Programación Inicial tiene costo. La respuesta indica que es gratuito y cita la sección `cursos`. |
| La pregunta es ambigua, falta información, queda fuera de alcance o requiere gestión humana. | `needs_review`. La consulta 012 pregunta cuánto dura «el curso» sin identificarlo. Se guarda el motivo de la derivación. |
| Solo se puede contestar una parte. | `needs_review`. En la consulta 009, la base confirma la edad mínima, pero deja sin confirmar si habrá cursos presenciales en enero de 2027. Se deriva la consulta completa. |
| Falla la comunicación con n8n o llega un resultado inválido. | `error`. Python registra el identificador y el motivo, conserva los resultados anteriores y permite reintentar en otra ejecución. |

* **Clasificación y fuentes.** Se registra una categoría principal según el tema central, aunque la pregunta abarque varios temas. Para resolverla, cada afirmación debe estar respaldada por la base. Una derivación registra su motivo y las secciones pertinentes cuando corresponda.
* **Persistencia.** Un archivo JSON permite consultar el historial entre ejecuciones y encontrar cada resultado por identificador. Si el archivo todavía no existe, Python empieza con un historial vacío. Después de procesar cada consulta, escribe el historial directamente en el archivo de estado configurado. Si el historial está dañado, Python muestra el error y detiene la ejecución para preservar el archivo.
* **Consultas con varias partes.** Una alternativa sería responder lo confirmado y dejar pendiente el resto. La política del proyecto indica derivar el conjunto para que la persona que lo revise tenga la pregunta completa.

## Organización del trabajo

El equipo está integrado por Luis, Federico y César. La distribución de tareas queda pendiente de acordar. La propuesta es repartir la preparación del entorno y el procesador Python, el flujo en n8n con Gemini, y las pruebas y documentación.

Cada parte tendrá una revisión de otro integrante. En la bitácora quedarán registrados los responsables, los acuerdos del equipo y cómo se verificaron los aportes de IA.