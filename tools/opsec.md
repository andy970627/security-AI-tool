# OPSEC 與溯源 / Operational Security & Attribution

> **防禦與研究導向。** 了解「行為如何被關聯、如何被溯源」是為了：(1) 授權演練時評估自己的匿蹤是否足夠；(2) 當防守方/調查方時，知道怎麼歸因對手。匿名工具見 [`anonymity.md`](anonymity.md)。合法前提見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

OPSEC（Operations Security，作業安全）＝系統化地找出「我的行動會洩漏哪些可被對手利用的線索」，再逐一消除。單靠一個 Tor 或 VPN 不等於匿名；關聯分析往往從**行為、時間、金流、重用**下手，不是從 IP。

## 洩漏來源 / Where you leak

| 面向 | 洩漏點 | 對策（授權演練/自保） |
|---|---|---|
| 網路 | 真實 IP、DNS 洩漏、WebRTC、IPv6 繞過 | 全程走代理、關 WebRTC、確認 DNS 走 Tor |
| 瀏覽器 | 指紋（canvas/字型/UA）、cookie、登入態 | 專用 VM/容器、不在匿名會話登入實名帳號 |
| 時間 | 活動時段暴露時區、作息 | 錯開時段、自動化排程 |
| 語言 | 用字、拼寫習慣、鍵盤布局 | 文體一致性會被 stylometry 關聯 |
| 金流 | 加密貨幣鏈上可追蹤 | 鏈分析（Chainalysis 類）可去匿名化 |
| 重用 | 重複的帳號名、PGP 金鑰、SSH 指紋、基礎設施 | 身分隔離，不跨情境重用任何識別碼 |

## 關聯與溯源怎麼做 / How attribution works（防守方視角）

- **重用關聯**：同一 username、email 命名、密碼、PGP key、SSH host key、工具指紋出現在多處 → 串成同一行為者。
- **基礎設施關聯**：憑證重用、favicon hash、JARM/JA3(S)、C2 預設設定 → Shodan/Censys 反查同源主機。
- **時間關聯**：commit 時間、上線時段 → 推時區與作息。
- **鏈上關聯**：加密貨幣位址聚類、交易所 KYC 落地點。
- **鑽石模型 / Diamond Model**：把對手、能力、基礎設施、受害者四角連起來做歸因（CTI 常用，見藍隊）。

## 自我曝險盤點 / Self-exposure audit（實驗室/自保）

```
1. 對自己做一次 OSINT（見 osint.md）：username、email、外洩、GitHub
2. 查瀏覽器指紋唯一性：coveryourtracks.eff.org（EFF）
3. 檢查匿名鏈：dnsleaktest.com、browserleaks.com（確認 WebRTC/IPv6 無洩漏）
4. 列出跨平台重用的識別碼，逐一隔離
```

## 注意 / Notes

- 匿名有合法用途（記者、研究、自保），本頁用於**理解威脅與自保**，不是教人逃避究責；對外主動行為一律需授權。
- 真實匿名極難維持，單點失誤即破功；研究對手溯源比追求完美匿名更實用。

## 深入 / Go deeper

- [EFF Surveillance Self-Defense](https://ssd.eff.org/)
- [Diamond Model of Intrusion Analysis](https://www.activeresponse.org/wp-content/uploads/2013/07/diamond.pdf)
