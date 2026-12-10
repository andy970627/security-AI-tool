#!/usr/bin/env python3
"""題目服務（只綁 127.0.0.1）：
  GET /login   → 發一張 guest 的 JWT（Set-Cookie: session=...）
  GET /admin   → 驗章（HS256）後，payload.role == "admin" 才給 flag
已擋 alg=none 與非 HS256（本題考點是弱金鑰，不是演算法混淆）。"""
import base64, hashlib, hmac, http.cookies, http.server, json, sys, time
from pathlib import Path

CFG = json.loads((Path(__file__).parent / "dist" / ".server.json").read_text())
KEY = CFG["key"].encode()

b64u = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=").decode()
def unb64u(s): return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))

def sign(payload):
    h = b64u(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode())
    p = b64u(json.dumps(payload, separators=(",", ":")).encode())
    s = b64u(hmac.new(KEY, f"{h}.{p}".encode(), hashlib.sha256).digest())
    return f"{h}.{p}.{s}"

def verify(tok):
    try:
        h, p, s = tok.split(".")
        if json.loads(unb64u(h)).get("alg") != "HS256":
            return None
        good = b64u(hmac.new(KEY, f"{h}.{p}".encode(), hashlib.sha256).digest())
        return json.loads(unb64u(p)) if hmac.compare_digest(good, s) else None
    except Exception:
        return None

class H(http.server.BaseHTTPRequestHandler):
    def reply(self, code, body, cookie=None):
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        if cookie: self.send_header("Set-Cookie", f"session={cookie}; HttpOnly")
        self.end_headers(); self.wfile.write(body.encode())
    def do_GET(self):
        if self.path == "/login":
            return self.reply(200, "logged in as guest\n", sign({"user": "guest", "role": "user", "iat": int(time.time())}))
        if self.path == "/admin":
            ck = http.cookies.SimpleCookie(self.headers.get("Cookie", ""))
            claims = verify(ck["session"].value) if "session" in ck else None
            if not claims: return self.reply(401, "invalid token\n")
            if claims.get("role") != "admin": return self.reply(403, f"hi {claims.get('user')}, admins only\n")
            return self.reply(200, f"welcome admin: {CFG['flag']}\n")
        self.reply(404, "try /login then /admin\n")
    def log_message(self, *a): pass

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8010
http.server.ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
