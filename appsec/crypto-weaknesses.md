# 密碼學實作弱點與後量子遷移 / Crypto Implementation Weaknesses & PQC

> **僅限授權測試與自建靶。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。CTF crypto 解題見 [`../ctf/crypto.md`](../ctf/crypto.md)；本頁談**實務系統**的密碼學誤用與 PQC 遷移。

現實世界的密碼破解幾乎不是「算法被破」，而是**用錯**：模式、隨機、填充、金鑰管理。

## 常見實作弱點 / Common misuse

| 弱點 | 說明 | 後果 |
|---|---|---|
| **ECB 模式** | 相同明文區塊→相同密文 | 洩漏結構（企鵝圖） |
| **Padding Oracle** | 伺服器對 padding 錯誤回不同反應 | 解密/竄改 CBC 密文 |
| **Nonce/IV 重用** | CTR/GCM 同 nonce 重用 | 金鑰流洩漏、GCM 可偽造 |
| **弱隨機** | 用非 CSPRNG、可預測種子 | 金鑰/token 可被預測 |
| **時序不一致** | 非常數時間比較 MAC/密碼 | 時序側通道還原 |
| **MAC 缺失/順序** | 加密不認證、MAC-then-encrypt | 竄改、padding oracle |
| **弱雜湊存密碼** | MD5/SHA1、無 salt | 彩虹表/離線爆破 |
| **TLS 設定** | 舊協定/弱套件、不驗憑證 | 降級、中間人 |

## 怎麼測 / How to test

| 目標 | 工具 |
|---|---|
| TLS 設定 | **testssl.sh**、sslyze、Qualys SSL Labs |
| Padding oracle | **PadBuster**、自寫 script |
| JWT/token | jwt_tool（見 [`web-advanced-auth.md`](web-advanced-auth.md)） |
| 密碼雜湊強度 | hashcat（驗證自家雜湊是否可快速爆） |

## 後量子遷移 / Post-Quantum（PQC）

量子電腦將破解 RSA/ECC（Shor 演算法）。NIST 已於 **2024-08** 定案三項標準，並於 **2026-10** 發布定案版遷移指引 NIST IR 8547，給出淘汰時程：

| 標準 | 演算法 | 用途 |
|---|---|---|
| **FIPS 203** | ML-KEM（原 Kyber） | 金鑰封裝（取代 RSA/ECDH 金鑰交換） |
| **FIPS 204** | ML-DSA（原 Dilithium） | 數位簽章（主選） |
| **FIPS 205** | SLH-DSA（原 SPHINCS+） | 無狀態雜湊簽章（備援） |

- **HNDL 風險**（Harvest Now, Decrypt Later）：現在被側錄的加密流量，未來量子可解——長期機密**現在就該**遷移。
- 實務走**混合模式**（傳統＋PQC 併用）過渡，TLS 1.3 已有混合金鑰交換（如 X25519MLKEM768）。
- 先做**密碼資產盤點（crypto inventory）**：哪裡用了 RSA/ECC、金鑰多長、資料保密年限。NIST IR 8547 給遷移框架。

## 防禦 / Defense

- 用高階函式庫（libsodium、Tink），別自刻；AEAD（AES-GCM/ChaCha20-Poly1305）預設認證加密。
- 密碼存 argon2id/bcrypt＋salt；隨機一律 CSPRNG。
- TLS 1.3、停用舊套件；規劃 PQC 混合遷移與密碼敏捷性（crypto-agility）。

## 深入 / Go deeper

- [NIST PQC 專案](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [NIST IR 8547（PQC 遷移指引）](https://csrc.nist.gov/pubs/ir/8547/final)
- [CryptoHack（實作弱點練習）](https://cryptohack.org/)
