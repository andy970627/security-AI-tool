# 🔬 逆向實務練習 / RE Practice Labs

> 8 題自製練習，由淺到深，每題練一個逆向核心技能。**全部在本機實驗環境跑**（建議用 Linux VM，見 [`../../tools/virtualization.md`](../../tools/virtualization.md)）。
> 這些是自己寫的練習程式，不是惡意程式；但養成習慣：**不明來源的執行檔一律進 VM 再跑**。角色說明見 [`../../roles/re-researcher.md`](../../roles/re-researcher.md)。

## 開始 / Setup
```bash
cd labs/re
make            # 需要 gcc；編譯到 bin/level1 … bin/level8
./bin/level1    # 輸入密碼，答對會印出 LAB{...}
```
- ⚠️ `src/` 是原始碼＝答案。**練習時只碰 `bin/` 的執行檔**，最好請朋友編好給你，或編完把 `src/` 移走。
- 工具：`file`、`strings`、`ltrace`、`objdump`、gdb（加 [pwndbg](https://github.com/pwndbg/pwndbg) 或 [GEF](https://github.com/hugsy/gef)）、[Ghidra](https://ghidra-sre.org/)、Python 3、[z3](https://github.com/Z3Prover/z3)（`pip install z3-solver`）。
- 每題的提示分三層，**卡 15 分鐘才看下一層**。解答與完整走查在 [`solutions/`](solutions/)（雷）。

## 題目一覽 / Levels

| # | 主題 | 練的技能 | 對應能力等級 |
|---|---|---|---|
| 1 | 明碼比對 | 鑑別三件套：`file` / `strings` / `ltrace` | Lv1 |
| 2 | 重複金鑰 XOR | 從 `.rodata` 抄陣列、寫逆運算 | Lv1–2 |
| 3 | 多步可逆轉換 | 在 Ghidra 讀懂迴圈、逐步反推（加法→位元旋轉→XOR） | Lv2 |
| 4 | 反除錯 | 辨識 `ptrace` / `TracerPid` 檢查、知道動態值會說謊 | Lv3 |
| 5 | 自製虛擬機 | 讀懂 interpreter、**寫 bytecode 反組譯器** | Lv4 |
| 6 | 線性方程組 | 把條件抄成約束，用 z3 求解 | Lv3 |
| 7 | main 之前的程式 | 找 `.init_array` 裡的 constructor，別只讀 `main` | Lv3 |
| 8 | 去符號＋最佳化 | 在 strip、`-O2` 下靠**魔術常數**認出演算法，分組爆破 | Lv3–4 |

## 提示 / Hints

<details><summary>Level 1</summary>

1. 密碼可能就躺在執行檔裡。
2. `strings bin/level1`，找看起來像密碼的那行。
3. 或 `ltrace ./bin/level1`，看 `strcmp` 的第二個參數。
</details>

<details><summary>Level 2</summary>

1. 程式把你的輸入逐字元和某個東西運算，再跟一個陣列比較。
2. 在 Ghidra 找到那個陣列與金鑰字串；注意 `i % 3`。
3. XOR 的反運算就是 XOR：`flag[i] = enc[i] ^ key[i % 3]`。
</details>

<details><summary>Level 3</summary>

1. 找到 `check`，把每一步轉換按順序寫下來。
2. 反推時順序要倒過來，每一步換成反運算（rol ↔ ror、加 ↔ 減）。
3. 第 i 個字元：先 XOR 0x5A，再右旋 `i % 8` 位，最後減 `i * 7`。
</details>

<details><summary>Level 4</summary>

1. 在 gdb 裡跑和直接跑，同一個輸入的結果一樣嗎？
2. 找 `ptrace` 和讀 `/proc/self/status` 的地方，看它們影響了哪個變數。
3. 金鑰有兩個值；**沒被除錯時**用的那個才是真的。可以純靜態解，或在 gdb 把 `traced()` 的回傳值改成 0。
</details>

<details><summary>Level 5</summary>

1. `run` 是一個 `switch` 迴圈：它在執行一段 byte 陣列裡的「程式」。
2. 把每個 case 寫成指令名稱（LOAD / XOR / ADD / CMP / LEN / END），注意哪些指令有運算元。
3. 寫一支 Python 把 `code[]` 轉成指令清單，會看到每個字元都是 `LOAD i; XOR a; ADD b; CMP c` 的固定模式。
</details>

<details><summary>Level 6</summary>

1. 一個 12×12 的係數表和 12 個目標值。
2. 這是線性方程組：`Σ coef[r][j] * flag[j] == rhs[r]`。
3. 用 z3 宣告 12 個變數、加上「可列印字元」與 12 條等式，`check()` 後取 model。
</details>

<details><summary>Level 7</summary>

1. 照 `main` 的邏輯解出來是亂碼？那 `key` 的值一定不是你以為的。
2. `readelf -S` 找 `.init_array`，它列出 `main` 之前會跑的函式。
3. 有兩個 constructor，優先序不同：先全設成某值，再逐位改寫。
</details>

<details><summary>Level 8</summary>

1. 沒有符號，從 `puts("Wrong.")` 的字串交叉參考找回主邏輯。
2. 注意兩個 32 位元常數：Google 一下 `0x811c9dc5`。
3. 每 2 個字元算一次雜湊和表比較；可列印字元只有 95×95 種組合。
</details>

## 練完之後 / Next
- 外部題庫進階路線：[`ladder.md`](ladder.md)
- 每題解完寫三行解題筆記（卡在哪、怎麼突破、下次先試什麼），累積成自己的套路。
- 練出手感後，試著**自己出一題**給朋友解，這是 Lv5 的門檻。
