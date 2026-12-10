#!/usr/bin/env python3
"""題目服務：只供應 dist/site 底下的檔案，關掉目錄列表（避免一眼看穿隱藏路徑）。
用法：python3 serve.py [port]（預設 8003，只綁 127.0.0.1）"""
import functools, http.server, sys
from pathlib import Path

class NoListing(http.server.SimpleHTTPRequestHandler):
    def list_directory(self, path):
        self.send_error(403, "Directory listing disabled")
    def log_message(self, *a):
        pass

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8003
root = Path(__file__).parent / "dist" / "site"
h = functools.partial(NoListing, directory=str(root))
http.server.ThreadingHTTPServer(("127.0.0.1", port), h).serve_forever()
