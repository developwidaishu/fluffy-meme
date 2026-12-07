"""Santa Tambola - a tiny local server for the emoji tambola game.

Run:  python server.py   (Mac: python3 server.py)
Then open http://127.0.0.1:8800/ (it opens automatically).
"""
import functools
import http.server
import os
import threading
import webbrowser

HOST, PORT = "127.0.0.1", 8800
HERE = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.split("?")[0] in ("/", ""):
            self.path = "/tambola.html"
        if not self.path.startswith("/tambola.html"):
            self.send_error(404)
            return
        super().do_GET()


def main():
    handler = functools.partial(Handler, directory=HERE)
    srv = http.server.ThreadingHTTPServer((HOST, PORT), handler)
    url = f"http://{HOST}:{PORT}/"
    print(f"\n  Santa Tambola is running at {url}\n  (Ctrl+C to stop)\n")
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n  Tambola closed. Merry Christmas!")


if __name__ == "__main__":
    main()
