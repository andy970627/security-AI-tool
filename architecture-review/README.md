# 🏛️ 架構審查專修 track / Architecture Review Track

> **用途**：訂出「底層架構與寫法該怎麼寫才合理」的規範，再把它變成一套**可操作的審查清單＋評分表**，拿來**判讀任一專案的架構是否合理**（偏**安全架構審查** security architecture review：從設計層面找出會長期埋雷的結構問題，而不是逐行找 bug）。
>
> 這條 track 跟 [`../network-track/`](../network-track/) 平行、各自獨立：網路 track 往「拆解封包/協定」鑽，這條往「判斷一個系統的架構合不合理」鑽，適用對象不限網路——Web/API、後端服務、資料管線、IoT、CLI 工具都能套。
>
> ⚠️ **審查對象限你自有或獲授權評估的專案**。對外部系統做主動測試仍受 [`../compliance/taiwan-law.md`](../compliance/taiwan-law.md) 規範；本 track 做的是**設計/原始碼層級的合理性判讀**，不是對線上系統的攻擊。

## 它回答什麼問題

- 這個專案的分層、邊界、資料流設計合理嗎？哪裡是結構性風險？
- 「底層寫法」（錯誤處理、機密管理、相依、日誌、併發/資源）有沒有踩長期會爆的坑？
- 給一個分數與紅黃綠判定，說清楚**為什麼合理/不合理**、該先補哪裡。

## 和既有頁面的關係（不重做）

本庫 appsec/ 已有各別主題的**做法**頁；這條 track 不重抄，而是把它們**收斂成一套可判讀的準則與評分法**，需要細節時指回去：

| 主題 | 既有做法頁（地基） |
|---|---|
| 安全寫法 | [`../appsec/secure-coding.md`](../appsec/secure-coding.md) |
| DevSecOps / CI 安全 | [`../appsec/devsecops.md`](../appsec/devsecops.md) |
| 相依與供應鏈 | [`../appsec/supply-chain.md`](../appsec/supply-chain.md) |
| API 設計安全 | [`../appsec/api-security.md`](../appsec/api-security.md) |
| 密碼學誤用 | [`../appsec/crypto-weaknesses.md`](../appsec/crypto-weaknesses.md) |
| 威脅建模（先建模後動手） | [`../sop/threat-modeling.md`](../sop/threat-modeling.md) |
| 零信任/身分邊界 | [`../blue-team/zero-trust.md`](../blue-team/zero-trust.md)、[`../blue-team/iam-defense.md`](../blue-team/iam-defense.md) |

## 這條 track 的內容

| 檔案 | 內容 |
|---|---|
| [`01-principles.md`](01-principles.md) | **底層架構與寫法規範**：八個領域「該怎麼寫才合理」的準則，各附 ✅ 合理訊號 / ❌ 反模式，能認出結構性風險 |
| [`02-review-checklist.md`](02-review-checklist.md) | **可操作審查清單＋評分表**：每領域的具體檢查項、紅黃綠 0/1/2 評分錨點、總分與判定帶、關鍵領域否決規則，附一個走查範例 |

## 怎麼用 / How to use

```
1. 界定範圍：審哪個專案、哪個版本、哪些元件（畫一張元件/資料流圖）
2. 先建模：用 sop/threat-modeling.md 的 STRIDE 列出資產與信任邊界
3. 逐領域對 01-principles.md 看「合理訊號 vs 反模式」
4. 用 02-review-checklist.md 的清單打 0/1/2，算總分、套判定帶
5. 產出：分數＋紅黃綠＋「為什麼」＋優先修補順序（高風險先）
```

## 對照的外部框架 / Frameworks

準則與評分對齊這些公開框架（版本以官網最新為準）：

- **OWASP ASVS**（應用程式安全驗證標準）— 分級的驗證需求清單：[owasp.org/ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- **OWASP SAMM**（軟體保證成熟度模型）— 評估軟體安全實務成熟度：[owaspsamm.org](https://owaspsamm.org/)
- **NIST SSDF（SP 800-218）**（安全軟體開發框架）：[csrc.nist.gov SSDF](https://csrc.nist.gov/projects/ssdf)
- **NIST SP 800-160 Vol.1**（系統安全工程）：[csrc.nist.gov 800-160](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final)
- **CyBOK v1.1** — Secure Software Lifecycle、Software Security 等知識域：[cybok.org](https://www.cybok.org/)
- **SABSA**（企業安全架構方法論）、**STRIDE**（威脅分類，見 sop/threat-modeling.md）

> 這些是對照依據，不是要你整套照搬；評分表把它們濃縮成能在一次審查內跑完的最小集合。
