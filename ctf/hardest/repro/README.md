# 重現題與本機驗證 / Reproductions (locally verified)

這些是**對照歷屆名題手法、在本容器實際跑過並驗證的重現題**，不是原賽題檔本身（原題檔與難度依據見上層各類別頁）。
做法對稱 [`../../../labs/re/`](../../../labs/re/)：出題者側腳本自建靶（binary/pcap/png），解題側腳本獨立解出並回灌驗證。
**僅限自有／隔離實驗環境執行。**

## 誠實分界
- 這裡的 flag 是重現題自訂字串，用來**證明手法真的被執行且解出**，不是宣稱解開了某場真實賽題。
- 原賽題多需原始附件或已下線的線上服務，無法在此容器完整復現；那些在各類別頁以官方／高評價 writeup 整理解法脈絡，並明確標為「未在本機重現」。

## 一鍵重跑
```bash
./run_all.sh          # 需 gcc、python3 + pwntools z3-solver gmpy2 sympy pycryptodome Pillow numpy
```

## 各題對照與驗證結果（最近一次 PASS=8 FAIL=0）

| 類別 | 腳本 | 手法（對照名題） | 驗證方式 |
|---|---|---|---|
| Crypto | `crypto/hastad_coppersmith.py` | 低指數 RSA：Håstad 廣播 + Franklin–Reiter 相關訊息 | CRT+開根／多項式 gcd 復原明文＝FLAG |
| Crypto | `crypto/ecdsa_nonce.py` | ECDSA 重複 nonce 直接解私鑰 | 復原 d 與真實私鑰相符 |
| Crypto | `crypto/ecdsa_hnp.py` | ECDSA 偏置 nonce → HNP → **手刻分數 LLL** | 7 筆簽章 (nonce<2^128) 復原 d 相符 |
| Reverse | `reverse/solve_vm.py` | 自製 VM 位元組碼逆向（Flare-On 式） | 從**編譯後 binary** 碾出位元組碼＋target → z3 反解 → 回灌 binary 顯示 Correct |
| Pwn | `pwn/solve_pwn.py` | leak libc → ret2libc ROP | pwntools 對自建 process 取得 root shell、讀出 flag |
| Forensics | `forensics/solve_forensics.py` | DNS 子網域外洩 + PNG LSB 隱寫 | 純 struct 解 pcap／PIL 讀 LSB，兩路還原同一 flag |
| Misc | `misc/solve_misc.py` | pyjail：`type.__subclasses__` 物件圖逃逸 | 繞過黑名單＋清空的 builtins，讀出 flag |
| Web | `web/solve_web.py` | boolean-based blind SQLi | 對 stdlib 自架 sqlite 服務，二分搜尋逐字元抽出 flag |

> 完整逐題解說見上層 [`../`](../) 各類別頁的「本機重現」段。
