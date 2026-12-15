# Presentación · Centro Horizonte

Equipo **Odyssey.py** · Duración prevista: 8 minutos.

## Archivo

- [Presentacion-Centro-Horizonte.pptx](Presentacion-Centro-Horizonte.pptx) (11 diapositivas, con notas del orador y tiempos).

## Contenido

1. Portada
2. Organización, bitácora y trazabilidad
3. Cada componente, una responsabilidad
4. El workflow en n8n
5. Política de estados sin ambigüedad
6. Demostración con tres casos reales
7. Fallo técnico y recuperación
8. Resultados de las pruebas
9. Decisiones y mejora
10. Limitaciones, IA y aprendizajes
11. Cierre

## Cómo hacer la demostración

Antes de empezar: Docker Desktop abierto, n8n levantado (`docker compose up -d`), flujo publicado y `data/state.json` borrado o movido.

1. **Consulta resuelta con información respaldada** (`consulta_015`)

   ```powershell
   python .\processor.py
   ```

   Mostrar en `data/state.json` el estado `resolved`, la respuesta y las fuentes.
2. **Consulta derivada a revisión humana** (`consulta_013`): mostrar `needs_review` y el motivo guardado.
3. **Fallo técnico y recuperación** (`consulta_018` o el caso del flujo despublicado):
   - Despublicar el flujo en n8n y ejecutar `python .\processor.py` con una consulta nueva: queda en `error` (HTTP 404).
   - Volver a publicar el flujo y ejecutar de nuevo: la consulta se reintenta una vez y se resuelve.
4. **Persistencia**: ejecutar otra vez y mostrar que las consultas ya terminadas no se reenvían (0 solicitudes).

Reparto de la defensa: cada integrante explica su parte (procesador Python, workflow y Gemini, pruebas y decisiones).
