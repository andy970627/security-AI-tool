# Crypto — 最難題重解

> 密碼題的「難」多半不在算力，而在**看出那個數學破綻**。以下三種手法是歷屆高難度 RSA／ECDSA 題的骨幹，本機全部重現驗證。

## 代表最難題 / Landmark problems

### 1. Google CTF 2022 — *Cycling*（⚪ 僅 writeup 脈絡）
- **來源**：[google/google-ctf](https://github.com/google/google-ctf)；writeup [ur4ndom](https://ur4ndom-dev-mirror.pages.dev/posts/2022-07-04-gctf-cycling)、[ctftime #34530](https://www.ctftime.org/writeup/34530)。
- **難度依據**：Google CTF 本身頂級賽，該題解隊數個位數；標籤 `factoring / pollard-p-1 / totient`。
- **考點**：RSA 的「循環攻擊」——若對密文反覆加密 e 次會回到明文（`c^(e^k) ≡ c mod n`），則找出該週期即可免分解 n 解密。關鍵在把週期問題化約成 `λ(λ(n))` 的因數，用 Pollard p−1 找階。
- **解法脈絡**：① 確認 `pow(c, e^k, n)==c` 的最小 k；② k 整除 `lcm(ord_p(e), ord_q(e))`；③ 用光滑性(Pollard p−1 類)求階 → 得 k → 解密。
- **未在本機重現**：需原題 `n,e,c`；此處改以下可自建的等價手法驗證。

### 2. ECDSA 弱 nonce（現實事件級）
- **來源**：PS3 簽章私鑰外洩、多起錢包弱 RNG；CTF 常見 ECDSA 題。
- **考點**：ECDSA 的 `s = k⁻¹(H + r·d) mod n`，只要 nonce `k` **重複**或**有偏置**，私鑰 `d` 就會外洩。

## 🟢 本機重現（全驗證 PASS）

### A. 低指數 RSA：Håstad 廣播 + Franklin–Reiter — [`repro/crypto/hastad_coppersmith.py`](repro/crypto/hastad_coppersmith.py)
- **Håstad**：同一明文用 e=3 廣播給 3 把公鑰 → CRT 合併得 `m³ mod ∏nᵢ`（= 真實 m³）→ 整數開三次根即得 m。
- **Franklin–Reiter**：已知兩明文差一個常數 r，`g₁(x)=xᵉ−c₁`、`g₂(x)=(x+r)ᵉ−c₂` 在 `Z_n[x]` 的 gcd 為 `x−m`。本機手刻多項式 gcd（含模反元素長除法），不依賴 sage。
- **驗證輸出**：兩法皆復原 `FLAG{h4stad_...}`。

### B. ECDSA 重複 nonce 直接解私鑰 — [`repro/crypto/ecdsa_nonce.py`](repro/crypto/ecdsa_nonce.py)
- 兩筆同 `k` 的簽章 `(r,s₁),(r,s₂)` → `k=(H₁−H₂)/(s₁−s₂)` → `d=(s₁k−H₁)/r`。自建 secp256k1 純 Python 點運算。
- **驗證**：復原 d 與真實私鑰逐位元相符。

### C. ECDSA 偏置 nonce → 隱藏數問題(HNP) → 格基攻擊 — [`repro/crypto/ecdsa_hnp.py`](repro/crypto/ecdsa_hnp.py)
- nonce 高位為 0（只有低 128 bit 隨機）時，把 `kᵢ = aᵢ + d·tᵢ (mod n)` 嵌入 Nguyen–Shparlinski 格，最短向量帶出 `d`。
- **手刻分數版 LLL**（Gram–Schmidt + size reduction + Lovász 條件，`fractions.Fraction` 精確運算），**不依賴 fpylll/sage**。
- **驗證**：7 筆簽章即復原 256-bit 私鑰。這是整個重現集最硬的一塊——格基約化在資安裡是重武器（RSA 部分資訊、背包、LWE 都靠它）。

## 高難度 Crypto 通用判題法
| 看到 | 多半是 | 先試 |
|---|---|---|
| e 很小(3/5)、多個密文 | Håstad／Coppersmith | CRT+開根、short-pad |
| 明文間有已知線性關係 | Franklin–Reiter | 多項式 gcd |
| 已知 d 或 p 的部分位元 | Coppersmith small-root | `small_roots`（sage）或手刻 LLL |
| ECDSA 多簽、k 可疑 | nonce 重複／偏置 | 直接解 or HNP+LLL |
| `c^(e^k)=c` 現象 | 循環攻擊 | Pollard p−1 求階 |
| 參數詭異的 RSA (n 共因、Fermat 近質) | 分解捷徑 | gcd 批次、Fermat、factordb |

工具鏈與更多題型見 [`../crypto.md`](../crypto.md)。
