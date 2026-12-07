# 治理框架對照 / Framework Crosswalk

> 不同框架常問同一件事，只是用語不同。一張對照表避免重工。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

企業常被要求同時符合多套框架。核心控制其實高度重疊，建議**以一套為主幹，其餘做對照**。

## 主要框架 / The main ones

| 框架 | 性質 | 強項 |
|---|---|---|
| **NIST CSF 2.0** | 治理框架（六功能） | 溝通與治理，與管理層對話 |
| **ISO/IEC 27001:2022** | 可認證的 ISMS | 國際認證、Annex A 93 控制 |
| **CIS Controls v8.1** | 可操作的控制清單 | 具體、可優先排序（IG1/2/3） |
| **NIST SP 800-53** | 詳細控制目錄 | 美國聯邦、最細緻 |
| **台灣資安法 / CNS 27001** | 法定要求 | 受規管對象的合規底線 |

## 概念對照 / Conceptual mapping

| 主題 | CSF 2.0 | ISO 27001:2022 | CIS v8.1 |
|---|---|---|---|
| 治理/政策 | Govern | A.5 組織控制 | CIS 14/17 |
| 資產盤點 | Identify | A.5.9 資產 | CIS 1,2 |
| 存取控制 | Protect | A.5.15-18、A.8 | CIS 5,6 |
| 資料保護 | Protect | A.8.10-12 | CIS 3 |
| 偵測/日誌 | Detect | A.8.15-16 | CIS 8,13 |
| 事件回應 | Respond | A.5.24-28 | CIS 17 |
| 復原/韌性 | Recover | A.5.29-30 | CIS 11 |

> 這是**概念層**對照，幫你理解重疊；正式稽核請用官方發布的 mapping 文件（NIST/ISO/CIS 都有出）。

## 怎麼用 / Takeaways

```
1. 選主幹：對外溝通用 CSF 2.0；要認證用 ISO 27001；要落地優先用 CIS
2. 一次控制、多框架交帳：把控制對到各框架欄位，避免重複稽核
3. 法規墊底：台灣資安法/個資法是最低線（見 taiwan-law.md）
```

## 深入 / Go deeper

- [NIST CSF 2.0 Informative References（官方對照）](https://www.nist.gov/cyberframework)
- [CIS Controls Navigator](https://www.cisecurity.org/controls/cis-controls-navigator)
