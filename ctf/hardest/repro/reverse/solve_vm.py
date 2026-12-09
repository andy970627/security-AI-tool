#!/usr/bin/env python3
"""從『編譯後的 binary』碾出 VM 位元組碼與 target，在 z3 裡符號化模擬整台 VM 反解輸入。
模型對照：Flare-On / HITCON 自製 VM 逆向題的標準打法（看懂 dispatcher→用 SMT 反運算）。"""
import subprocess,re,sys
from z3 import *
BIN="vmcrackme"
data=open(BIN,"rb").read()
# 1) 碾出位元組碼：magic 'VMPROG__' 之後連續 4-byte 指令，直到遇到字串結尾
i=data.index(b"VMPROG__")+8
code=data[i:i+32]                     # 8 條 * 4 bytes（已知此題 program 長度）
N=32
prog=[tuple(code[c*4:c*4+4]) for c in range(len(code)//4)]
print("[*] 碾出的位元組碼:")
names={0:"LOAD",1:"ADD",2:"XOR",3:"ROL",4:"ADDPREV",5:"STORE"}
for op,a,b,imm in prog: print("    %-8s a=%d b=%d imm=0x%02x"%(names.get(op,op),a,b,imm))
# 2) 碾出 target（TARGET_DATA 在 .rodata；用 objdump 找符號位址再讀）
syms=subprocess.check_output(["objdump","-t",BIN]).decode()
m=re.search(r"([0-9a-f]+)\s+g\s+O\s+\.rodata\s+([0-9a-f]+)\s+TARGET_DATA",syms)
addr=int(m.group(1),16)
rod=subprocess.check_output(["objdump","-s","-j",".rodata",BIN]).decode()
rodbytes={}
for line in rod.splitlines():
    mm=re.match(r"\s*([0-9a-f]{4,})\s+((?:[0-9a-f]{2,8}\s){1,4})",line)
    if mm:
        base=int(mm.group(1),16); hexs="".join(mm.group(2).split())
        for k in range(len(hexs)//2): rodbytes[base+k]=int(hexs[2*k:2*k+2],16)
target=[rodbytes[addr+k] for k in range(N)]
print("[*] target =",bytes(target).hex())
# 3) z3 符號模擬
def rol(v,s): s&=7; return RotateLeft(v,s)
inp=[BitVec(f"b{i}",8) for i in range(N)]
s=Solver()
reg1=BitVecVal(0,8)
for idx in range(N):
    reg0=BitVecVal(0,8); reg=[reg0,reg1,BitVecVal(0,8),BitVecVal(0,8)]
    for op,a,b,imm in prog:
        if op==0: reg[0]=inp[idx]
        elif op==1: reg[0]=reg[0]+imm
        elif op==2: reg[0]=reg[0]^reg[b]
        elif op==3: reg[0]=rol(reg[0],imm)
        elif op==4: reg[0]=reg[0]+reg[1]
        elif op==5: s.add(reg[0]==target[idx]); reg1=reg[0]
    s.add(inp[idx]>=0x20, inp[idx]<0x7f)   # 可列印
assert s.check()==sat,"unsat"
mdl=s.model()
flag=bytes(mdl[inp[i]].as_long() for i in range(N))
print("[*] z3 反解輸入 =",flag.decode())
out=subprocess.run([f"./{BIN}"],input=flag+b"\n",capture_output=True).stdout.decode()
print("[*] 回灌 binary 驗證 =>",out.strip())
sys.exit(0 if "Correct" in out else 1)
