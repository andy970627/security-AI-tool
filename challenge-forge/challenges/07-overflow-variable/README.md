# 07 蓋掉身分 / Overflow the Variable

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| Pwn（棧緩衝區溢位） | L2 基礎 | 20–40 分 | picoCTF「buffer overflow 0/1」、pwn.college 入門 |

> 僅限本機或實驗環境練習。

## 題目敘述（發給玩家）
只有 admin 能看到 flag。系統說你是 guest。原始碼 `vuln.c` 附上了，`flag.txt` 在「伺服器」上（本機練習時放在 dist/）。

## 發給玩家的檔案
- `vuln.c`、`dist/vuln`

## 建題與驗證
```bash
python3 build.py && python3 solve.py
```

## 分層提示
1. `name` 有多大？`fgets` 讀多少？
2. `struct` 裡的欄位在記憶體中是連續的，`name` 後面緊接著誰？
3. x86-64 是小端序（little-endian）：`0x1337c0de` 在記憶體裡的位元組順序是什麼？

解法與出題說明見 [`SOLUTION.md`](SOLUTION.md)（有雷）。
