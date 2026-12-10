#!/usr/bin/env python3
"""解題側：每一層先「辨識」可能的編碼，解不出可讀文字就退回改試下一種（深度優先＋回溯）。
重點：rot13 疊在 base32 外面時，字元集仍像 base32 → 光看外觀會誤判，所以要能回頭。"""
import base64, codecs, re, string, sys
from pathlib import Path

PRINTABLE = set(string.printable)

def candidates(t: str):
    """依「外觀」列出可能的解碼，最像的放前面（這就是 SOP 的辨識表）。"""
    if re.fullmatch(r"([01]{8} ?)+", t):                        # 只有 0/1、每 8 位一組
        yield "binary", lambda: bytes(int(b, 2) for b in t.split())
    if re.fullmatch(r"[0-9a-fA-F]+", t) and len(t) % 2 == 0:    # 0-9a-f、偶數長度
        yield "hex", lambda: bytes.fromhex(t)
    if re.fullmatch(r"[A-Z2-7]+=*", t) and len(t) % 8 == 0:     # 大寫 A-Z + 2-7、長度 8 的倍數
        yield "base32", lambda: base64.b32decode(t)
    if re.fullmatch(r"[A-Za-z0-9+/]+=*", t) and len(t) % 4 == 0:
        yield "base64", lambda: base64.b64decode(t, validate=True)
    yield "rot13", lambda: codecs.decode(t, "rot13").encode()   # 什麼都不像時：字母位移

def peel(s: str, path, depth=0):
    t = s.strip()
    if re.fullmatch(r"FORGE\{[^}]+\}", t):
        return t, path
    if depth > 8:
        return None
    for name, dec in candidates(t):
        if path and path[-1] == "rot13" and name == "rot13":
            continue                                             # rot13 兩次等於沒做
        try:
            out = dec().decode()
        except Exception:
            continue                                             # 解不開或不是 UTF-8 → 換下一種
        if not out or not set(out) <= PRINTABLE:
            continue
        r = peel(out, path + [name], depth + 1)
        if r:
            return r
    return None

def main():
    p = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "dist/onion.txt")
    r = peel(p.read_text(), [])
    if not r:
        sys.exit("failed")
    flag, path = r
    print(f"[solve] peeled (outer→inner): {path}", file=sys.stderr)
    print(flag)

if __name__ == "__main__":
    main()
