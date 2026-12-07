#!/usr/bin/env python3
"""解答腳本（雷）。常數是從反編譯器／hexdump 抄出來的，解題時請自己抄一次。"""
# 從常數 0x811c9dc5 / 0x01000193 認出 FNV-1a 32-bit，每 2 字元一組比對。
# 每組只有 95*95 種可列印組合，直接爆破。
import itertools
table = [0x6322e9d5, 0x3249ac22, 0x8729de46, 0x463643e6, 0x0d44f4b5, 0x4936489f, 0x3251fae7, 0x10202895, 0x964a498e, 0xa00bf08d, 0x724593b4, 0x43430b20]

def fnv1a(b):
    h = 0x811c9dc5
    for x in b:
        h ^= x
        h = (h * 0x01000193) & 0xffffffff
    return h

lut = {}
for a, b in itertools.product(range(0x20, 0x7f), repeat=2):
    lut.setdefault(fnv1a(bytes([a, b])), bytes([a, b]))
print(b"".join(lut[h] for h in table).decode())
