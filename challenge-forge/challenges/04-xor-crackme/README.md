# 04 XOR 密碼檢查器 / XOR Crackme

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| Reverse（靜態分析） | L2 基礎 | 20–40 分 | picoCTF「crackme」入門、labs/re 第 2 題 |

> 僅限本機或實驗環境練習。

## 題目敘述（發給玩家）
這支程式會問你密碼，密碼就是 flag。可惜 `strings` 看不到它。

## 發給玩家的檔案
- `dist/crackme`（Linux x86-64 ELF，沒有原始碼）

## 建題與驗證
```bash
python3 build.py && python3 solve.py
```

## 分層提示
1. `strings` 找不到，代表 flag 被轉換過才存進程式。找出比對密碼的函式。
2. `objdump -d crackme` 或 Ghidra 看 `check`：每個字元做了什麼運算才和一個陣列比？
3. XOR 可逆：`a ^ k = b` ⇒ `a = b ^ k`。把那個陣列每個位元組 XOR 回去。

解法與出題說明見 [`SOLUTION.md`](SOLUTION.md)（有雷）。
