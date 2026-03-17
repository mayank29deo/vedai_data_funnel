import os, json, urllib.request, urllib.error, http.server, socketserver

PORT = 3000
API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print(f"  {self.path}  {args[1]}")

    def do_POST(self):
        if self.path != "/api/analyze":
            self.send_response(404); self.end_headers(); return

        if not API_KEY:
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "ANTHROPIC_API_KEY not set"}).encode())
            return

        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)

        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages",
            data=body,
            headers={
                "Content-Type": "application/json",
                "x-api-key": API_KEY,
                "anthropic-version": "2023-06-01",
            },
            method="POST"
        )
        try:
            with urllib.request.urlopen(req) as resp:
                data = resp.read()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(data)
        except urllib.error.HTTPError as e:
            data = e.read()
            self.send_response(e.code)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(data)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

print(f"""
  VED AI - Student Analytics Dashboard
  -------------------------------------
  Open:    http://localhost:{PORT}
  API key: {"SET - CSV upload enabled" if API_KEY else "NOT SET - demo mode only"}
  -------------------------------------
  {"" if API_KEY else "To enable CSV upload, run:"}
  {"" if API_KEY else "  Windows:  set ANTHROPIC_API_KEY=sk-ant-xxx && python server.py"}
  {"" if API_KEY else "  Mac/Linux: ANTHROPIC_API_KEY=sk-ant-xxx python3 server.py"}
  -------------------------------------
  Press CTRL+C to stop
""")

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    httpd.serve_forever()