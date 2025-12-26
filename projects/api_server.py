# Stage 2: JSON responses and routing mechanics
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        """Optimized performance and refactored variables."""
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        res = {"status": "success", "data": "Welcome to python API"}
        self.wfile.write(json.dumps(res).encode())

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.
