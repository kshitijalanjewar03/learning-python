# Stage 1: Basic HTTP endpoint
from http.server import HTTPServer, BaseHTTPRequestHandler
class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"API server online")
# server = HTTPServer(("localhost", 8000), RequestHandler)
