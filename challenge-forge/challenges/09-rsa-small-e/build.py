#!/usr/bin/env python3
"""出題側：教科書 RSA（沒有 padding），e = 3，n 約 1024 位元。
flag 前面墊一段隨機高位讓 m^3 稍微「超過」n 一點點（繞回 k 圈，k 很小），
所以直接開立方根不行，要窮舉 c + k·n 才開得出來（picoCTF miniRSA 類題的進階版）。"""
import random, secrets, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

def is_probable_prime(n, rounds=40):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for _ in range(rounds):
        x = pow(random.randrange(2, n - 1), d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1: break
        else:
            return False
    return True

def gen_prime(bits, e):
    while True:
        p = secrets.randbits(bits) | (1 << bits - 1) | 1
        if p % e != 1 and is_probable_prime(p):
            return p

def main():
    flag = make_flag("smalle")
    e = 3
    p, q = gen_prime(512, e), gen_prime(512, e)
    n = p * q
    fb = flag.encode()
    # 讓 m^3 ≈ K·n（K 介於 2000~60000）：算出目標 m，再把 flag 放在低位元組、高位是一段隨機墊料
    K = random.randint(2000, 60000)
    lo, hi = 0, 1 << 400
    while lo < hi:                                   # 整數立方根 of K·n
        mid = (lo + hi) // 2
        if mid ** 3 < K * n: lo = mid + 1
        else: hi = mid
    shift = 8 * (len(fb) + 1)                        # 墊料與 flag 之間留一個 \n 當分隔
    m = ((lo >> shift) << shift) | (0x0A << (shift - 8)) | int.from_bytes(fb, "big")
    c = pow(m, e, n)
    k = m ** 3 // n
    d = dist_dir(Path(__file__).parent)
    (d / "output.txt").write_text(f"n = {n}\ne = {e}\nc = {c}\n")
    write_answer(d, flag)
    print(f"[build] wraps k = {k}")

if __name__ == "__main__":
    main()
