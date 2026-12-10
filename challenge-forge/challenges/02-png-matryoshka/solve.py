#!/usr/bin/env python3
"""解題側：1) 逐 chunk 走訪 PNG 找文字中繼資料 2) 在 IEND 之後找 PK\x03\x04 切出 ZIP。"""
import io, re, struct, sys, zipfile
from pathlib import Path

def main():
    p = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "dist/cover.png")
    data = p.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    off, part1 = 8, None
    while True:
        ln, typ = struct.unpack(">I4s", data[off:off + 8])
        body = data[off + 8: off + 8 + ln]
        if typ in (b"tEXt", b"iTXt", b"zTXt"):
            print(f"[solve] {typ.decode()}: {body!r}", file=sys.stderr)
            m = re.search(rb"part1=(\S+)", body)
            part1 = m.group(1).decode() if m else part1
        off += 12 + ln
        if typ == b"IEND":
            break
    trailer = data[off:]
    print(f"[solve] {len(trailer)} bytes after IEND, starts {trailer[:4]!r}", file=sys.stderr)
    z = zipfile.ZipFile(io.BytesIO(trailer[trailer.index(b"PK\x03\x04"):]))
    part2 = re.search(r"part2=(\S+)", z.read("secret/part2.txt").decode()).group(1)
    print(part1 + part2)

if __name__ == "__main__":
    main()
