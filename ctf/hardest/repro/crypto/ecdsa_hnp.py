#!/usr/bin/env python3
"""ECDSA 偏置 nonce → 隱藏數問題(HNP) → LLL 格基攻擊。手刻分數 LLL，不依賴 sage/fpylll。
Nguyen–Shparlinski 嵌入。僅用自建金鑰。"""
import hashlib, random
from fractions import Fraction as F
p=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
Gx=0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy=0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
def inv(a,m):return pow(a,-1,m)
def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    if P[0]==Q[0] and (P[1]+Q[1])%p==0:return None
    lam=(3*P[0]*P[0])*inv(2*P[1],p)%p if P==Q else (Q[1]-P[1])*inv(Q[0]-P[0],p)%p
    x=(lam*lam-P[0]-Q[0])%p;return (x,(lam*(P[0]-x)-P[1])%p)
def mul(k,P):
    R=None
    while k:
        if k&1:R=add(R,P)
        P=add(P,P);k>>=1
    return R
G=(Gx,Gy)
def h(msg):return int.from_bytes(hashlib.sha256(msg).digest(),'big')%n
def sign(msg,d,k):
    r=mul(k,G)[0]%n;return r,inv(k,n)*(h(msg)+r*d)%n
def lll(B,delta=F(3,4)):
    B=[[F(x) for x in row] for row in B];N=len(B)
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    def gram():
        Bs=[];mu=[[F(0)]*N for _ in range(N)]
        for i in range(N):
            v=B[i][:]
            for j in range(i):
                mu[i][j]=dot(B[i],Bs[j])/dot(Bs[j],Bs[j])
                v=[v[t]-mu[i][j]*Bs[j][t] for t in range(N)]
            Bs.append(v)
        return Bs,mu
    Bs,mu=gram();k=1
    while k<N:
        for j in range(k-1,-1,-1):
            q=round(mu[k][j])
            if q:
                B[k]=[B[k][t]-q*B[j][t] for t in range(N)];Bs,mu=gram()
        if dot(Bs[k],Bs[k])>=(delta-mu[k][k-1]**2)*dot(Bs[k-1],Bs[k-1]):k+=1
        else:
            B[k],B[k-1]=B[k-1],B[k];Bs,mu=gram();k=max(k-1,1)
    return B
d=random.randrange(1,n)
KBITS=128;X=1<<KBITS;sigs=[]
for _ in range(7):
    k=random.randrange(1,X);msg=f"m{random.random()}".encode()
    r,s=sign(msg,d,k);sigs.append((h(msg),r,s))
m=len(sigs)
t=[r*inv(s,n)%n for (H,r,s) in sigs]
a=[(-H*inv(s,n))%n for (H,r,s) in sigs]
M=[[F(0)]*(m+2) for _ in range(m+2)]
for i in range(m):M[i][i]=F(n)
for i in range(m):M[m][i]=F(t[i]);M[m+1][i]=F(a[i])
M[m][m]=F(X,n);M[m+1][m+1]=F(X)
red=lll(M)
found=None
for row in red:
    for i in range(m):
        for kc in (row[i],-row[i]):
            if kc!=int(kc):continue
            kc=int(kc)
            if 0<kc<X:
                H,r,s=sigs[i]
                dd=(s*kc-H)*inv(r,n)%n
                if mul(dd,G)==mul(d,G):found=dd;break
        if found:break
    if found:break
print("[*] 真實私鑰 d     =",hex(d))
print("[b 偏置nonce HNP] d =",hex(found) if found else "未找到",
      "| 正確" if found==d else "| 錯誤  (簽章數",m,"nonce<2^%d)"%KBITS)
