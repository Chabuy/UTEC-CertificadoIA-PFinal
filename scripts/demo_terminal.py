#!/usr/bin/env python3
"""Envía consultas escritas en la terminal al webhook de Centro Horizonte."""

import argparse
import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from uuid import uuid4


DEFAULT_WEBHOOK_URL = "http://127.0.0.1:5679/webhook/consultas"


def send_question(webhook_url, question):
    request_id = str(uuid4())
    payload = json.dumps({"id": request_id, "question": question}, ensure_ascii=False)
    request = Request(
        webhook_url,
        data=payload.encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8", "Accept": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=90) as response:
        try:
            result = json.load(response)
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            raise ValueError("El webhook devolvió una respuesta que no es JSON válido.") from error

    if not isinstance(result, dict) or result.get("id") != request_id:
        raise ValueError("La respuesta del webhook no contiene el ID de esta consulta.")
    return result


def show_result(result):
    status = result.get("status")
    if status == "resolved":
        label, message = "Respuesta", result.get("answer")
    elif status == "needs_review":
        label, message = "Requiere revisión", result.get("reason")
    else:
        raise ValueError(f"El webhook devolvió un estado inesperado ({status!r}).")

    if not isinstance(message, str) or not message.strip():
        raise ValueError(f"La respuesta de n8n no contiene texto para el estado {status}.")

    print(f"\n{label}\n{message.strip()}")
    sources = result.get("sources")
    if isinstance(sources, list) and sources and all(isinstance(source, str) for source in sources):
        print("Fuentes: " + ", ".join(sources))
    print(f"ID de consulta: {result['id']}\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_WEBHOOK_URL, help="Production URL del nodo Recibir consulta")
    args = parser.parse_args()

    print("Centro Horizonte · Consultas por terminal")
    print(f"Webhook: {args.url}")
    print("Escribí una pregunta o /salir para terminar.\n")

    while True:
        try:
            question = input("Consulta > ").strip()
            if question.lower() == "/salir":
                return
            if not question:
                continue

            print("Enviando consulta a n8n…", flush=True)
            show_result(send_question(args.url, question))
        except (EOFError, KeyboardInterrupt):
            print()
            return
        except HTTPError as error:
            print(f"n8n devolvió HTTP {error.code}.")
            if error.code == 404:
                print("Verificá la Production URL del nodo Recibir consulta y que el flujo esté publicado.")
            else:
                print("Revisá n8n → Executions para ver el detalle del error.")
            error.close()
        except (URLError, TimeoutError) as error:
            print(f"No se pudo completar la conexión con el webhook ({error}).")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
