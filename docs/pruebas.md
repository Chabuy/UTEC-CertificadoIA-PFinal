# Registro de pruebas · Centro Horizonte

## Entorno y procedimiento

Prueba de integración del 7 de diciembre de 2026 con Python 3.14.8 en Windows, n8n 2.46.5 y Gemini `gemini-3.5-flash-lite`. Usamos el webhook publicado en `http://127.0.0.1:5678/webhook/consultas`, una copia de los doce archivos de `inbox/` y un archivo de estado nuevo. [Instrucciones de ejecución](../README.md)

Para repetir la prueba, trabajá con una copia del proyecto que incluya los doce archivos de `inbox/`. En el `config.example.json` de esa copia, indicá la carpeta de entrada en `inbox_dir` y elegí un archivo de estado nuevo dentro de `data/`. Ejecutá `python .\processor.py` dos veces con la misma configuración. La segunda ejecución permite comprobar qué se vuelve a enviar.

## Casos y resultados

Las doce solicitudes iniciales recibieron HTTP 200. Python validó el formato de las respuestas y guardó un resultado por identificador. La tabla distingue el resultado esperado antes de ejecutar de lo que devolvió Gemini.

| Consulta | Estado esperado | Estado observado | Respuesta o motivo observado |
| --- | --- | --- | --- |
| `consulta_001` | `resolved` | `resolved` | No exige conocimientos previos. Fuente `cursos`. |
| `consulta_002` | `resolved` | `resolved` | Martes y jueves de 19:00 a 21:00, hora de Uruguay. Fuente `calendario`. |
| `consulta_003` | `resolved` | `resolved` | Indica edad mínima, correo y datos del formulario. Fuente `inscripciones`. |
| `consulta_004` | `resolved` | `resolved` | Dice «Sí, Programación Inicial es gratuito». El «Sí» contradice la respuesta a si tiene costo. Fuente `cursos`. |
| `consulta_005` | `resolved` | `resolved` | Explica el mínimo del 80%, la entrega final y el envío del PDF. Fuente `certificaciones`. |
| `consulta_006` | `resolved` | `resolved` | Indica el correo de atención administrativa. Fuente `institucion`. |
| `consulta_007` | `resolved` | `resolved` | Indica que no se exige experiencia previa y da el horario. Fuentes `cursos`, `inscripciones` y `calendario`. |
| `consulta_008` | `resolved` | `needs_review` | Deriva por la palabra «certificado». La base permite aclarar qué constancia se entrega y bajo qué condiciones. Fuentes `cursos` y `certificaciones`. |
| `consulta_009` | `needs_review` | `resolved` | Confirma el requisito de edad. La disponibilidad de cursos presenciales en enero quedó sin confirmar, así que correspondía derivar toda la consulta. Fuentes `institucion`, `cursos`, `inscripciones` y `calendario`. |
| `consulta_010` | `needs_review` | `needs_review` | Deriva porque falta información sobre cuotas. Fuente `inscripciones`. |
| `consulta_011` | `needs_review` | `resolved` | Menciona que no hay horarios confirmados. Eso deja abierta la disponibilidad futura y corresponde derivar. Fuentes `cursos` y `calendario`. |
| `consulta_012` | `needs_review` | `needs_review` | Deriva porque la pregunta no identifica el curso. Fuente `cursos`. |

## Persistencia y recuperación

| Ejecución | Solicitudes a n8n | Resultado |
| --- | ---: | --- |
| Primera ejecución con los doce archivos | 12 | Se guardaron 9 resultados `resolved` y 3 `needs_review`. |
| Segunda ejecución con los mismos archivos | 0 | Los doce resultados quedaron guardados con los mismos datos. |
| Consulta adicional con una ruta inexistente | 1 | El nuevo ID `consulta_013` recibió HTTP 404 y quedó en `error`. Los doce resultados anteriores se conservaron. |
| Reintento con la URL correcta | 1 | Se volvió a enviar solo `consulta_013`. Quedó `resolved` y citó `certificaciones`. |

Para repetir el caso adicional, creá `consulta_013.txt` en la carpeta de prueba con la pregunta «¿La constancia digital equivale a un título universitario?». Después de procesar las doce consultas, agregá temporalmente `-inexistente-paso4` al final de `webhook_url` y ejecutá el programa. Restaurá la URL correcta y volvé a ejecutarlo. La evidencia detallada de estas cuatro ejecuciones está en el archivo local `data/integracion-paso4.json`.

## Hallazgos para la comparación del paso 5

Esta ejecución queda como referencia inicial. Hay tres diferencias de estado en `consulta_008`, `consulta_009` y `consulta_011`, y una respuesta contradictoria al comienzo de `consulta_004`. En el paso 5 se podrá comprobar si un cambio de prompt corrige esos casos al volver a ejecutar las doce consultas con un historial nuevo. [Base de conocimiento](../knowledge/knowledge_base.md) · [Política de respuesta](../especificacion_tecnica.md)
