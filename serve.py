"""Local server for the Stock Metadata Generator.

Serves this folder at http://127.0.0.1:8000 and forwards requests for AI
providers that block direct calls from web pages (NVIDIA) through this PC.

    python serve.py            # then open http://127.0.0.1:8000
    python serve.py 8080       # another port

Only listens on 127.0.0.1 (this computer) and only forwards to the hosts in
PROXIES, so it is not an open proxy. Your API key is sent by the page with each
request, the same as for every other provider; this script never stores it.
"""
import http.server
import os
import sys
import urllib.error
import urllib.request
import webbrowser

# /proxy/<name>/... is forwarded to PROXIES[<name>] + "/..."
PROXIES = {
    "nvidia": "https://integrate.api.nvidia.com",
}
FORWARD_HEADERS = ("authorization", "content-type", "accept")
TIMEOUT = 180  # seconds; reasoning models can be slow


class Handler(http.server.SimpleHTTPRequestHandler):
    def _proxy(self):
        parts = self.path.split("/", 3)  # ['', 'proxy', name, rest]
        name = parts[2] if len(parts) > 2 else ""
        if name not in PROXIES:
            self.send_error(404, "Unknown proxy target")
            return
        url = PROXIES[name] + "/" + (parts[3] if len(parts) > 3 else "")
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else None
        headers = {k: v for k, v in self.headers.items() if k.lower() in FORWARD_HEADERS}
        headers["User-Agent"] = "stock-metadata-generator"
        req = urllib.request.Request(url, data=body, headers=headers, method=self.command)
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                status, data, ctype = resp.status, resp.read(), resp.headers.get("Content-Type", "application/json")
        except urllib.error.HTTPError as e:
            status, data, ctype = e.code, e.read(), e.headers.get("Content-Type", "application/json")
        except Exception as e:  # network error, timeout
            status, ctype = 502, "application/json"
            data = ('{"error":{"message":"local helper could not reach %s: %s"}}' % (name, str(e).replace('"', "'"))).encode()
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Proxy", "serve.py")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path.startswith("/proxy/"):
            self._proxy()
        else:
            super().do_GET()

    def do_POST(self):
        if self.path.startswith("/proxy/"):
            self._proxy()
        else:
            self.send_error(405)

    def end_headers(self):
        if not self.path.startswith("/proxy/"):
            self.send_header("Cache-Control", "no-cache")  # always load the newest index.html
        super().end_headers()


def main():
    nums = [a for a in sys.argv[1:] if a.isdigit()]
    port = int(nums[0]) if nums else 8000
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
    url = "http://127.0.0.1:%d/" % port
    print("Stock Metadata Generator running at " + url)
    print("Keep this window open. Press Ctrl+C to stop.")
    if "--no-browser" not in sys.argv:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
