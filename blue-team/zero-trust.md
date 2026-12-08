# 網路架構與零信任 / Network Architecture & Zero Trust

> 防禦導向：從「城牆內都可信」轉到「永不信任、持續驗證」。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

傳統邊界防禦一旦被突破，內網橫向暢通。**零信任（Zero Trust）**假設網路已被滲透，每次存取都要驗證身分、裝置與情境，並最小化權限。標準基礎為 **NIST SP 800-207**。

## 零信任原則 / Principles（NIST 800-207）

| 原則 | 意思 |
|---|---|
| 每次存取都驗證 | 不因「在內網」就放行 |
| 最小權限＋逐會話 | 只給本次所需，動態決定 |
| 依情境決策 | 身分＋裝置狀態＋風險動態判斷（PDP/PEP） |
| 全程監控 | 假設已被入侵，持續觀測與重新評估 |
| 微分段 | 把網路切小，限制橫向移動 |

## 架構要素 / Building blocks

- **PEP/PDP**：策略執行點（擋/放）與策略決策點（判斷）。
- **身分為核心**：見 [`iam-defense.md`](iam-defense.md)。
- **裝置信任**：合規檢查、憑證、EDR 狀態。
- **微分段**：主機/工作負載層級的細粒度隔離（取代大網段）。
- **加密與可視**：東西向流量也加密並記錄。

## SOP（分階段導入）

```
1. 盤點：誰（身分）用什麼裝置存取哪些資產（資料流/依賴）
2. 先保護皇冠珠寶：最敏感資產先包微分段＋強驗證
3. 身分打底：SSO＋防釣魚 MFA＋條件式存取（iam-defense.md）
4. 分段推進：從扁平網路逐步切細，限制橫向（lateral-movement 的對策）
5. 持續評估：監控＋依風險動態調整，對照 CISA ZT 成熟度模型
```

## 工具/參考 / Tools

| 項目 | 說明 | 連結 |
|---|---|---|
| **NIST SP 800-207** | 零信任架構標準 | [pub](https://csrc.nist.gov/pubs/sp/800/207/final) |
| **CISA ZTMM** | 零信任成熟度模型 | [cisa](https://www.cisa.gov/zero-trust-maturity-model) |
| 微分段/SDP | Tailscale、商用 ZTNA | — |

## 深入 / Go deeper

- [NIST SP 800-207 Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)
