#!/usr/bin/env python3
"""出題側：flag 以 4~6 位元組的重複金鑰 XOR，輸出十六進位密文 dist/cipher.hex。
破口：題目已公開 flag 格式 FORGE{…}，已知明文 6 位元組 ≥ 金鑰長度 → 金鑰直接現形。"""
import os, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

def main():
    flag = make_flag("knownplain").encode()
    key = os.urandom(random.randint(4, 6))
    ct = bytes(b ^ key[i % len(key)] for i, b in enumerate(flag))
    d = dist_dir(Path(__file__).parent)
    (d / "cipher.hex").write_text(ct.hex() + "\n")
    (d / "encrypt.py").write_text(            # 加密程式本身公開（Kerckhoffs 原則：只藏金鑰）
        "import os\nkey = os.urandom(???)  # 長度保密，介於 1~6\n"
        "ct = bytes(b ^ key[i % len(key)] for i, b in enumerate(flag))\n")
    write_answer(d, flag.decode())

if __name__ == "__main__":
    main()
