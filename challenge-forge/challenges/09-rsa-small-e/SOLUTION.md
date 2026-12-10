# 09 小指數 RSA：SOP 與出題設計（有雷）

## 解題 SOP
1. **看參數找弱點**：`e = 3` 很小、沒有 padding → 小指數攻擊候選。
2. **先試 k = 0**：`m = ∛c`。不是完全立方數 → `m³` 繞過 `n` 了。
3. **窮舉 k**：`m³ = c + k·n`，k 從 0 開始，對每個 k 做整數立方根並檢查。
   ```python
   import gmpy2
   for k in range(10**6):
       r, exact = gmpy2.iroot(c + k*n, 3)
       if exact: print(int(r).to_bytes(200,'big').lstrip(b'\0')); break
   ```
4. 本題 k 落在幾千到六萬，普通筆電 1–3 秒內。解出的位元組前面是隨機墊料，`FORGE{...}` 在最後。`solve.py` 用純 Python 二分法開根號，不依賴 gmpy2。
5. 工具：[RsaCtfTool](https://github.com/RsaCtfTool/RsaCtfTool) 也內建這招，但先手算理解。

## 出題設計說明
- **考的技能**：RSA 沒有 padding 時的數學結構；整數 vs 浮點數精度；用「窮舉一個小變數」把不可能變可能。
- **手法來源**：picoCTF Cryptography 的 miniRSA（e=3、m³ 稍大於 n）；延伸到 Håstad 廣播攻擊（見 [`ctf/crypto.md`](../../../ctf/crypto.md)；PR #6 的 `ctf/hardest/crypto.md` 有本機重現）。
- **出題做法**：直接控制 `m³ ≈ K·n`（K 隨機 2000–60000）：先算出目標 m，再把 flag 放進低位元組。這樣「直接開根號」一定失敗，但窮舉一定在數秒內成功，難度穩定（PPP 建議：計算量要在一般電腦一小時內，本題刻意壓到秒級；picoCTF dev-advice 也提醒 webshell CPU 有限）。
- **難度旋鈕**：k 再大一點要改用 Coppersmith（已知明文高位，L4）；同一明文用三組不同 n 加密 → Håstad（L4）；`e = 65537` 但 `d` 很小 → Wiener（L3–L4）；共用質因數 → 多組 n 取 gcd（L3）。
- **防禦對照**：永遠用 OAEP padding（PKCS#1 v2）；不要自己實作 RSA。
