#!/usr/bin/env python3
"""
Crypto 重現：Håstad 廣播攻擊 + Coppersmith short-pad / 相關訊息攻擊
模型對照：低指數 RSA 經典難題（e=3，同一明文廣播給多把公鑰；或兩段只差已知
padding 的相關密文）。對應現實：Håstad(1988)、Franklin–Reiter、Coppersmith(1996)。
僅限自有/實驗資料。純 sympy 實作，不依賴 sage。
"""
from sympy import integer_nthroot, gcd
from Crypto.Util.number import getPrime, bytes_to_long, long_to_bytes
from sympy.ntheory.modular import crt
import random

FLAG = b"FLAG{h4stad_br04dc4st_th3n_c0ppersm1th_sh0rt_p4d}"

# ---------- 1) Håstad 廣播（e=3，三把不同模數，同一明文）----------
def hastad_broadcast():
    e = 3
    m = bytes_to_long(FLAG)
    ns, cs = [], []
    for _ in range(e):
        p, q = getPrime(512), getPrime(512)
        n = p*q
        ns.append(n); cs.append(pow(m, e, n))
    # CRT 合併得到 m^e（在 N=∏n 下唯一），再開 e 次方根
    M, _ = crt(ns, cs)
    root, exact = integer_nthroot(int(M), e)
    assert exact, "開根不精確——廣播攻擊前提被破壞"
    return long_to_bytes(root)

# ---------- 2) Franklin–Reiter 相關訊息（e=3，m 與 m+r 已知線性關係）----------
def poly_gcd(a, b, n):
    # 在 Z_n[x] 上求多項式 gcd（係數 list，低次在前）
    def deg(p):
        d=len(p)-1
        while d>0 and p[d]%n==0: d-=1
        return d
    def norm(p):
        p=[c%n for c in p]
        while len(p)>1 and p[-1]==0: p.pop()
        return p
    a,b=norm(a),norm(b)
    while deg(b)>0 or (b[0]%n)!=0:
        # 以 b 的首項係數反元素做多項式長除法取餘式
        inv=pow(b[deg(b)], -1, n)
        while deg(a)>=deg(b) and deg(a)>0:
            shift=deg(a)-deg(b)
            coef=(a[deg(a)]*inv)%n
            for i in range(deg(b)+1):
                a[i+shift]=(a[i+shift]-coef*b[i])%n
            a=norm(a)
        a,b=b,a
    return norm(a)

def franklin_reiter():
    e=3
    p,q=getPrime(512),getPrime(512); n=p*q
    m=bytes_to_long(FLAG)
    r=random.randrange(1,1<<64)           # 已知偏移
    c1=pow(m,e,n); c2=pow(m+r,e,n)
    # g1(x)=x^e - c1 ; g2(x)=(x+r)^e - c2 ; gcd 的根即 m
    g1=[(-c1)%n]+[0]*(e-1)+[1]
    # (x+r)^3 展開
    g2=[(r**3 - c2)%n,(3*r*r)%n,(3*r)%n,1]
    g=poly_gcd(g1,g2,n)          # 應為 x - m （一次式）
    # g = [ -m , 1 ]  → m = -g[0] * inv(g[1])
    m_rec=(-g[0]*pow(g[1],-1,n))%n
    return long_to_bytes(m_rec)

if __name__=="__main__":
    a=hastad_broadcast()
    print("[Håstad 廣播]      復原:", a.decode(), "| 正確" if a==FLAG else "| 錯誤")
    b=franklin_reiter()
    print("[Franklin–Reiter] 復原:", b.decode(), "| 正確" if b==FLAG else "| 錯誤")
