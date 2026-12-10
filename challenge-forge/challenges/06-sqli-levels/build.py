#!/usr/bin/env python3
"""出題側：建 sqlite 資料庫 dist/app.db：users（公開資料）＋ secrets（藏 flag）。"""
import sqlite3, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

def main():
    flag = make_flag("sqlilevels")
    d = dist_dir(Path(__file__).parent)
    db = d / "app.db"
    db.unlink(missing_ok=True)
    c = sqlite3.connect(db)
    c.executescript("""
      CREATE TABLE users(id INTEGER PRIMARY KEY, first_name TEXT, last_name TEXT);
      INSERT INTO users VALUES (1,'Alice','Chen'),(2,'Bob','Lin'),(3,'Carol','Wu');
      CREATE TABLE secrets(id INTEGER PRIMARY KEY, flag TEXT);
    """)
    c.execute("INSERT INTO secrets(flag) VALUES (?)", (flag,))
    c.commit(); c.close()
    write_answer(d, flag)

if __name__ == "__main__":
    main()
