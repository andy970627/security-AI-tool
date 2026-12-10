# 05 已知明文 / Known Plaintext

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| Crypto（重複金鑰 XOR） | L2 基礎 | 15–30 分 | picoCTF XOR 類題、Cryptopals Set 1 |

> 僅限本機或實驗環境練習。

## 題目敘述（發給玩家）
flag 被一把「長度不超過 6 位元組」的金鑰重複 XOR 加密。加密方式公開（`encrypt.py`），金鑰保密。提醒：本站所有 flag 都長 `FORGE{...}`。

## 發給玩家的檔案
- `dist/cipher.hex`、`dist/encrypt.py`

## 建題與驗證
```bash
python3 build.py && python3 solve.py
```

## 分層提示
1. 你知道明文開頭是哪幾個字元。
2. `c = p ^ k` ⇒ `k = c ^ p`。
3. 金鑰最長 6，而你知道 6 個明文字元。

解法與出題說明見 [`SOLUTION.md`](SOLUTION.md)（有雷）。
