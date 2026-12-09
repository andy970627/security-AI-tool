#!/usr/bin/env bash
# 一鍵重跑全部重現題並驗證。需求：gcc、python3 與 pwntools/z3/gmpy2/sympy/pycryptodome/Pillow/numpy。
# 產生檔（binary/pcap/png）皆由腳本自建，已 gitignore；僅限本機/隔離環境執行。
set -u; cd "$(dirname "$0")"; PASS=0; FAIL=0
run(){ echo "===== $1 ====="; if ( cd "$2" && eval "$3" ); then echo "[PASS] $1"; PASS=$((PASS+1)); else echo "[FAIL] $1"; FAIL=$((FAIL+1)); fi; echo; }
run "crypto: Håstad + Franklin-Reiter"      crypto  "python3 hastad_coppersmith.py"
run "crypto: ECDSA 重複 nonce"               crypto  "python3 ecdsa_nonce.py"
run "crypto: ECDSA 偏置 nonce HNP (LLL)"     crypto  "python3 ecdsa_hnp.py"
run "reverse: VM 位元組碼 crackme (z3)"      reverse "gcc -O2 -o gen_target gen_target.c && ./gen_target>target_data.c && gcc -O2 -o vmcrackme vmcrackme.c target_data.c && python3 solve_vm.py"
run "pwn: leak-libc + ret2libc ROP"          pwn     "gcc -fno-stack-protector -no-pie -z noexecstack -o vuln vuln.c 2>/dev/null; printf 'flag{pwn_ret2libc_leak_then_system_shell}\n'>flag; python3 solve_pwn.py"
run "forensics: DNS exfil pcap + LSB stego"  forensics "python3 gen_forensics.py && python3 solve_forensics.py"
run "misc: pyjail 逃逸"                       misc    "python3 solve_misc.py"
run "web: boolean-based blind SQLi"          web     "python3 solve_web.py"
echo "====== 合計 PASS=$PASS FAIL=$FAIL ======"; exit $FAIL
