#!/usr/bin/env python3
"""Standalone HTTP runner for QuantEdge Labs Science, Security & Infrastructure Telegraph Miner."""
import json, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import telegraph_sci_miner as m

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        p = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(p.query)
        try:
            if p.path.endswith("/academic-search"):
                return self._send(200, m.handle_academic_search(qs.get("query", ["efficient attention"])[0], int(qs.get("limit", ["5"])[0])))
            if p.path.endswith("/ssl-check"):
                return self._send(200, m.handle_ssl_check(qs.get("host", qs.get("hostname", ["google.com"]))[0]))
            if p.path.endswith("/dns-lookup"):
                return self._send(200, m.handle_dns_lookup(qs.get("name", qs.get("domain", ["stripe.com"]))[0], qs.get("record_type", ["A"])[0]))
            if p.path.endswith("/cve-lookup"):
                return self._send(200, m.handle_cve_lookup(qs.get("cve_id", ["CVE-2021-44228"])[0]))
            return self._send(200, {"ok": True, "endpoints": ["/academic-search", "/ssl-check", "/dns-lookup", "/cve-lookup"]})
        except ValueError as e:
            return self._send(400, {"error": str(e)})
        except Exception as e:
            return self._send(503, {"error": str(e)})

if __name__ == "__main__":
    print("Listening on http://127.0.0.1:8915")
    ThreadingHTTPServer(("127.0.0.1", 8915), Handler).serve_forever()
