# Bitácora de Equipo · Centro Horizonte

## N° 1: Bitácora de equipo
* **Fecha:** 01/12/2026 - martes
* **Hora:** 09:00 - 12:00
* **Participación:** CA + FR + LD

### 1. Propósito de la sesión
Arrancar el proyecto del Centro Horizonte, acordar el ritmo y las herramientas de trabajo, definir los lineamientos técnicos iniciales para Python, n8n y pruebas, y establecer la estrategia de control de versiones y respaldo.

### 2. Cambios realizados y evidencia asociada
* Se acordó el horario de trabajo sincrónico por las mañanas (iniciando el jueves) y el uso de ramas en GitHub por etapas/fichas junto con una carpeta de respaldo en Google Drive.
* Se definieron pautas de entorno Docker individual, exportación de `workflow.json` en n8n, envío de consultas desde Python a n8n y preparación de pruebas (incluyendo listados de consulta y casos borde / preguntas mal formuladas).
* **Evidencia asociada:** registro de la sesión en Notion / `docs/bitacora.md`, `compose.yaml`, `workflow.json` (a exportar), `inbox/`, `data/state.json`.

### 3. Decisiones y motivos
* **Cumplir primero toda la consigna y dejar la innovación para si sobra tiempo:** garantizar la cobertura completa de los requisitos y la justificación de cada decisión antes de agregar extras.
* **Ramas en GitHub + respaldo en Google Drive:** revisar cambios antes de fusionar y mantener respaldo externo del avance del equipo.
* **Entorno Docker por integrante y base común en n8n:** facilitar la prueba local de cada uno manteniendo un workflow compartido (`workflow.json`) y protegiendo credenciales/archivos locales mediante `.gitignore`.

### 4. Dificultades y cómo se investigaron
Dudas iniciales sobre el alcance de las consultas de ejemplo y cómo estructurar el flujo y las pruebas desde el arranque. Se realizaron consultas de seguimiento a "Capecito" en clases para aclarar dudas y validar los primeros pasos.

### 5. Uso de IA o ayuda externa y cómo se verificó
El equipo contrastó las sugerencias con los objetivos de la consigna y las decisiones acordadas antes de incorporarlas.

### 6. Material generado que se corrigió o descartó y motivo
En este caso no aplica.

### 7. Próximos pasos y responsables
* **Equipo:** comenzar las sesiones sincrónicas matutinas desde el jueves, levantar el entorno base y ampliar el conjunto de pruebas y casos borde.
* **Documentación:** mantener la bitácora actualizada y avanzar en la documentación de diseño (`docs/diseno.md`).

---

## N° 2: Bitácora de equipo
* **Fecha:** 03/12/2026 - jueves
* **Hora:** 09:00 - 11:30
* **Medio:** Discord
* **Participación:** CA + FR + LD

### 1. Propósito de la sesión
Revisar la Tarea 0, distribuir los roles del equipo y las herramientas de trabajo, asignar responsabilidades a Python, n8n y Gemini, y definir los lineamientos de la política de estados, criterios de decisión y capacidad por tokens.

### 2. Cambios realizados y evidencia asociada
* Se leyó completa la Tarea 0 y se definieron las responsabilidades de Python, n8n y Gemini.
* Se distribuyeron los roles iniciales: Luis (bitácora y documentación general), Federico (espacio en Notion y carpeta compartida en Google Drive) y César (repositorio en GitHub y diagrama de flujo).
* Se abordó cómo aplicar la política de estados ante consultas respondibles con documentación, ambiguas o sin información suficiente, compuestas con respuesta parcial y fallos técnicos, además de evaluar criterios de decisión (responder, derivar, revisar si corresponde o reformular) y capacidad según límite de tokens/contexto.
* **Evidencia asociada:** entrada del 03/12/2026 en Notion / `docs/bitacora.md`, borrador de `docs/diseno.md`, espacio en Notion y carpeta en Google Drive.

