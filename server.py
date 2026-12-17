from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
import json
class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_url = urlparse(self.path)
        route = parsed_url.path
        if route == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>University of First Choice!!!</h1>")

        elif route == "/about":
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>About</h1><p>Omo, I'm just a boy biko. This is my first ecx asignment btw. get your pvc</p>")

        elif route == "/api/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            payload = {"status": "healthy", "message": "Server is running"}
            self.wfile.write(json.dumps(payload).encode("utf-8"))

        else:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            error = {"error": "Route not found"}
            self.wfile.write(json.dumps(error).encode("utf-8"))

server = HTTPServer(("localhost", 8000), SimpleHandler)
print("Server listening on http://localhost:8000 ...")
server.serve_forever()