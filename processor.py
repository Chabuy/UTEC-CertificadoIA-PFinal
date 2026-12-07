#!/usr/bin/env python3

import json
import os
from pathlib import Path

from http_client import WebhookError, call_n8n


def read_file(file_path):
    """Lee un archivo de texto completo y devuelve su contenido."""
    # UTF-8 permite leer tildes y signos como ¿. El with cierra el archivo al terminar.
    with open(file_path, encoding="utf-8") as file:
        return file.read()


def load_state(state_path):
    """Lee el historial guardado y devuelve un diccionario por identificador."""
    # En la primera ejecución puede faltar el archivo. Empezamos con un diccionario vacío.
    if not state_path.exists():
        return {}

    # json.loads convierte el texto del archivo en datos de Python.
    historial = json.loads(read_file(state_path))
    if type(historial) != dict:
        raise ValueError("El historial debe ser un diccionario de consultas.")

    # Cada clave del historial es un ID. Su valor debe contener un estado válido.
    for identificador in historial:
        resultado = historial[identificador]
        if type(resultado) != dict:
            raise ValueError(f"El resultado de {identificador} debe ser un diccionario.")

        estado = resultado.get("status")
        if estado not in ("resolved", "needs_review", "error"):
            raise ValueError(f"El estado de {identificador} no es válido.")

    return historial


def save_state(state_path, historial):
    """Guarda el historial como JSON en la ruta indicada en la configuración."""
    # Creamos la carpeta que contiene el historial si todavía no existe.
    state_path.parent.mkdir(parents=True, exist_ok=True)

    # Convertimos el diccionario a texto JSON con tildes y sangría.
    texto = json.dumps(historial, ensure_ascii=False, indent=4)

    # Escribimos el texto en un temporal. Por ejemplo, state.json.tmp.
    temp_path = Path(str(state_path) + ".tmp")
    temp_path.write_text(texto, encoding="utf-8")

    # Cuando el archivo temporal está completo, lo movemos a la ruta del historial.
    temp_path.replace(state_path)


def validate_response(respuesta, identificador):
    """Comprueba que la respuesta de n8n cumpla el formato del proyecto."""
    campos = ("id", "category", "status", "answer", "reason", "sources")
    for campo in campos:
        if campo not in respuesta:
            raise ValueError(f"Falta el campo {campo} en la respuesta de n8n.")

    if respuesta["id"] != identificador:
        raise ValueError("El identificador devuelto por n8n no coincide.")

    categorias = (
        "institucion", "cursos", "inscripciones", "horarios",
        "calendario", "certificaciones", "fuera_de_alcance",
    )
    if respuesta["category"] not in categorias:
        raise ValueError("La categoría de la respuesta no es válida.")

    estado = respuesta["status"]
    if estado not in ("resolved", "needs_review"):
        raise ValueError("El estado devuelto por n8n no es válido.")

    # Revisamos que las fuentes pertenezcan a la base y que cada una aparezca una vez.
    fuentes = respuesta["sources"]
    if type(fuentes) != list:
        raise ValueError("El campo sources debe ser una lista.")

    fuentes_validas = ("institucion", "cursos", "inscripciones", "calendario", "certificaciones")
    fuentes_vistas = []
    for fuente in fuentes:
        if fuente not in fuentes_validas:
            raise ValueError("La respuesta contiene una fuente desconocida.")
        if fuente in fuentes_vistas:
            raise ValueError("La respuesta contiene una fuente repetida.")
        fuentes_vistas.append(fuente)

    # En JSON, null se convierte en None al leer la respuesta en Python.
    respuesta_texto = respuesta["answer"]
    motivo = respuesta["reason"]
    if estado == "resolved":
        if type(respuesta_texto) != str or respuesta_texto.strip() == "":
            raise ValueError("Una consulta resuelta necesita una respuesta con texto.")
        if motivo is not None or not fuentes:
            raise ValueError("Una consulta resuelta necesita fuentes y reason debe ser null.")
    else:
        if type(motivo) != str or motivo.strip() == "":
            raise ValueError("Una consulta derivada necesita un motivo con texto.")
        if respuesta_texto is not None:
            raise ValueError("Una consulta derivada debe tener answer en null.")


# Este bloque se ejecuta al correr processor.py desde la terminal.
if __name__ == "__main__":
    # config.json permite usar ajustes propios. Si falta, usamos el ejemplo del starter.
    config_path = Path("config.json")
    if not config_path.exists():
        config_path = Path("config.example.json")

    # Leemos las rutas del proyecto y la dirección a la que enviamos las consultas.
    texto_config = read_file(config_path)
    config = json.loads(texto_config)
    inbox_dir = Path(config["inbox_dir"])
    state_path = Path(config["state_file"])
    webhook_url = config["webhook_url"]

    # Si hay un problema con el historial, mostramos el motivo y detenemos el programa.
    try:
        historial = load_state(state_path)
    except (OSError, ValueError) as error:
        raise SystemExit(f"No se pudo leer el historial {state_path}: {error}")

    # listdir devuelve nombres. Path junta cada nombre con la carpeta para obtener la ruta.
    nombres = os.listdir(inbox_dir)
    for nombre in sorted(nombres):
        file_path = Path(inbox_dir, nombre)
        if file_path.is_file() and file_path.suffix.lower() == ".txt":
            # stem devuelve el nombre sin la extensión. Por ejemplo, consulta_001.
            identificador = file_path.stem

            # Si la consulta ya terminó, continue pasa al siguiente archivo.
            if identificador in historial:
                estado_anterior = historial[identificador]["status"]
                if estado_anterior in ("resolved", "needs_review"):
                    continue

            # Intentamos procesar la consulta una vez en esta ejecución.
            try:
                pregunta = read_file(file_path)
                if pregunta.strip() == "":
                    raise ValueError("La consulta está vacía.")

                consulta = {"id": identificador, "question": pregunta}
                resultado = call_n8n(webhook_url, consulta)
                validate_response(resultado, identificador)
            except (OSError, ValueError, WebhookError) as error:
                # Guardamos el motivo del fallo para revisarlo y reintentar más adelante.
                resultado = {
                    "id": identificador,
                    "status": "error",
                    "reason": str(error),
                }

            historial[identificador] = resultado
            save_state(state_path, historial)

            estado = resultado["status"]
            if estado == "resolved":
                mensaje = resultado["answer"]
            else:
                mensaje = resultado["reason"]
            print(f"{identificador} [{estado}]: {mensaje}")