### 3. Decisiones y motivos
* **Priorizar los pasos de la consigna y luego evaluar innovación:** asegurar un diseño sólido y verificable alineado con los requisitos del proyecto.
* **Notion como hub central y Google Drive para respaldos:** centralizar la coordinación del equipo y mantener copias organizadas de los archivos, evitando subir secretos o claves al repositorio.
* **Evaluar herramientas para el diagrama de flujo (Draw.io, Excalidraw, etc.):** seleccionar una herramienta clara para representar el recorrido de las consultas.

### 4. Dificultades y cómo se investigaron
Precisar el tratamiento de casos complejos (ambigüedad, preguntas múltiples parciales, fallos técnicos) y estimar cuántas preguntas entran dentro del límite de tokens/contexto. Se identificaron los cuatro escenarios de la política de estados y se dejó pendiente validar la capacidad de tokens y formalizar los estados en `docs/diseno.md`.

### 5. Uso de IA o ayuda externa y cómo se verificó
Se utilizó asistencia de IA para redactar, ordenar y reformular las notas de la reunión y estructurar los puntos de la Tarea 0. El equipo revisó la redacción y verificó su coherencia con la consigna, la especificación técnica (`resolved`, `needs_review`, `error`, contrato JSON y persistencia en `data/state.json`) y lo conversado en la sesión.

### 6. Material generado que se corrigió o descartó y motivo
Se corrigieron errores de tipeo y términos ambiguos del borrador rápido ("Notin instalar" → Notion, "bacan" → base/central, "Token" → límite de tokens / contexto) y se marcó para revisar "Superhuman" como herramienta de diagramación, ya que corresponde a un cliente de correo y no a un diagrama de flujo.

### 7. Próximos pasos y responsables
* **César:** crear el repositorio en GitHub y avanzar con el diagrama de flujo.
* **Federico:** completar la organización de Notion y la carpeta compartida en Google Drive.
* **Luis:** mantener actualizada la bitácora y redactar/completar la documentación general (`docs/bitacora.md` y `docs/diseno.md`).
* **Todo el equipo:** reunirse el sábado 05/12/2026 de 15:00 a 17:00 para cerrar los puntos de la Tarea 0, fijar la política de estados y revisar la capacidad de tokens.

---

## N° 3: Bitácora de equipo
* **Fecha:** 05/12/2026 - sábado
* **Hora:** 15:00 - 17:00
* **Medio:** Discord
* **Participación:** CA + FR + LD

### 1. Propósito de la sesión
Definir y revisar el recorrido de una consulta desde `inbox/` hasta `data/state.json`, formalizar el flujograma en Draw.io, precisar el tratamiento de los casos y estados (`resolved`, `needs_review`, `error`) y avanzar en la estructura técnica en n8n y Python (`proceso.py`).

### 2. Cambios realizados y evidencia asociada
* César elaboró el flujograma del recorrido de consultas utilizando Draw.io (diagrama en PDF y editable en draw.io).
* Se documentó el recorrido paso a paso: Python carga el historial previo y revisa archivos `.txt` en `inbox/` (usando el nombre sin extensión como identificador, ej. `consulta_004`), omite los ya resueltos o derivados, envía el identificador y la pregunta por webhook a n8n, n8n lee la base de conocimiento y la envía a Gemini junto con la consulta, Gemini identifica el tema principal y propone respuesta con fuentes o motivo de derivación, n8n devuelve JSON a Python, y Python valida campos, coincidencia de identificador y coherencia antes de guardar en `data/state.json`.
* Se definieron los resultados esperados ante distintos escenarios:
  * **Respuesta completa respaldada por la base → `resolved`** (ej. `consulta_004`: costo de Programación Inicial, gratuito, citando `cursos`).
  * **Pregunta ambigua, sin información suficiente, fuera de alcance o que requiere gestión humana → `needs_review`** (ej. `consulta_012`: duración de «el curso» sin identificarlo).
  * **Consulta con varias partes donde solo se puede responder una → `needs_review`** derivando la consulta completa (ej. `consulta_009`: confirma edad mínima, pero no si hay cursos presenciales en enero de 2027).
  * **Falla de comunicación con n8n o resultado inválido → `error`** (Python registra identificador y motivo, conserva resultados anteriores y permite reintentar en otra ejecución).
