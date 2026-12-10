#!/usr/bin/env python3
"""解題側：c = m^3 − k·n。對 k = 0,1,2,… 試 c + k·n 是不是完全立方數。"""
import re, sys
from pathlib import Path

def icbrt(x):                       # 整數立方根（二分搜尋，不用浮點數避免精度問題）
    lo, hi = 0, 1 << (x.bit_length() // 3 + 2)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 3 < x: lo = mid + 1
        else: hi = mid
    return lo

txt = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "dist/output.txt").read_text()
n, e, c = (int(re.search(rf"{k} = (\d+)", txt).group(1)) for k in "nec")
for k in range(1 << 20):
    x = c + k * n
    r = icbrt(x)
    if r ** 3 == x:
        m = r.to_bytes((r.bit_length() + 7) // 8, "big")
        print(f"[solve] k = {k}", file=sys.stderr)
        print(re.search(rb"FORGE\{[^}]+\}", m).group(0).decode()); break
else:
    sys.exit("failed")
