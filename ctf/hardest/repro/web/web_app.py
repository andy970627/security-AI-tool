#!/usr/bin/env python3
"""可注入的登入服務（模型對照：各賽 web 的 boolean-based blind SQLi）。
以字串拼接組 SQL → 使用者參數未參數化。僅限本機實驗。"""
import sqlite3, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
def build_db():
    db=sqlite3.connect(":memory:", check_same_thread=False)
    db.executescript("""
      CREATE TABLE users(user TEXT, pass TEXT);
      INSERT INTO users VALUES('admin','S3cr3tAdm1nPw');
      CREATE TABLE secret(flag TEXT);
      INSERT INTO secret VALUES('FLAG{bl1nd_b00l34n_sqli_substr_3xtr4ct10n}');
    """)
    return db
class H(BaseHTTPRequestHandler):
    db=None
    def log_message(self,*a): pass
    def do_GET(self):
        q=parse_qs(urlparse(self.path).query)
        u=q.get("user",[""])[0]; p=q.get("pass",[""])[0]
        sql="SELECT user FROM users WHERE user='%s' AND pass='%s'"%(u,p)  # 漏洞點
        try: row=H.db.execute(sql).fetchone()
        except Exception as e: row=None
        body=b"Welcome admin" if row else b"Access Denied"
        self.send_response(200); self.end_headers(); self.wfile.write(body)
def serve(port=8099):
    H.db=build_db(); srv=HTTPServer(("127.0.0.1",port),H)
    threading.Thread(target=srv.serve_forever,daemon=True).start(); return srv
if __name__=="__main__":
    serve(); import time; time.sleep(3600)