* Se avanzó en la estructura de nodos en n8n, el armado de `proceso.py` y pruebas locales del flujo y de lectura de archivos.
* **Evidencia asociada:** flujograma en Draw.io (PDF y editable), notas de diseño y especificación técnica de la sesión, `inbox/`, `data/state.json`, avance en `proceso.py` y flujo en n8n.

### 3. Decisiones y motivos
* **Derivar la consulta completa cuando solo una parte tiene respuesta en la base:** en vez de responder parcialmente y dejar el resto pendiente, se deriva el conjunto para que la persona encargada de la revisión humana tenga la pregunta completa.
* **Devolver `error` si el documento o resultado no se puede abrir/validar:** asegura que los fallos técnicos o archivos dañados queden registrados y no se traten como resoluciones válidas.
* **Persistir resultados en `data/state.json` indexados por identificador y detener la ejecución si el historial está dañado:** permite mantener el historial entre ejecuciones y proteger el archivo existente frente a corrupción.
* **Registrar una categoría principal según el tema central:** unifica la clasificación, aunque la consulta toque más de un tema, exigiendo respaldo documental para cada afirmación.
* **Reparto operativo:** César en `proceso.py`, Federico en el flujo de n8n y Luis en pruebas, bitácora y presentación.

### 4. Dificultades y cómo se investigaron
Definir cómo manejar consultas compuestas con respuesta parcial y qué hacer ante fallos técnicos o historial dañado. Estructurar los nodos en n8n, evaluar el uso de un agente IA con tools para definir la salida JSON y verificar el funcionamiento cargando el flujo en un entorno local.

### 5. Uso de IA o ayuda externa y cómo se verificó
Se evaluó el uso de Gemini / IA dentro del flujo de n8n para clasificar consultas, proponer respuestas con fuentes o derivaciones y definir la estructura JSON, contrastando las propuestas con las reglas de la base de conocimiento y los estados del proyecto.

### 6. Material generado que se corrigió o descartó y motivo
* Se descartó mantener el historial únicamente en memoria porque se perdería al cerrar el programa, optando por persistirlo en un archivo JSON (`data/state.json`).
* Se optó por derivar la pregunta completa en consultas parcialmente respondibles en lugar de emitir solo una respuesta parcial aislada, para dar contexto íntegro a la revisión humana.

### 7. Próximos pasos y responsables
* **César:** continuar el desarrollo de `proceso.py` y mantener el flujograma en Draw.io.
* **Federico:** terminar de preparar n8n en equipo/PC, cargar y ajustar el flujo y sus nodos para devolver el JSON esperado.
* **Luis:** avanzar con las pruebas, la bitácora y la presentación.

## N° 4: Bitácora de equipo
* **Fecha:** 08/12/2026 - martes
* **Hora:** 09:00 - 12:00
* **Medio:** Presencial UTEC
* **Participación:** FR + LD

### 1. Propósito de la sesión
Presentar a los docentes el avance del proyecto Centro Horizonte, mostrar la organización del trabajo y el flujo documental entre Drive, Notion y GitHub, analizar casos de error en consultas (como el comportamiento de la pregunta 12 observado en otro grupo) y avanzar en la definición del nombre del equipo.

### 2. Cambios realizados y evidencia asociada
* Se expuso ante los docentes el estado de avance del equipo, el reparto de tareas y la dinámica de trabajo apoyada en Google Drive y Notion con consolidación posterior en GitHub.
* Se observó en clase el caso de otro grupo donde la pregunta 12 genera error, tomando nota de revisar el manejo de errores y casos borde en las pruebas del sistema.
* Se evaluaron candidaturas para el nombre del grupo, destacando opciones como **Out of Matrix** y **Out of Docker**.
* **Evidencia asociada:** registro de la sesión del 08/12/2026 en Notion / `docs/bitacora.md`, notas de seguimiento de pruebas (`docs/pruebas.md`) y repositorio en GitHub.

