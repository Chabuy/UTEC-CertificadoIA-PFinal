"""Pruebas del processor.py real contra un n8n simulado.

No evalúan a Gemini ni el workflow: comprueban la lógica de Python.
Ejecutar desde la raíz del repositorio:
    python -m unittest discover -s tests -v
"""
import json
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from processor import validate_response  # noqa: E402


def respuesta_valida(identificador):
    return {"id": identificador, "category": "cursos", "status": "resolved",
            "answer": "Respuesta de prueba.", "reason": None,
            "sources": ["cursos"]}


class N8nSimulado:
    """Servidor local que imita el webhook de n8n y cuenta las solicitudes."""

    def __init__(self):
        self.recibidas = []
        self.responder = lambda datos: respuesta_valida(datos["id"])
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                largo = int(self.headers["Content-Length"])
                datos = json.loads(self.rfile.read(largo).decode("utf-8"))
                outer.recibidas.append(datos["id"])
                cuerpo = json.dumps(outer.responder(datos)).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(cuerpo)

            def log_message(self, *args):
                pass

        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}/webhook/consultas"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def cerrar(self):
        self.server.shutdown()
        self.server.server_close()


class ProcesadorTest(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.dir = Path(carpeta.name)
        for nombre in ("processor.py", "http_client.py"):
            shutil.copy(ROOT / nombre, self.dir / nombre)
        (self.dir / "inbox").mkdir()
        (self.dir / "data").mkdir()
        self.n8n = N8nSimulado()
        self.addCleanup(self.n8n.cerrar)
        self.configurar(self.n8n.url)

    def configurar(self, url):
        config = {"webhook_url": url, "inbox_dir": "inbox",
                  "state_file": "data/state.json"}
        (self.dir / "config.example.json").write_text(
            json.dumps(config), encoding="utf-8")

    def consulta(self, nombre, texto="¿Cuánto dura el curso?"):
        (self.dir / "inbox" / f"{nombre}.txt").write_text(texto, encoding="utf-8")

    def ejecutar(self):
        return subprocess.run([sys.executable, "processor.py"], cwd=self.dir,
                              capture_output=True, text=True, encoding="utf-8",
                              timeout=60)

    def estado(self):
        ruta = self.dir / "data" / "state.json"
        return json.loads(ruta.read_text(encoding="utf-8"))

    def test_guarda_resultado_y_no_reenvia(self):
        self.consulta("consulta_a")
        self.ejecutar()
        self.assertEqual(self.estado()["consulta_a"]["status"], "resolved")
        self.ejecutar()
        self.assertEqual(self.n8n.recibidas, ["consulta_a"])

    def test_consulta_nueva_no_repite_las_finalizadas(self):
        self.consulta("consulta_a")
        self.ejecutar()
        self.consulta("consulta_b")
        self.ejecutar()
        self.assertEqual(self.n8n.recibidas, ["consulta_a", "consulta_b"])

    def test_needs_review_tampoco_se_reenvia(self):
        self.n8n.responder = lambda d: {
            "id": d["id"], "category": "fuera_de_alcance",
            "status": "needs_review", "answer": None,
            "reason": "Fuera de alcance.", "sources": []}
        self.consulta("consulta_a")
        self.ejecutar()
        self.ejecutar()
        self.assertEqual(self.n8n.recibidas, ["consulta_a"])
        self.assertEqual(self.estado()["consulta_a"]["status"], "needs_review")

    def test_consulta_vacia_no_se_envia(self):
        self.consulta("consulta_a", "  \n")
        self.ejecutar()
        self.assertEqual(self.n8n.recibidas, [])
        self.assertEqual(self.estado()["consulta_a"]["status"], "error")

    def test_inbox_vacio_no_envia_nada(self):
        resultado = self.ejecutar()
        self.assertEqual(resultado.returncode, 0)
        self.assertEqual(self.n8n.recibidas, [])

    def test_respuesta_fuera_de_contrato_queda_en_error(self):
        self.n8n.responder = lambda d: {"id": d["id"], "status": "resolved"}
        self.consulta("consulta_a")
        self.ejecutar()
        entrada = self.estado()["consulta_a"]
        self.assertEqual(entrada["status"], "error")
        self.assertIn("Falta el campo", entrada["reason"])

    def test_fallo_de_conexion_conserva_resultados_previos(self):
        self.consulta("consulta_a")
        self.ejecutar()
        self.n8n.cerrar()
        self.configurar("http://127.0.0.1:9/webhook/consultas")
        self.consulta("consulta_b")
        self.ejecutar()
        estado = self.estado()
        self.assertEqual(estado["consulta_a"]["status"], "resolved")
        self.assertEqual(estado["consulta_b"]["status"], "error")
        self.assertTrue(estado["consulta_b"]["reason"])

    def test_error_se_reintenta_en_la_siguiente_ejecucion(self):
        self.n8n.responder = lambda d: {"id": d["id"]}
        self.consulta("consulta_a")
        self.ejecutar()
        self.assertEqual(self.estado()["consulta_a"]["status"], "error")
        self.n8n.responder = lambda d: respuesta_valida(d["id"])
        self.ejecutar()
        self.assertEqual(self.estado()["consulta_a"]["status"], "resolved")
        self.assertEqual(self.n8n.recibidas, ["consulta_a", "consulta_a"])

    def test_estado_corrupto_se_conserva(self):
        ruta = self.dir / "data" / "state.json"
        for contenido in ("{roto", "[]", '{"a": {"status": "otro"}}'):
            ruta.write_text(contenido, encoding="utf-8")
            self.consulta("consulta_a")
            resultado = self.ejecutar()
            self.assertNotEqual(resultado.returncode, 0)
            self.assertEqual(ruta.read_text(encoding="utf-8"), contenido)
        self.assertEqual(self.n8n.recibidas, [])


class ContratoTest(unittest.TestCase):
    def test_respuestas_invalidas(self):
        base = respuesta_valida("x")
        casos = {
            "id distinto": {**base, "id": "otro"},
            "categoría inválida": {**base, "category": "horario"},
            "estado inválido": {**base, "status": "error"},
            "fuente desconocida": {**base, "sources": ["horarios"]},
            "fuente repetida": {**base, "sources": ["cursos", "cursos"]},
            "resolved sin fuentes": {**base, "sources": []},
            "resolved con reason": {**base, "reason": "x"},
            "resolved con answer vacío": {**base, "answer": " "},
            "needs_review con answer": {**base, "status": "needs_review",
                                        "reason": "x"},
            "needs_review sin reason": {**base, "status": "needs_review",
                                        "answer": None, "reason": None},
        }
        for nombre, datos in casos.items():
            with self.subTest(nombre):
                with self.assertRaises(ValueError):
                    validate_response(datos, "x")

    def test_respuesta_valida(self):
        validate_response(respuesta_valida("x"), "x")


if __name__ == "__main__":
    unittest.main()
