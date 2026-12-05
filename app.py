import json, os, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

CACHE = {"status": "pending"}

def fetch(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "probe/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except Exception as e:
        return {"error": str(e)}

def probe():
    out = {}
    out["ip-api"] = fetch("http://ip-api.com/json/?fields=status,message,country,countryCode,regionName,city,isp,org,as,asname,hosting,proxy,mobile,query")
    out["ipinfo"] = fetch("https://ipinfo.io/json")
    return out

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps(CACHE, indent=2).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *a):
        pass

if __name__ == "__main__":
    CACHE = probe()
    print("EGRESS_PROBE_RESULT " + json.dumps(CACHE), flush=True)
    port = int(os.environ.get("PORT", "8080"))
    HTTPServer(("0.0.0.0", port), H).serve_forever()
