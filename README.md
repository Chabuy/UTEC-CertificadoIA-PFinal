# Sistema inteligente de gestión de consultas · Centro Horizonte

Proyecto final del Certificado en Desarrollo de Soluciones Digitales con IA de UTEC. Centro Horizonte es una institución ficticia. El sistema procesa consultas de texto y guarda el resultado para que el equipo administrativo sepa cuáles se respondieron y cuáles requieren revisión humana.

## Integrantes del equipo

Equipo **Odyssey.py**

| Integrante | Responsabilidad principal |
| --- | --- |
| César Arvallo | Repositorio en GitHub, `processor.py` y diagrama de flujo |
| Federico Ramos | Flujo de n8n y su integración con Gemini |
| Luis Dornelles | Pruebas, bitácora, documentación y presentación |

## Cómo funciona

Python lee los archivos `.txt` de `inbox/` y usa el nombre sin extensión como identificador. Envía la consulta a un webhook de n8n, la dirección en la que el flujo recibe los datos. En el flujo, n8n le pasa a Gemini la pregunta y la documentación institucional de `knowledge/knowledge_base.md`. Python comprueba el formato de la respuesta y guarda el resultado por identificador.

Componentes:

- `processor.py`: lee consultas, valida respuestas, guarda el estado y decide los reintentos.
- `http_client.py`: transporte HTTP hacia el webhook (ayuda proporcionada por el starter).
- `workflow.json`: flujo de n8n (Webhook → leer base de conocimiento → Gemini → formatear → responder).
- `knowledge/knowledge_base.md`: única fuente de información para responder.

## Configuración y comandos de ejecución

Requisitos: Docker Desktop, Python 3 (solo biblioteca estándar) y una credencial gratuita de Google Gemini cargada **dentro de n8n** (nunca en el código ni en el repositorio).

1. Levantar n8n:

   ```powershell
   docker compose up -d
   ```

   n8n queda en `http://127.0.0.1:5678`. No usar `docker compose down -v`: borraría los datos de n8n.
2. Si el flujo **Centro Horizonte - Consultas** todavía no está en n8n, importar [workflow.json](workflow.json), seleccionar la credencial en el nodo **Google Gemini Chat Model** y **publicar** el flujo.
3. Revisar los valores en [config.example.json](config.example.json). El procesador lee ese archivo directamente.

   | Campo | Qué indica |
   | --- | --- |
   | `webhook_url` | URL del webhook `POST` de n8n. El ejemplo apunta a `http://127.0.0.1:5678/webhook/consultas`, la URL de producción del flujo publicado. |
   | `inbox_dir` | Carpeta de entrada. El valor del starter es `inbox`. |
   | `state_file` | Archivo donde se guardan los resultados. El valor del starter es `data/state.json`. |

4. Ejecutar el procesador desde la carpeta donde está `processor.py`:

   ```powershell
   python .\processor.py
   ```

## Cómo leer los resultados

El programa muestra en la terminal el identificador, el estado y la respuesta o el motivo. El archivo de estado guarda el último resultado de cada consulta. Si está dañado, el procesador muestra el error y se detiene antes de sobrescribirlo. El archivo de estado es local y no se publica.

| Estado | Qué pasó | En la siguiente ejecución |
| --- | --- | --- |
| `resolved` | La consulta recibió una respuesta con fuentes. | Python la salta. |
| `needs_review` | La consulta requiere revisión humana y se guarda el motivo. | Python la salta. |
| `error` | Hubo un problema, como una pregunta vacía, un fallo de conexión o una respuesta con formato inválido. | Python vuelve a intentar procesarla una vez. |

## Instrucciones para reproducir las pruebas

1. **Pruebas automáticas** (11 pruebas con un n8n simulado; no usan Gemini ni n8n real):

   ```powershell
   python -m unittest discover -s tests -v
   ```

   O con Docker:

   ```powershell
   docker compose -f compose.yaml -f compose.test.yaml run --rm tests
   ```

2. **Pruebas con el flujo real**: con n8n levantado y el flujo publicado, ejecutar `python .\processor.py` sobre las 12 consultas públicas y las propias (`inbox/consulta_013.txt` en adelante). Para repetir, mover o borrar `data/state.json`.
3. **Persistencia**: ejecutar el procesador dos veces seguidas; la segunda debe enviar 0 solicitudes a n8n.
4. **Fallo técnico y recuperación**: despublicar el flujo en n8n, ejecutar con una consulta nueva (queda en `error` por HTTP 404), volver a publicar y ejecutar de nuevo.

El registro con fechas, resultados y comparaciones está en [docs/pruebas.md](docs/pruebas.md).

## Limitaciones conocidas

- La salida de Gemini no es determinista: algunas consultas (por ejemplo 009 y 011) pueden cambiar de estado entre ejecuciones.
- En algunas consultas el modelo mezcla «Sí/No» con una respuesta que dice lo contrario (caso 004).
- La base de conocimiento es pequeña y sintética; lo que no está escrito se deriva a revisión humana.
- El estado se guarda en un archivo JSON local, sin concurrencia ni base de datos.
- Un archivo de estado corrupto detiene el programa a propósito; se repara a mano.
- Cada ejecución consume cuota del servicio gratuito de Gemini.

## Documentación y entrega

- Diseño: [docs/diseno.md](docs/diseno.md) y diagrama de flujo en [docs/diagrama-flujo-centro-horizonte.pdf](docs/diagrama-flujo-centro-horizonte.pdf)
- Bitácora de equipo: [docs/bitacora.md](docs/bitacora.md)
- Pruebas: [docs/pruebas.md](docs/pruebas.md)
- Presentación y guion de demostración: [presentacion/README.md](presentacion/README.md)
