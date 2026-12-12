# Registro de pruebas · Centro Horizonte

## Entorno y procedimiento

Prueba de integración del 7 de diciembre de 2026 con Python 3.14.8 en Windows, n8n 2.46.5 y Gemini `gemini-3.5-flash-lite`. Usamos el webhook publicado en `http://127.0.0.1:5678/webhook/consultas


## Casos y resultados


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
| --- | --- | --- |
| Primera ejecución con los doce archivos | 12 | Se guardaron 9 resultados `resolved` y 3 `needs_review`. |
| Segunda ejecución con los mismos archivos | 0 | Los doce resultados quedaron guardados con los mismos datos. |


## 12 de diciembre de 2026

Se agregó `consulta_015.txt` y se ejecutó el procesador. El historial local `data/state.json` también contiene los resultados de `consulta_013` y `consulta_014`. El archivo guarda el último resultado por identificador y no indica en qué corrida se procesó cada consulta.

| Consulta | Qué pregunta | Estado esperado | Estado observado | Respuesta o motivo guardado |
| --- | --- | --- | --- | --- |
| `consulta_013` | El precio de la milanesa. | `needs_review` | `needs_review` | Queda fuera del ámbito del Centro Horizonte. Categoría `fuera_de_alcance`, sin fuentes. |
| `consulta_014` | La duración y el precio de un curso sin identificarlo. | `needs_review` | `needs_review` | Pide aclarar a qué curso se refiere la consulta. Fuente `cursos`. |
| `consulta_015` | La duración de Seguridad Digital Cotidiana. | `resolved` | `resolved` | Responde correctamente que dura cuatro semanas. Fuente `cursos`. |
| `consulta_016` | Duración de Seguridad Digital Cotidiana, calendario 2027, costo de un curso de Inteligencia Artificial y pago con metros de OCA. | `needs_review` | `needs_review` | Deriva la consulta completa porque faltan datos sobre el costo del curso de Inteligencia Artificial y el medio de pago. Fuentes `cursos`, `institucion` e `inscripciones`. |
| `consulta_017` | Cómo inscribirse y cómo hacer el pago, sin indicar para qué curso. | `needs_review` | `needs_review` | La consulta es ambigua porque no identifica el curso. El motivo guardado indica que la base explica la inscripción por formulario, pero no explica cómo pagar. Fuente `inscripciones`. |
| `consulta_018` | Archivo de consulta vacío (0 bytes). | `error` | `error` | Python guarda «La consulta está vacía.» y no envía ninguna solicitud al webhook. |

Los seis casos coinciden con el estado esperado. La consulta 016 verifica que, aunque la base indique la duración del curso y publique fechas para 2027, si alguna parte queda sin respuesta se deriva la consulta completa. Antes de la prueba del contrato JSON, el historial local tenía 18 resultados guardados, con 8 en `resolved`, 9 en `needs_review` y 1 en `error`.

## Prueba del contrato JSON

Se cambió intencionalmente el prompt de n8n para que usara `Estado` en lugar de `status` en el JSON de respuesta. Se esperaba que `processor.py` rechazara la respuesta porque el contrato exige el campo `status` con ese nombre exacto.

El resultado fue el esperado. Las consultas con texto quedaron en `error` con el motivo «Falta el campo status en la respuesta de n8n.». 

## Prueba con el archivo de estado corrupto

Se borraron manualmente partes de `data/state.json` para dejar un JSON inválido. Se ejecutó `processor.py` con ese archivo como historial. Se esperaba que el procesador informara el problema y se detuviera antes de enviar consultas a n8n o guardar resultados.

El programa mostró `No se pudo leer el historial data\state.json`. Se comprobó que el contenido y la fecha de modificación del archivo eran idénticos antes y después de ejecutar el programa.

## Prueba con el flujo de n8n despublicado

Se despublicó el flujo **Centro Horizonte - Consultas** con **Unpublish** y se ejecutó `processor.py` con la URL habitual del webhook. El resultado esperado era que Python registrara el fallo .

La `consulta_019` quedó guardada en `data/state.json` con estado `error` y el motivo «El Webhook devolvió HTTP 404». El servidor de n8n respondió, pero la ruta de producción del webhook no estaba disponible con el flujo despublicado.

## Hallazgos para la comparación del paso 5



