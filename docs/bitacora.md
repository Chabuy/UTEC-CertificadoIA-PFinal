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
* Se evaluaron candidaturas para el nombre del grupo, destacando opciones como **Out of Matrix** y **Out of Docker** (corrigiendo la ortografía a *Out of Docker*).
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
* Se corrigió la grafía de *"Out of Doker"* a **"Out of Docker"** para mantener consistencia terminológica en inglés y con la tecnología utilizada.

### 7. Próximos pasos y responsables
* **Luis y Federico:** revisar y documentar en `docs/pruebas.md` los casos de error y consultas problemáticas (incluyendo el caso de referencia de la pregunta 12) y coordinar con César la integración en el repositorio.
* **Equipo:** cerrar el nombre definitivo del grupo (entre *Out of Matrix*, *Out of Docker* u otras opciones acordadas) y avanzar en los entregables pendientes (`docs/pruebas.md` y `presentacion/README.md`).

