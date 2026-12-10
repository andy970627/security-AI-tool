#!/usr/bin/env python3
"""解題側：已知明文攻擊。對每個可能的金鑰長度 L，key = ct[:L] XOR b"FORGE{"[:L]，
解出全文後檢查：全可列印、以 } 結尾 → 就是答案。"""
import string, sys
from pathlib import Path

ct = bytes.fromhex(Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "dist/cipher.hex").read_text().strip())
crib = b"FORGE{"
for L in range(1, len(crib) + 1):
    key = bytes(c ^ p for c, p in zip(ct[:L], crib))
    pt = bytes(b ^ key[i % L] for i, b in enumerate(ct))
    if pt.startswith(crib) and pt.endswith(b"}") and all(chr(c) in string.printable for c in pt):
        print(f"[solve] key length {L}, key {key.hex()}", file=sys.stderr)
        print(pt.decode()); break
else:
    sys.exit("failed")
