#!/usr/bin/env python3
"""解答腳本（雷）。常數是從反編譯器／hexdump 抄出來的，解題時請自己抄一次。"""
expected = bytes([0x28, 0x34, 0x50, 0x10, 0x53, 0x90, 0x38, 0xe8, 0xfc, 0x1d, 0xcc, 0xa9, 0x76, 0x60, 0x3f, 0xb7, 0xbe])

def ror8(x, r):
    r %= 8
    return ((x >> r) | (x << (8 - r))) & 0xff if r else x

out = []
for i, e in enumerate(expected):
    t = e ^ 0x5A           # 反向第 3 步：xor
    t = ror8(t, i % 8)     # 反向第 2 步：rol → ror
    t = (t - i * 7) & 0xff  # 反向第 1 步：加法 → 減法
    out.append(t)
print(bytes(out).decode())
