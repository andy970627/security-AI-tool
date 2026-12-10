#!/usr/bin/env python3
"""出題側：把 flag 包上 5 層編碼（順序每次隨機），輸出 dist/onion.txt。"""
import base64, codecs, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

LAYERS = {
    "base64": lambda s: base64.b64encode(s.encode()).decode(),
    "base32": lambda s: base64.b32encode(s.encode()).decode(),
    "hex":    lambda s: s.encode().hex(),
    "rot13":  lambda s: codecs.encode(s, "rot13"),
    "binary": lambda s: " ".join(f"{b:08b}" for b in s.encode()),
}

def main():
    flag = make_flag("onion")
    d = dist_dir(Path(__file__).parent)
    order = list(LAYERS)
    random.shuffle(order)
    if order[-1] == "rot13":          # 最外層若是 rot13 會讓 base 系編碼難辨認，換掉
        order[-1], order[0] = order[0], order[-1]
    s = flag
    for name in order:
        s = LAYERS[name](s)
    (d / "onion.txt").write_text(s + "\n")
    write_answer(d, flag)
    print(f"[build] layers(inner→outer) = {order}")

if __name__ == "__main__":
    main()
