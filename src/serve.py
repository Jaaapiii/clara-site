import http.server, os, pathlib
os.chdir(pathlib.Path(__file__).parent.parent/"docs")
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, p):
        q = super().translate_path(p)
        return q + ".html" if not os.path.exists(q) and os.path.exists(q + ".html") else q
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(("127.0.0.1", 8765), H).serve_forever()
