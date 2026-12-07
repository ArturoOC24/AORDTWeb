"""Servidor local que resuelve /pagina como /pagina.html, igual que GitHub Pages."""
import functools
import http.server
import os
import sys

ROOT = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        local = super().translate_path(path)
        if not os.path.exists(local) and os.path.isfile(local + ".html"):
            return local + ".html"
        return local


port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
server = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Handler, directory=ROOT))
print(f"http://localhost:{port}/")
try:
    server.serve_forever()
except KeyboardInterrupt:
    pass
