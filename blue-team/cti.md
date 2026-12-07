# 威脅情資 / Cyber Threat Intelligence (CTI)

> 防禦導向：把「誰可能打我、用什麼手法」變成可行動的偵測與決策。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

CTI＝有系統地蒐集、分析、分享對手資訊，讓防禦有的放矢。好的情資回答「該優先防哪些 TTP」。

## 三個層次 / Levels

| 層次 | 回答什麼 | 受眾 |
|---|---|---|
| **戰略 Strategic** | 誰可能針對我產業、動機為何 | 管理層 |
| **戰術 Tactical** | 對手用哪些 TTP（技術/手法） | 偵測工程、紅隊 |
| **操作/技術 Operational** | 具體 IOC（IP/hash/domain） | SOC、自動封鎖 |

## 核心模型 / Models

| 模型 | 用途 |
|---|---|
| **鑽石模型 Diamond Model** | 對手-能力-基礎設施-受害者四角做歸因 |
| **Kill Chain**（Lockheed Martin） | 攻擊七階段，對應防禦介入點 |
| **MITRE ATT&CK** | TTP 的通用語彙，情資與偵測的共同底 |
| **Pyramid of Pain** | IOC 越往上（TTP）讓對手越痛、越難換 |

## 情資生命週期 / Intelligence cycle

```
規劃需求 → 蒐集 → 處理 → 分析 → 傳遞 → 回饋
蒐集來源：開源 feed、商業情資、ISAC/產業分享、自家事件的 IOC
```

## 格式與工具 / Standards & tools

| 項目 | 說明 | 連結 |
|---|---|---|
| **STIX / TAXII** | 情資表達與傳輸的標準格式/協定 | [oasis](https://oasis-open.github.io/cti-documentation/) |
| **MISP** | 開源情資平台（共享、關聯、匯出偵測） | [misp-project.org](https://www.misp-project.org/) |
| **OpenCTI** | 知識庫式情資平台（接 ATT&CK/STIX） | [github](https://github.com/OpenCTI-Platform/opencti) |
| **MITRE ATT&CK Navigator** | TTP 覆蓋/缺口可視化 | [github](https://github.com/mitre-attack/attack-navigator) |

## SOP（把情資變偵測）

```
1. 定需求：我最該擔心哪類對手（依產業/資產）
2. 蒐集：接開源 feed + ISAC + 自家事件 IOC 進 MISP
3. 分析：用 ATT&CK 對應對手 TTP，標出自己偵測缺口
4. 行動：IOC → 自動封鎖/告警；TTP → 寫 Sigma 規則（見 threat-hunting.md）
5. 回饋：命中與誤報回頭修正情資品質
```

## 深入 / Go deeper

- [MITRE ATT&CK](https://attack.mitre.org/)
- [Pyramid of Pain](https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html)
