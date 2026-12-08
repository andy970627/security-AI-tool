# 欺敵與蜜罐 / Deception & Honeypots

> 防禦導向：擺誘餌，讓攻擊者一碰就現形。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

欺敵技術用假資產/假憑證當**高信度告警**：正常使用者不會碰它們，一有互動幾乎就是攻擊或內部威脅。誤報極低，是偵測的好補強。

## 類型 / Types

| 類型 | 說明 |
|---|---|
| **蜜罐 Honeypot** | 假服務/主機，誘攻擊者互動並記錄手法 |
| **蜜網 Honeynet** | 一整個假網段 |
| **蜜標 Honeytoken** | 假憑證/假 API key/假檔案，被用即告警 |
| **誘餌帳號/檔案** | AD 裡的假管理員帳號、假共享文件 |
| **Canary** | 放在真環境的觸發器（開檔/查詢即通報） |

## 放哪最有效 / Where to place

- AD 裡放**誘餌特權帳號**：攻擊者用 BloodHound 掃到就會試 → 一試即現形。
- 檔案伺服器放 `passwords.xlsx` 類誘餌（honeytoken）。
- 雲端放假 access key，任何使用立即告警（對手常先驗金鑰）。
- DMZ 放假服務觀察掃描/利用手法（情資）。

## 原則 / Principles

- 欺敵是**偵測補強**，不取代基本防線。
- 擺放要像真的但與真資產隔離，避免成跳板。
- 每個誘餌都要接告警管道，否則白擺。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **OpenCanary** | 輕量蜜罐/canary | [github](https://github.com/thinkst/opencanary) |
| **Canarytokens** | 免費 honeytoken 產生器 | [canarytokens.org](https://canarytokens.org/) |
| **T-Pot** | 多蜜罐整合平台 | [github](https://github.com/telekom-security/tpotce) |
| **DCEPT / 誘餌帳號** | AD 誘餌 | — |

## 深入 / Go deeper

- [MITRE Engage（對手交戰/欺敵框架）](https://engage.mitre.org/)
- [Thinkst Canary 概念](https://canary.tools/)
