# 隱私工程 / Privacy Engineering

> 把隱私當設計需求，不是事後補。做測試或開發碰到真實個資時尤其要用。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。法規見 [`taiwan-law.md`](taiwan-law.md)、[`intl-regulations.md`](intl-regulations.md)。

隱私工程＝用技術手段落實資料最小化、去識別化與當事人權利，降低「資料被濫用或外洩」的風險與法律責任。

## 去識別化 / De-identification

| 技術 | 說明 | 注意 |
|---|---|---|
| **假名化 Pseudonymization** | 以代號取代識別欄位，可還原（需保管對照表） | 仍屬個資（GDPR 觀點） |
| **匿名化 Anonymization** | 無法再還原到個人 | 真匿名才脫離個資規範，但很難保證 |
| **k-匿名 / l-多樣 / t-接近** | 讓每筆至少與 k-1 筆無法區分 | 防重識別 |
| **差分隱私 Differential Privacy** | 加校準雜訊，數學上界定洩漏 | 分析/統計釋出的現代標準 |
| **資料遮罩 Masking / Tokenization** | 遮蔽或換 token（如信用卡） | 常見於測試資料 |

> **重識別風險**：去掉姓名不等於匿名。郵遞區號＋生日＋性別常就能重識別。評估要看**準識別欄位組合**。

## 隱私設計原則 / Privacy by Design

- 資料最小化：只收必要欄位，設保存期限自動刪除。
- 預設隱私：預設最保護的設定。
- 目的限制：拿來做 A 的資料不挪去做 B。
- 透明與當事人權利：可查、可改、可刪、可攜。

## 隱私衝擊評估 / PIA / DPIA

```
高風險個資處理前做 DPIA：
1. 描述處理：收什麼、為何、流向誰、存多久
2. 必要性與比例：這些資料真的都需要嗎
3. 風險：對當事人的風險（外洩/歧視/再識別）
4. 緩解：最小化、去識別、存取控制、保存限制
5. 簽核與覆核：殘餘風險由負責人接受
```

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Microsoft Presidio** | 偵測/去識別 PII | [github](https://github.com/microsoft/presidio) |
| **ARX** | 去識別化與重識別風險分析 | [arx.deidentifier.org](https://arx.deidentifier.org/) |
| **OpenDP / diffprivlib** | 差分隱私 | [opendp.org](https://opendp.org/) |

## 深入 / Go deeper

- [NIST Privacy Framework](https://www.nist.gov/privacy-framework)
- [NIST SP 800-188（去識別化）](https://csrc.nist.gov/pubs/sp/800/188/final)
