# Sistema inteligente de gestión de consultas · Centro Horizonte

Proyecto final del Certificado en Desarrollo de Soluciones Digitales con IA de UTEC. Centro Horizonte es una institución ficticia. El sistema procesa consultas de texto y guarda el resultado para que el equipo administrativo sepa cuáles se respondieron y cuáles requieren revisión humana.


## Cómo funciona

Python lee los archivos `.txt` de `inbox/` y usa el nombre sin extensión como identificador. Envía la consulta a un webhook de n8n, la dirección en la que el flujo recibe los datos. En el flujo, n8n le pasa a Gemini la pregunta y la documentación institucional de `knowledge/knowledge_base.md`. Python comprueba el formato de la respuesta y guarda el resultado por identificador.

## Requisitos

- Git y acceso al repositorio en GitHub.
- Docker Desktop iniciado en Windows, o Docker con Compose v2 en Linux o macOS.
- Python 3.11 o posterior instalado en el equipo. Para comprobar la versión, usar `python --version` en Windows o `python3 --version` en Linux y macOS. El proyecto usa la biblioteca estándar de Python.
- Una clave de la API de Gemini para configurar el flujo. Crear la clave en [Google AI Studio](https://aistudio.google.com/apikey).

## Cómo descargar y ejecutar

### 1. Clonar el repositorio

Abrir PowerShell o la terminal, clonar el repositorio y entrar a la carpeta que contiene `compose.yaml` y `processor.py`.

```text
git clone https://github.com/Chabuy/UTEC-CertificadoIA-PFinal.git
cd UTEC-CertificadoIA-PFinal
```

### 2. Iniciar n8n

Con Docker en ejecución, ejecutar estos comandos desde la carpeta del proyecto.

```text
docker compose up -d --wait
docker compose ps
```

Abrir [n8n en el navegador](http://localhost:5678). En el primer inicio de la instancia, crear la cuenta local de n8n. Docker monta automáticamente la carpeta `knowledge/` para que el flujo pueda leer la base institucional.

### 3. Importar, configurar y publicar el flujo

1. Crear un workflow en n8n. En el menú de los tres puntos del editor, elegir **Import from File** o **Import JSON** y seleccionar [workflow.json](workflow.json). [Guía de importación de n8n](https://docs.n8n.io/workflows/export-import/)
2. Abrir **Google Gemini Chat Model** y crear o seleccionar una credencial **Google Gemini (PaLM)** con la clave propia. Confirmar que esté seleccionado el modelo `gemini-3.5-flash-lite`. Guardar la clave en la credencial de n8n. [Guía de credenciales de Gemini](https://docs.n8n.io/integrations/builtin/credentials/googleai/)
3. Hacer clic en **Publish**. En el nodo **Webhook**, verificar que la **Production URL** corresponda a la ruta `/webhook/consultas` y al puerto de la instancia. [Guía de publicación de n8n](https://docs.n8n.io/workflows/publish/)

### 4. Ejecutar el procesador

El procesador lee [config.example.json](config.example.json) directamente. Para ejecutar el proyecto con el puerto y las carpetas predeterminados, usar los valores incluidos en el archivo.

| Campo | Valor predeterminado | Qué indica |
| --- | --- | --- |
| `webhook_url` | `http://127.0.0.1:5678/webhook/consultas` | URL de producción que recibe las consultas mediante `POST`. Si cambia el puerto, actualizar esta URL. |
| `inbox_dir` | `inbox` | Carpeta de entrada con archivos `.txt` de ejemplo incluidos en el repo. |
| `state_file` | `data/state.json` | Archivo de resultados. El procesador lo crea al guardar el primer resultado. |

Ejecutar desde la carpeta del proyecto.

En Windows

```powershell
python .\processor.py
```

En Linux o macOS

```bash
python3 processor.py
```

La primera ejecución muestra el identificador y el resultado de cada consulta en la terminal y guarda los resultados en `data/state.json`.

## Cómo leer los resultados

El programa muestra en la terminal el identificador, el estado y la respuesta o el motivo. El archivo de estado guarda el último resultado de cada consulta. Si está dañado, el procesador muestra el error y se detiene antes de sobrescribirlo.

| Estado | Qué pasó | En la siguiente ejecución |
| --- | --- | --- |
| `resolved` | La consulta recibió una respuesta con fuentes. | Python la salta. |
| `needs_review` | La consulta requiere revisión humana y se guarda el motivo. | Python la salta. |
| `error` | Hubo un problema, como una pregunta vacía, un fallo de conexión o una respuesta con formato inválido. | Python vuelve a intentar procesarla una vez. |

## Detener n8n o revisar un error

- Si el procesador informa **HTTP 404**, verificar que el flujo esté publicado y que `webhook_url` use la URL de producción.
- Si n8n no inicia, comprobar que Docker esté en ejecución y revisar `docker compose logs --tail 100 n8n`.
- Para detener n8n, ejecutar `docker compose stop`. Para retomarlo, ejecutar `docker compose up -d --wait`. El volumen conserva el workflow y la credencial.
