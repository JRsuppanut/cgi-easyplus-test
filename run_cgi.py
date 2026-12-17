import http.server
import os
import subprocess
import sys
from urllib.parse import urlparse


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path.startswith("/cgi-bin/"):
            script = os.path.join(os.getcwd(), parsed.path.lstrip("/"))
            if not os.path.isfile(script):
                self.send_error(404, "CGI script not found")
                return

            env = os.environ.copy()
            env["QUERY_STRING"] = parsed.query
            env["REQUEST_METHOD"] = "GET"

            res = subprocess.run([sys.executable, script], env=env, capture_output=True, text=True)
            if res.returncode != 0:
                self.send_error(500, res.stderr or "CGI failed")
                return

            header, body = res.stdout.split("\n\n", 1)
            self.send_response(200)
            for line in header.splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    self.send_header(k.strip(), v.strip())
            self.end_headers()
            self.wfile.write(body.encode("utf-8"))
        else:
            super().do_GET()


http.server.HTTPServer(("localhost", 8000), Handler).serve_forever()