# SOP：滲透測試報告範本 / Pentest Report Template

> 報告是滲透測試的交付物，技術再強寫不清楚也沒價值。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。方法論見 [`pentest-methodology.md`](pentest-methodology.md)。

一份好報告讓**管理層看懂風險、工程師能照著修**。用 **CVSS v4.0** 評級，附可重現步驟與明確修補。

## 結構 / Structure

```
1. 執行摘要（給管理層，一頁）
   - 整體風險態勢、最關鍵的 3-5 項、商業影響、總體建議
2. 範圍與方法（Scope & Methodology）
   - 授權範圍、時間、測試方法（PTES/OWASP）、限制
3. 發現清單（Findings）— 每項一格式（見下）
4. 風險總表 — 依嚴重度排序，對應修補優先
5. 附錄 — 工具、原始輸出、重現細節、參考
```

## 單項發現格式 / Per-finding

```
標題：<一句話講清楚漏洞>
嚴重度：Critical / High / Medium / Low（CVSS v4.0 分數＋向量）
影響：攻擊者能做什麼、對業務的後果
重現步驟：精確、可照做、含最小 PoC（去敏感化）
證據：截圖/請求回應（遮蔽真實個資）
修補建議：具體可行，附驗證方式
參考：CWE、OWASP、廠商公告
```

## 評級 / Rating（CVSS v4.0）

- 用 **CVSS v4.0**（現行版）算基礎分數並附向量字串，讓分數可被檢驗。
- 分數之外，加**情境調整**：這個漏洞在**本環境**的真實可達性與影響（純 CVSS 常高估或低估）。
- 嚴重度決定修補優先序，寫進風險總表。

## 寫作原則 / Principles

- 對象分層：摘要給管理層（商業語言），發現給工程師（技術細節）。
- 可行動：每個發現都要有「怎麼修」與「怎麼驗」。
- 中立客觀：陳述事實與風險，不嚇唬、不淡化。
- 保密：報告本身是機密，含敏感資料要加密傳遞與保存期限。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **SysReptor** | 開源滲透報告平台 | [github](https://github.com/Syslifters/sysreptor) |
| **CVSS v4.0 計算器** | 評級 | [first.org](https://www.first.org/cvss/calculator/4.0) |
| **Dradis** | 報告協作 | [dradisframework.com](https://dradisframework.com/) |

## 深入 / Go deeper

- [CVSS v4.0 規範](https://www.first.org/cvss/v4-0/)
- [PTES 報告指引](http://www.pentest-standard.org/)
