#!/usr/bin/env python3
"""
Crypto 重現：ECDSA 隨機數(k)攻擊——(a)重複 nonce 直接解私鑰；(b)偏置 nonce 的 HNP
格基攻擊（手刻 LLL，不依賴 fpylll/sage）。對照現實：PS3 簽章私鑰外洩、多起
ECDSA 弱 RNG 事件、CTF 常見 ECDSA 題。僅用自建金鑰與簽章資料。
"""
import hashlib, random
# secp256k1
p=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx=0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy=0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
def inv(a,m): return pow(a,-1,m)
def add(P,Q):
    if P is None: return Q
    if Q is None: return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0: return None
    if P==Q: lam=(3*P[0]*P[0])*inv(2*P[1],p)%p
    else: lam=(Q[1]-P[1])*inv(Q[0]-P[0],p)%p
    x=(lam*lam-P[0]-Q[0])%p; y=(lam*(P[0]-x)-P[1])%p; return (x,y)
def mul(k,P):
    R=None
    while k: 
        if k&1: R=add(R,P)
        P=add(P,P); k>>=1
    return R
G=(Gx,Gy)
def h(m): return int.from_bytes(hashlib.sha256(m).digest(),'big')%n
def sign(m,d,k):
    r=mul(k,G)[0]%n; s=inv(k,n)*(h(m)+r*d)%n; return r,s

d=random.randrange(1,n)                       # 受害者私鑰（待復原）
print("[*] 真實私鑰 d =", hex(d))

# (a) 重複 nonce
k=random.randrange(1,n)
m1,m2=b"transfer 1 BTC to A",b"transfer 1 BTC to B"
r1,s1=sign(m1,d,k); r2,s2=sign(m2,d,k)
assert r1==r2
k_rec=(h(m1)-h(m2))*inv((s1-s2)%n,n)%n
d_a=(s1*k_rec-h(m1))*inv(r1,n)%n
print("[a 重複nonce]  復原 d =", hex(d_a), "| 正確" if d_a==d else "| 錯誤")
print("[i] 偏置 nonce 的 HNP 格基攻擊見 ecdsa_hnp.py")
