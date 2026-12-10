#!/usr/bin/env python3
"""出題側：手刻一張 PNG，flag 拆兩半：
  前半 → PNG 的 tEXt 中繼資料（exiftool / strings 看得到）
  後半 → 黏在 IEND 後面的 ZIP（binwalk / foremost / unzip 拆得出來）
"""
import io, struct, sys, zipfile, zlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

def chunk(typ: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + typ + data + struct.pack(">I", zlib.crc32(typ + data))

def tiny_png(w=64, h=64) -> list:
    raw = b"".join(b"\x00" + b"".join(bytes([(x * 4) % 256, (y * 4) % 256, 128]) for x in range(w))
                   for y in range(h))
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    return [chunk(b"IHDR", ihdr), chunk(b"IDAT", zlib.compress(raw))]

def main():
    flag = make_flag("matryoshka")
    half = len(flag) // 2
    a, b = flag[:half], flag[half:]
    d = dist_dir(Path(__file__).parent)
    parts = tiny_png()
    parts.insert(1, chunk(b"tEXt", b"Comment\x00part1=" + a.encode()))
    png = b"\x89PNG\r\n\x1a\n" + b"".join(parts) + chunk(b"IEND", b"")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("secret/part2.txt", f"part2={b}\n")
    (d / "cover.png").write_bytes(png + buf.getvalue())
    write_answer(d, flag)

if __name__ == "__main__":
    main()