### 3. Decisiones y motivos
* **Flujo documental Drive/Notion → GitHub:** mantener Google Drive y Notion como apoyo de trabajo y respaldo, centralizando la versión final controlada en GitHub para evitar duplicaciones o desorden.
* **Revisar el tratamiento de errores en consultas (caso pregunta 12):** analizar qué dispara el error en casos como la pregunta 12 para asegurar que el sistema maneje correctamente los fallos o estados esperados sin comportamientos inesperados.
* **Candidatos a nombre de equipo:** avanzar con propuestas como *Out of Matrix* y *Out of Docker* para definir la identidad final del grupo.

### 4. Dificultades y cómo se investigaron
Analizar qué ocurre cuando una consulta (como el ejemplo de la pregunta 12 visto en otro grupo) provoca error y verificar cómo debe responder o registrarse el sistema frente a ese escenario.

### 5. Uso de IA o ayuda externa y cómo se verificó
Se utilizó asistencia de IA para estructurar y redactar la entrada de bitácora a partir de las notas de clase, contrastando el contenido con la organización acordada y los criterios del proyecto.

### 6. Material generado que se corrigió o descartó y motivo
No se modificó ni descartó material.

### 7. Próximos pasos y responsables
* **Luis y Federico:** revisar y documentar en `docs/pruebas.md` los casos de error y consultas problemáticas (incluyendo el caso de referencia de la pregunta 12) y coordinar con César la integración en el repositorio.
* **Equipo:** cerrar el nombre definitivo del grupo (entre *Out of Matrix*, *Out of Docker* u otras opciones acordadas) y avanzar en los entregables pendientes (`docs/pruebas.md` y `presentacion/README.md`).

## N° 5: Bitácora de equipo
* **Fecha:** 12/12/2026 - sábado
* **Hora:** 15:30 - 17:30
* **Participación:** CA + LD

### 1. Propósito de la sesión
Revisar los resultados de las pruebas de integración y casos adicionales (`consulta_001` a `consulta_018`), ejecutar las comprobaciones obligatorias de fallos técnicos (contrato JSON, historial corrupto y flujo de n8n despublicado) y definir mejoras concretas en el procesador Python (`processor.py`) y en el prompt/flujo a partir de lo observado.

### 2. Cambios realizados y evidencia asociada
* Se consolidó el registro de pruebas de las 12 consultas iniciales y los casos adicionales `consulta_013` a `consulta_018` (alcanzando 18 registros en `data/state.json`: 8 `resolved`, 9 `needs_review` y 1 `error` antes de las pruebas de fallo) y se verificó la persistencia entre ejecuciones (12 solicitudes en la primera corrida, 0 en la segunda).
* Se ejecutaron y documentaron tres pruebas de fallos técnicos:
  * **Respuesta que incumple el contrato JSON:** se modificó intencionalmente el prompt en n8n cambiando `status` por `estado`. Al ejecutar `processor.py`, el programa rechazó las respuestas y registró `error` con el motivo `Falta el campo status en la respuesta de n8n.`.
  * **Archivo de estado corrupto:** se editó manualmente `data/state.json` eliminando un fragmento para romper la sintaxis JSON. Al correr `processor.py`, informó `No se pudo leer el historial data\state.json.` (indicando la ubicación del error de lectura) y detuvo la ejecución sin enviar consultas ni sobrescribir ni alterar la fecha de modificación del archivo.
  * **Fallo de conexión con n8n:** se dejó el flujo de n8n en modo despublicado (`Unpublish`) y se ejecutó `processor.py` (con `consulta_019`). El programa registró el estado `error` en `data/state.json` con el motivo `El Webhook devolvió HTTP 404`.
