# Sistema inteligente de gestión de consultas · Centro Horizonte

Proyecto final del Certificado en Desarrollo de Soluciones Digitales con IA de UTEC. Centro Horizonte es una institución ficticia. El sistema procesa consultas de texto y guarda el resultado para que el equipo administrativo sepa cuáles se respondieron y cuáles requieren revisión humana.


## Cómo funciona

Python lee los archivos `.txt` de `inbox/` y usa el nombre sin extensión como identificador. Envía la consulta a un webhook de n8n, la dirección en la que el flujo recibe los datos. En el flujo, n8n le pasa a Gemini la pregunta y la documentación institucional de `knowledge/knowledge_base.md`. Python comprueba el formato de la respuesta y guarda el resultado por identificador.

## Cómo ejecutar

1. Abrir terminal en la carpeta donde está `processor.py` 
2. Si el flujo **Centro Horizonte - Consultas** todavía no está en n8n, importar el archivo [workflow.json](workflow.json), seleccionar la credencial en el nodo **Google Gemini Chat Model** y publicar el flujo.

3. Revisar los valores en [config.example.json](config.example.json). El procesador lee ese archivo directamente.

   | Campo | Qué indica |
   | --- | --- |
   | `webhook_url` | URL del webhook `POST` de n8n. El ejemplo apunta a `http://127.0.0.1:5678/webhook/consultas`, la URL de producción del flujo publicado en el puerto local predeterminado. |
   | `inbox_dir` | Carpeta de entrada. El valor del starter es `inbox`. |
   | `state_file` | Archivo donde se guardan los resultados. El valor del starter es `data/state.json`. |

4. Ejecutar el procesador desde la misma carpeta.

   ```powershell
   python .\processor.py
   ```


## Cómo leer los resultados

El programa muestra en la terminal el identificador, el estado y la respuesta o el motivo. El archivo de estado guarda el último resultado de cada consulta. Si está dañado, el procesador muestra el error y se detiene antes de sobrescribirlo.

| Estado | Qué pasó | En la siguiente ejecución |
| --- | --- | --- |
| `resolved` | La consulta recibió una respuesta con fuentes. | Python la salta. |
| `needs_review` | La consulta requiere revisión humana y se guarda el motivo. | Python la salta. |
| `error` | Hubo un problema, como una pregunta vacía, un fallo de conexión o una respuesta con formato inválido. | Python vuelve a intentar procesarla una vez. |
