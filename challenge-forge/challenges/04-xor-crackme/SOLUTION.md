# 04 XOR 密碼檢查器：SOP 與出題設計（有雷）

## 解題 SOP
1. **先跑一次、看行為**：`./crackme` → 要 Password，錯了印 Wrong。`file crackme`：64 位元 ELF、沒去符號（not stripped）。
2. **strings 沒有 flag** → 推測有轉換。`nm -S crackme | grep enc` 看到唯讀資料區（`R`）一個叫 `enc` 的陣列與長度。
3. **讀比對邏輯**：
   ```bash
   objdump -d --no-show-raw-insn crackme | sed -n '/<check>:/,/^$/p'
   ```
   找到 `xor $0x??,%eax` → 金鑰；接著和 `enc[i]` 比較。Ghidra 反編譯會直接看到 `if ((s[i] ^ KEY) != enc[i]) return 0;`。
4. **取出密文**：`objdump -s -j .rodata crackme`，或用 gdb：`gdb -batch -ex 'x/40bx &enc' ./crackme`。
5. **反運算**：每個位元組 `^ KEY` → flag。丟回程式確認印出 Correct（`solve.py` 全程靜態完成，並回灌驗證）。
6. 工具：[Ghidra](https://github.com/NationalSecurityAgency/ghidra)、GNU binutils（objdump/nm）、gdb。

## 出題設計說明
- **考的技能**：從「strings 失敗」推出資料被轉換；找比對函式；可逆運算的反推。
- **手法來源**：picoCTF Reverse Engineering 入門 crackme；本庫 [`labs/re`](../../../labs/re/README.md) 的 XOR 關。
- **出題做法**：build.py 用模板生成 C 原始碼、金鑰每實例隨機，`-O0` 編譯讓組語好讀；原始碼以 `.` 開頭放 dist 不發。
- **唯一解**：逐字元比對＋長度檢查，保證只有一個輸入能過（PPP 出題建議：逆向題最常見的翻車就是「多解」）。
- **難度旋鈕**：去符號（`-s`）、改 `-O2`（迴圈被向量化）、金鑰隨位置變化（`k + i`）、多步運算（加、旋轉、置換）、反除錯（`ptrace`）→ 都能一路升到 L4。
