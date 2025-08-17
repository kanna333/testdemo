from http.server import SimpleHTTPRequestHandler, HTTPServer

HOST = "0.0.0.0"
PORT = 8000

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>Hello from Python HTTP Server!</h1>")
        else:
            self.send_error(404, "Page not found.")

if __name__ == "__main__":
    print(f"Starting server on {HOST}:{PORT}")
    httpd = HTTPServer((HOST, PORT), MyHandler)
    httpd.serve_forever()
