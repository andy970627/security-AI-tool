#!/usr/bin/env python3
"""出題側（仿 PortSwigger Web Security Academy「JWT authentication bypass via weak signing key」）：
伺服器用 HS256 簽 JWT，但金鑰是常見弱密碼。dist/wordlist.txt 是發給玩家的字典（真實比賽會叫你用 rockyou 或 jwt.secrets.list）。"""
import json, random, secrets, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

COMMON = ["123456", "password", "qwerty", "letmein", "dragon", "monkey", "iloveyou", "secret",
          "admin", "welcome", "sunshine", "princess", "football", "baseball", "superman",
          "trustno1", "changeme", "hunter2", "passw0rd", "secret1", "jwtsecret", "s3cr3t"]

def main():
    flag = make_flag("jwtweak")
    d = dist_dir(Path(__file__).parent)
    words = COMMON + [secrets.token_hex(4) for _ in range(2000)]      # 加雜訊，逼玩家寫迴圈而不是用猜的
    random.shuffle(words)
    key = random.choice(COMMON)
    (d / "wordlist.txt").write_text("\n".join(words) + "\n")
    (d / ".server.json").write_text(json.dumps({"key": key, "flag": flag}))   # 伺服器端機密，不發給玩家
    write_answer(d, flag)

if __name__ == "__main__":
    main()
