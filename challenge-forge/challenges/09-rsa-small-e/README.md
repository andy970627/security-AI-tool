# 09 小指數 RSA / Small-e RSA

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| Crypto（RSA 誤用） | L3 進階 | 30–60 分 | picoCTF「miniRSA」「Mind your Ps and Qs」 |

> 僅限本機或實驗環境練習。

## 題目敘述（發給玩家）
這是教科書 RSA，沒有 padding，`e = 3`，`n` 有 1024 位元，分解不了。`output.txt` 給你 `n, e, c`。

## 發給玩家的檔案
- `dist/output.txt`

## 建題與驗證
```bash
python3 build.py && python3 solve.py
```

## 分層提示
1. 如果 `m³ < n`，那 `c = m³`，直接開立方根。
2. 開了不是整數？那代表 `m³` 比 `n` 大一些：`c = m³ − k·n`。
3. `k` 不大，從 0 往上試 `c + k·n` 是不是完全立方數。開根號要用整數運算（`gmpy2.iroot` 或自己寫二分搜尋），浮點數精度不夠。

解法與出題說明見 [`SOLUTION.md`](SOLUTION.md)（有雷）。
