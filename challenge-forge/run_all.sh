#!/usr/bin/env bash
# 一鍵驗證全部自製題：每題「建題 → (起服務) → 解題 → 比對答案」，重複 N 輪（每輪 flag 與隨機參數都不同）。
# 用法：./run_all.sh [輪數，預設 3]   僅在本機實驗環境執行；服務只綁 127.0.0.1。
set -u
ROUNDS="${1:-3}"
ROOT="$(cd "$(dirname "$0")" && pwd)"
pass=0; fail=0; port=19000
for dir in "$ROOT"/challenges/*/; do
  name=$(basename "$dir")
  ok=0
  for r in $(seq 1 "$ROUNDS"); do
    rm -rf "$dir/dist"
    python3 "$dir/build.py" >/dev/null 2>&1 || { echo "BUILD FAIL $name"; break; }
    pid=""
    if [ -f "$dir/serve.py" ]; then
      port=$((port + 1))
      python3 "$dir/serve.py" "$port" >/dev/null 2>&1 & pid=$!
      for _ in $(seq 1 50); do (echo > /dev/tcp/127.0.0.1/$port) 2>/dev/null && break; sleep 0.1; done
      arg="http://127.0.0.1:$port"
    else
      arg=""
    fi
    if [ -f "$dir/solve.sh" ]; then got=$(bash "$dir/solve.sh" 2>/dev/null | tail -1)
    else got=$(python3 "$dir/solve.py" $arg 2>/dev/null | tail -1); fi
    [ -n "$pid" ] && kill "$pid" 2>/dev/null && wait "$pid" 2>/dev/null
    want=$(cat "$dir/dist/.answer")
    if [ "$got" = "$want" ]; then ok=$((ok + 1)); else echo "  round $r: got '$got' want '$want'"; fi
  done
  if [ "$ok" = "$ROUNDS" ]; then echo "PASS $name ($ok/$ROUNDS)"; pass=$((pass + 1));
  else echo "FAIL $name ($ok/$ROUNDS)"; fail=$((fail + 1)); fi
done
echo "PASS=$pass FAIL=$fail"
[ "$fail" = 0 ]
