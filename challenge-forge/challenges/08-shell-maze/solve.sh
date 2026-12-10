#!/usr/bin/env bash
# 解題側：只用標準 Linux 指令。用法：solve.sh [dist 目錄]
set -euo pipefail
D="${1:-$(dirname "$0")/dist}"
cd "$D/maze"
p1=$(grep -o 'part1=.*' ./- | cut -d= -f2)                       # 用 ./- 或 < - 避開「- 代表 stdin」
f2=$(find . -path ./inhere -prune -o -type f -name '*part two*' -print)   # ls -a 找隱藏；find 一次到位
p2=$(grep -o 'part2=.*' "$f2" | cut -d= -f2)                     # 檔名有空白 → 一定要加引號
f3=$(find inhere -type f -size 1033c ! -perm /111 -exec file {} + | grep -i text | cut -d: -f1)
p3=$(grep -o 'part3=[^ ]*' -- "$f3" | cut -d= -f2)                # 檔名以 - 開頭 → 用 -- 結束選項
echo "${p1}${p2}${p3}"
