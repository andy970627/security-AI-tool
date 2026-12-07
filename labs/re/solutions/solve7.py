#!/usr/bin/env python3
"""解答腳本（雷）。常數是從反編譯器／hexdump 抄出來的，解題時請自己抄一次。"""
# main 只看到 key[i] 拿來 xor，但 key 在 main 之前被兩個 constructor 改過：
#   early()（優先序 101，先跑）：key 全設 0x21
#   setup()（預設優先序，後跑）：key[i] = key[i] * 3 + i * 5
# 只讀 main、以為 key 全 0 的人會解出亂碼。
expected = bytes([0x52, 0x06, 0x5c, 0x06, 0x28, 0x0e, 0xf4, 0xe8, 0xf8, 0xcf, 0xf7, 0xa9, 0xf9, 0x94, 0xdb, 0x9d, 0xec, 0xd5, 0x89, 0xf3, 0xa9])
key = [(0x21 * 3 + i * 5) & 0xff for i in range(len(expected))]
print(bytes(c ^ k for c, k in zip(expected, key)).decode())
