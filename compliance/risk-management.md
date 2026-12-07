# 風險管理 / Cyber Risk Management

> 資安的本質是管理風險，不是追求零風險。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。治理框架對照見 [`framework-crosswalk.md`](framework-crosswalk.md)。

風險管理＝有系統地辨識、評估、處理、監控風險，把有限資源放在最該放的地方。

## 流程 / Process（對應 NIST RMF / ISO 27005）

```
1. 建立脈絡：資產、業務目標、法規義務（見 taiwan-law.md）
2. 辨識風險：威脅 × 弱點 × 資產（配合威脅建模 ../sop/threat-modeling.md）
3. 分析/評估：可能性 × 衝擊 → 風險等級
4. 處理：四選一 → 降低(控制)／移轉(保險/外包)／規避(停做)／接受(簽核)
5. 監控與檢討：風險會變，定期重評
```

## 量化 vs 質化 / Quantify or not

| 方法 | 說明 |
|---|---|
| **質化** | 高/中/低矩陣，快但主觀 |
| **半量化** | 分數化（如 1-5），較可比 |
| **量化 FAIR** | 以金額與機率估年化損失（ALE），利於與管理層談預算 |

- **FAIR**（Factor Analysis of Information Risk）把「風險」拆成可估的因子（事件頻率 × 損失幅度），產出金額化結果。

## 核心概念 / Key terms

| 詞 | 意思 |
|---|---|
| 風險胃納 Risk appetite | 組織願承受的風險程度 |
| 殘餘風險 Residual risk | 控制後剩下的風險，需被接受並簽核 |
| 風險登錄 Risk register | 列管所有風險與處理狀態的清單 |
| 控制 Control | 降低風險的措施（對應 ISO Annex A / CIS Controls） |

## 框架 / Frameworks

| 框架 | 用途 |
|---|---|
| **NIST CSF 2.0** | 治理/識別/保護/偵測/回應/復原六功能（加了 Govern） |
| **NIST RMF（SP 800-37）** | 系統授權的風險管理流程 |
| **ISO/IEC 27005** | 資安風險管理方法 |
| **FAIR** | 量化風險 |

## 深入 / Go deeper

- [NIST CSF 2.0](https://www.nist.gov/cyberframework)
- [NIST SP 800-37 RMF](https://csrc.nist.gov/pubs/sp/800/37/r2/final)
- [FAIR Institute](https://www.fairinstitute.org/)
