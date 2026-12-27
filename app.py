"""Abre la página para aprender ajedrez.  Uso:  python app.py"""
import json
import sys
import threading
import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import ajedrez
from lecciones import LECCIONES

CARPETA = Path(__file__).resolve().parent / "static"
PUERTO = 8753


class Pagina(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript; charset=utf-8",
                      ".css": "text/css; charset=utf-8",
                      ".html": "text/html; charset=utf-8",
                      ".woff2": "font/woff2"}

    def responder(self, datos, codigo=200):
        cuerpo = json.dumps(datos).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        if self.path == "/api/lecciones":
            return self.responder(LECCIONES)
        return super().do_GET()

    def do_POST(self):
        try:
            d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            historia = d.get("historia", [])
            if self.path == "/api/posicion":
                r = ajedrez.resumen(ajedrez.leer_fen(d["fen"]), historia)
            elif self.path == "/api/mover":
                r = ajedrez.mover(d["fen"], d["de"], d["a"], d.get("nueva", ""), historia)
            elif self.path == "/api/computadora":
                r = ajedrez.elegir(d["fen"], d.get("nivel", "facil"), historia)
            else:
                return self.responder({"error": "No existe"}, 404)
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as error:
            return self.responder({"error": str(error)}, 400)
        return self.responder(r)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):
        pass


class Servidor(ThreadingHTTPServer):
    # En Windows, reutilizar la dirección permitiría dos servidores en el mismo puerto.
    allow_reuse_address = sys.platform != "win32"


def main():
    manejador = partial(Pagina, directory=str(CARPETA))
    try:
        servidor = Servidor(("127.0.0.1", PUERTO), manejador)
    except OSError:
        servidor = Servidor(("127.0.0.1", 0), manejador)
    direccion = f"http://127.0.0.1:{servidor.server_address[1]}"
    print(f"Ajedrez abierto en {direccion}\nDeja esta ventana abierta. Para salir, ciérrala.")
    if "--sin-navegador" not in sys.argv:
        threading.Timer(0.5, webbrowser.open, [direccion]).start()
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nHasta pronto.")


if __name__ == "__main__":
    main()
