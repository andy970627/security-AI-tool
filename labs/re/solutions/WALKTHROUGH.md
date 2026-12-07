# ⚠️ 雷：完整走查 / Walkthroughs

> 先自己解，卡住先看 [`../README.md`](../README.md) 的分層提示。每題都附 `solveN.py`，已在 Linux x86-64＋gcc 實測能解出正確 flag。

## Level 1：明碼比對
```bash
file bin/level1          # ELF 64-bit、動態連結、not stripped
strings bin/level1 | less   # 看到 r3v3rs1ng_15_r34d1ng
ltrace ./bin/level1      # 或看 strcmp("你的輸入", "r3v3rs1ng_15_r34d1ng")
```
**學到**：鑑別三件套永遠先跑。很多題（和真實程式的寫死密碼）在這一步就結束。

## Level 2：重複金鑰 XOR
1. Ghidra 開 `main`：長度檢查 `n != 21`，迴圈 `(buf[i] ^ key[i % 3]) != enc[i]`。
2. 點進 `key` 得到 `"k3y"`，點進 `enc` 複製 21 bytes（Ghidra：右鍵 → Copy Special → Python List）。
3. XOR 可逆 → `solve2.py`。

**學到**：從 `.rodata` 抄資料、辨識 `i % N` 的循環金鑰。

## Level 3：多步可逆轉換
1. `check` 裡每個字元依序：`t = s[i] + i*7` → `t = rol8(t, i%8)` → `t ^= 0x5a` → 比較。
2. 反推順序倒過來：XOR 0x5a → 右旋 `i%8` → 減 `i*7`（都取 `& 0xff`）。
3. `solve3.py`。

**學到**：多步轉換的反推＝**倒序＋每步取反運算**；注意 8 位元截斷。

## Level 4：反除錯
1. 直接跑和在 gdb 裡跑，正確答案在 gdb 裡會被判錯。
2. Ghidra：`traced()` 讀 `/proc/self/status` 的 `TracerPid`，再呼叫 `ptrace(PTRACE_TRACEME)`；`main` 裡 `k = traced() ? 0x37 : 0x13`。
3. 解法 A（靜態）：用 0x13 → `solve4.py`。
4. 解法 B（動態繞過，實測可行）：
   ```
   gdb ./bin/level4
   (gdb) break traced
   (gdb) run
   (gdb) finish
   (gdb) set $rax = 0
   (gdb) continue
   ```
**學到**：動態看到的值可能是程式故意給的假值。遇到「gdb 裡和外面結果不同」就找反除錯。常見手法：`ptrace` 自我附加、`TracerPid`、時間差、`int3` 掃描。

## Level 5：自製虛擬機
1. `run` 是 `for(;;) switch(code[pc++])`，`acc` 是累加器。整理成指令表：

   | opcode | 名稱 | 運算元 | 效果 |
   |---|---|---|---|
   | 0x01 | LOAD | idx | `acc = in[idx]` |
   | 0x02 | XOR | imm | `acc ^= imm` |
   | 0x03 | ADD | imm | `acc += imm` |
   | 0x04 | CMP | imm | 不等則 `ok = 0` |
   | 0x06 | LEN | n | 長度不等則 `ok = 0` |
   | 0x05 | END | — | 回傳 `ok` |
2. 寫反組譯器把 `code[]` 印成指令（`solve5.py` 前半），看出每字元是 `LOAD i / XOR a / ADD b / CMP c`。
3. 反推 `in[i] = (c - b) ^ a`。

**學到**：VM 題不要在 interpreter 裡單步，**先寫反組譯器**，把問題從「讀機器碼」變成「讀一段小程式」。注意它比完不會提早結束（沒有逐字元早退的側通道）。

## Level 6：線性方程組 → z3
1. `coef[12][12]` 與 `rhs[12]`，條件是 `Σ coef[r][j] * buf[j] == rhs[r]`。
2. 用 z3 加可列印範圍與 12 條等式 → `solve6.py`。
3. 延伸：這題係數矩陣可逆，用高斯消去法也能解；z3 的價值在條件變成非線性或位元運算時。

**學到**：把反編譯出的條件**機械式抄成約束**，不要手算。

## Level 7：main 之前的程式
1. 照 `main` 看，`key` 是未初始化的全域陣列（全 0）→ 用 0 解出亂碼。
2. 查 `main` 之前會跑什麼：
   ```bash
   readelf -S bin/level7 | grep init_array
   objdump -s -j .init_array bin/level7   # 列出函式位址
   nm bin/level7 | grep -E " t (early|setup)"
   ```
3. `early()`（`constructor(101)`，先跑）把 key 全設 0x21；`setup()`（預設優先序，後跑）改成 `key[i]*3 + i*5`。
4. `solve7.py`。

**學到**：`main` 不是起點。還要看 `.init_array`、TLS callback（Windows）、C++ 全域建構子、`LD_PRELOAD` 型的注入點。

## Level 8：去符號＋最佳化
1. `file` 顯示 stripped；Ghidra 從 `"Wrong."` 字串的交叉參考找回主函式。
2. 看到常數 `0x811c9dc5`（`xor`）與 `0x01000193`（`imul`）→ FNV-1a 32-bit 雜湊：
   ```bash
   objdump -d bin/level8 | grep -iE "811c9dc5|1000193"
   ```
3. 迴圈每次前進 2，對 2 bytes 算雜湊和 `table` 比對 → 每組 95² 種，查表爆破 → `solve8.py`。

**學到**：沒有符號時，**魔術常數**是最快的演算法指紋（AES S-box、SHA-256 初值、CRC32 多項式 `0xedb88320`、TEA `0x9e3779b9`）。雜湊不可逆，但輸入空間小就能爆破。

## 驗證全部解答
```bash
cd labs/re && make
for i in 1 2 3 4 5 6 7 8; do python3 solutions/solve$i.py | tail -1 | ./bin/level$i; echo; done
```
