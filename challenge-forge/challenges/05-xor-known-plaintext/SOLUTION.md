# 05 已知明文：SOP 與出題設計（有雷）

## 解題 SOP
1. 讀 `encrypt.py`：`ct[i] = flag[i] ^ key[i % len(key)]`，金鑰長度 1–6。
2. **已知明文**：flag 開頭一定是 `FORGE{`（6 個位元組）。
3. **推金鑰**：`key[i] = ct[i] ^ "FORGE{"[i]`，i = 0..L-1。
4. **試金鑰長度**：L 從 1 試到 6，用該金鑰解全文，檢查「全可列印、以 `}` 結尾」→ 就是答案。
   ```python
   ct = bytes.fromhex(open("cipher.hex").read())
   for L in range(1, 7):
       k = bytes(c ^ p for c, p in zip(ct, b"FORGE{"[:L]))
       print(L, bytes(b ^ k[i % L] for i, b in enumerate(ct)))
   ```
5. CyberChef 也行：From Hex → XOR（金鑰填你推出來的 hex）。

## 出題設計說明
- **考的技能**：XOR 性質、已知明文攻擊（known-plaintext）、Kerckhoffs 原則（演算法公開，安全只能靠金鑰）。
- **手法來源**：picoCTF Cryptography XOR 題；[Cryptopals](https://cryptopals.com/) Set 1 Challenge 5–6（重複金鑰 XOR）。
- **設計重點**：公開加密程式＋公開 flag 格式＝合理的已知明文，不用猜演算法（PPP 出題建議：密碼題要考「破」而不是「猜是哪種密碼」）。
- **難度旋鈕**：金鑰長度 > 已知明文長度（升 L3：要用 Hamming distance 估金鑰長度，再逐欄做頻率分析，即 Cryptopals 1-6）；明文換成長英文段落；改成 crib dragging（多段密文共用金鑰）。
- **真實對照**：重複使用串流金鑰（two-time pad）、WEP 的 IV 重用，都是同一類錯。
