#!/usr/bin/env python3
"""題目服務（仿 DVWA 的「同一個漏洞、四種安全等級」設計）。只綁 127.0.0.1，僅供本機練習。
  GET /?level=low&id=1        字串串接，完全沒防
  GET /?level=medium&id=1     把單引號跳脫掉，但查詢是「數字情境」→ 不需要引號
  GET /?level=high            id 改從 Cookie 讀、結尾加 LIMIT 1、黑名單拿掉 "UNION"（只做一次、分大小寫）
  GET /?level=impossible&id=1 參數化查詢＋型別檢查（正確修法示範）
"""
import http.cookies, http.server, sqlite3, sys, urllib.parse
from pathlib import Path

DB = Path(__file__).parent / "dist" / "app.db"

def query(level, params, cookies):
    c = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)   # 唯讀：玩家改不了資料（避免互相干擾）
    try:
        if level == "low":
            sql = f"SELECT first_name, last_name FROM users WHERE id = '{params.get('id', '')}'"
            return c.execute(sql).fetchall()
        if level == "medium":
            uid = params.get("id", "").replace("'", "''")
            return c.execute(f"SELECT first_name, last_name FROM users WHERE id = {uid}").fetchall()
        if level == "high":
            uid = cookies.get("id", "1").replace("UNION", "")
            return c.execute(f"SELECT first_name, last_name FROM users WHERE id = '{uid}' LIMIT 1").fetchall()
        if level == "impossible":
            uid = params.get("id", "")
            if not uid.isdigit():
                return [("error", "id must be numeric")]
            return c.execute("SELECT first_name, last_name FROM users WHERE id = ? LIMIT 1", (int(uid),)).fetchall()
    except sqlite3.Error:
        return [("error", "database error")]   # 不回傳 SQL 錯誤細節（low 也一樣，逼玩家自己推）
    finally:
        c.close()
    return []

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        params = {k: v[0] for k, v in urllib.parse.parse_qs(u.query).items()}
        ck = http.cookies.SimpleCookie(self.headers.get("Cookie", ""))
        cookies = {k: urllib.parse.unquote(m.value) for k, m in ck.items()}
        rows = query(params.get("level", "low"), params, cookies)
        body = "".join(f"<pre>First name: {a}\nSurname: {b}</pre>" for a, b in rows) or "<p>no result</p>"
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
        self.wfile.write(body.encode())
    def log_message(self, *a): pass

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8006
http.server.ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
