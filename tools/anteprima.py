"""Anteprima locale di FitSup: serve la cartella public/ e risponde a vuoto a /api/sync.

Sul sito vero /api/* sono le Functions di Cloudflare; qui non ci sono, quindi con l'accesso finto
(token «anteprima») la sincronizzazione riceveva 404/501 e riempiva la console di errori.
Uso: python3 tools/anteprima.py [porta]   (predefinita 8788)
"""
import http.server, json, os, sys, time

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def _json(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def _api(self):
        if self.path.startswith('/api/ping'):
            n = int(self.headers.get('Content-Length') or 0)
            if n:
                self.rfile.read(n)
            return self._json(200, {'ok': True})
        if self.path.startswith('/api/sync'):
            n = int(self.headers.get('Content-Length') or 0)
            if n:
                self.rfile.read(n)
            return self._json(200, {'docs': [], 'now': int(time.time() * 1000), 'ok': True})
        return self._json(404, {'error': 'Non disponibile in anteprima'})

    def do_GET(self):
        if self.path.startswith('/api/'):
            return self._api()
        return super().do_GET()

    def do_POST(self):
        return self._api()

    def do_PUT(self):
        return self._api()

    def do_DELETE(self):
        return self._api()


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8788
    http.server.ThreadingHTTPServer(('', port), H).serve_forever()
