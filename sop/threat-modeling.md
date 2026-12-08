# 威脅建模 / Threat Modeling

> 在寫 code 或打之前，先想「會怎麼被打」。用於設計審查、紅隊規劃、滲透報告的系統化思考。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

威脅建模＝有系統地找出「哪裡會被攻擊、影響多大、怎麼緩解」。回答四個問題（Shostack 四問）：**我們在做什麼？會出什麼錯？要怎麼辦？做得好不好？**

## 方法 / Methodologies

| 方法 | 適用 |
|---|---|
| **STRIDE** | 以元件分類威脅（最常用，見下表） |
| **PASTA** | 以攻擊者與業務風險為中心（較重） |
| **攻擊樹 Attack Tree** | 以目標展開攻擊路徑 |
| **MITRE ATT&CK** | 以真實對手 TTP 對照（偏營運） |

## STRIDE 速查

| 字母 | 威脅 | 對應安全性質 | 緩解方向 |
|---|---|---|---|
| **S** Spoofing 偽冒 | 假冒身分 | 認證 | MFA、憑證 |
| **T** Tampering 竄改 | 改資料/碼 | 完整性 | 簽章、雜湊、權限 |
| **R** Repudiation 否認 | 事後不認帳 | 不可否認 | 稽核日誌 |
| **I** Information Disclosure 洩漏 | 資料外洩 | 機密性 | 加密、存取控制 |
| **D** Denial of Service | 阻斷服務 | 可用性 | 限流、冗餘 |
| **E** Elevation of Privilege 提權 | 拿更高權限 | 授權 | 最小權限、完整中介 |

## SOP

```
1. 畫資料流圖 DFD：外部實體、處理程序、資料儲存、資料流，標出信任邊界
2. 逐元件套 STRIDE：每個流/儲存問六類威脅會不會發生
3. 評級排序：用風險＝可能性×影響（或 DREAD）排優先
4. 對策：每個高風險威脅配一個緩解，對應到需求/測試
5. 驗證：滲透/程式碼審查時回來對照這張清單（接 secure-coding.md）
```

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **OWASP Threat Dragon** | 畫 DFD＋STRIDE（開源） | [github](https://github.com/OWASP/threat-dragon) |
| **pytm** | 用 Python 程式碼描述威脅模型 | [github](https://github.com/izar/pytm) |
| **Microsoft TMT** | 微軟威脅建模工具 | [site](https://learn.microsoft.com/azure/security/develop/threat-modeling-tool) |

## 深入 / Go deeper

- [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling)
- Adam Shostack《Threat Modeling: Designing for Security》
