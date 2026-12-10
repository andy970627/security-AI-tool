#!/usr/bin/env python3
"""解題側（純靜態）：
1) nm 找 enc 符號位址與大小  2) objdump -d check 找 xor 立即值＝金鑰
3) 由 section 表把虛擬位址換成檔案位移，讀出密文  4) 逐位元組 XOR 還原，再丟回程式驗證。"""
import re, subprocess, sys
from pathlib import Path

binp = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "dist/crackme")
sh = lambda *a: subprocess.run(a, capture_output=True, text=True, check=True).stdout

sym = re.search(r"^([0-9a-f]+) ([0-9a-f]+) R enc$", sh("nm", "-S", str(binp)), re.M)
addr, size = int(sym.group(1), 16), int(sym.group(2), 16)
dis = sh("objdump", "-d", "--no-show-raw-insn", str(binp))
check = dis[dis.index("<check>:"):].split("\n\n")[0]
key = int(re.search(r"xor\s+\$0x([0-9a-f]+)", check).group(1), 16) & 0xff
for line in sh("objdump", "-h", str(binp)).splitlines():      # VMA → file offset
    f = line.split()
    if len(f) >= 6 and f[1] == ".rodata":
        vma, foff = int(f[3], 16), int(f[5], 16)
raw = binp.read_bytes()[addr - vma + foff: addr - vma + foff + size]
flag = bytes(b ^ key for b in raw).decode()
out = subprocess.run([str(binp)], input=flag + "\n", capture_output=True, text=True).stdout
assert "Correct" in out, out
print(flag)