* **Mejora de legibilidad en la persistencia JSON (`save_state()` en `processor.py`):** se incorporaron los parámetros `indent=2` y `ensure_ascii=False` en `json.dump(historial, archivo, indent=2, ensure_ascii=False)` para guardar `data/state.json` con saltos de línea, sangría de dos espacios y caracteres con tilde visibles (evitando escapes Unicode como `\u00f3`).
* **Evidencia asociada:** `docs/pruebas.md`, `processor.py` (función `save_state()`), flujo de n8n y `data/state.json` (ejecución local, excluido del repositorio).

### 3. Decisiones y motivos
* **Agregar `indent=2, ensure_ascii=False` en `json.dump()` dentro de `save_state()`:** por defecto `json.dump(historial, archivo)` escribía todo el historial en una sola línea y escapaba tildes como `\u00f3`. Aunque Python lo cargaba correctamente, dificultaba la inspección manual durante las pruebas y la depuración; con ambos parámetros se conserva la validez del JSON y mejora la legibilidad humana.
* **Diferenciar cumplimiento del contrato JSON vs. calidad de respuesta:** se confirmó que `processor.py` valida correctamente la estructura y detiene o registra `error` ante incumplimientos o fallos, mientras que las discrepancias detectadas en el contenido/clasificación de Gemini (`consulta_004`, `consulta_008`, `consulta_009`, `consulta_011`) requieren ajuste y comparación antes vs. después en el prompt/flujo.
* **Preservar intacto el historial corrupto y derivar consultas compuestas incompletas:** se ratificó que un JSON dañado no debe sobrescribirse automáticamente y que toda consulta con al menos una parte sin confirmar debe ir a `needs_review`.

### 4. Dificultades y cómo se investigaron
* Al abrir `data/state.json` para auditar los 18 resultados de las pruebas, el archivo aparecía en una única línea continua y con caracteres acentuados escapados (`inscripci\u00f3n`), lo que complicaba verificar cada registro a simple vista.
* Se investigó el comportamiento por defecto de `json.dump()` en Python y se comprobó que `indent=2` y `ensure_ascii=False` resuelven el formato sin afectar la carga posterior con `json.load()`.
* También se observó que `data/state.json` guarda el último estado por identificador sin marca de corrida, y que algunas consultas base (`consulta_004`, `consulta_008`, `consulta_009`, `consulta_011`) tuvieron diferencias entre el estado esperado y el observado.

### 5. Uso de IA o ayuda externa y cómo se verificó
* Se consultó a la IA sobre por qué `data/state.json` se generaba en una sola línea y con secuencias como `\u00f3`; la IA explicó el funcionamiento por defecto de `json.dump(historial, archivo)` y recomendó agregar `indent=2, ensure_ascii=False`.
* También se utilizó apoyo de IA para estructurar el registro de pruebas y redactar esta entrada de bitácora.
* César y Luis verificaron que `processor.py` siga guardando y recargando correctamente el historial con la nueva configuración y contrastaron cada prueba con los resultados reales de ejecución.

### 6. Material generado que se corrigió o descartó y motivo
* **Se reemplazó** la llamada básica `json.dump(historial, archivo)` en `save_state()` por `json.dump(historial, archivo, indent=2, ensure_ascii=False)`, porque la versión sin parámetros dificultaba la lectura y revisión manual del archivo de estado.
* **Se descartó** dar por definitivas las respuestas observadas en `consulta_004`, `consulta_008`, `consulta_009` y `consulta_011` sin una iteración de ajuste y comparación en `docs/pruebas.md`.

### 7. Próximos pasos y responsables
* **César y Luis:** probar la modificación en el prompt/workflow para resolver las discrepancias detectadas en la línea base, volver a ejecutar las 12 consultas para documentar la comparación antes vs. después en `docs/pruebas.md` y actualizar `README.md`.
* **Federico / Equipo:** verificar que `workflow.json` actualizado (sin credenciales ni secretos) esté subido en GitHub y definir el reparto final de exposición para la defensa.