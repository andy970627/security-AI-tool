# AV / EDR 規避（概念與偵測）/ AV/EDR Evasion — Concepts & Detection

> **本頁只給原理與偵測，不提供可直接用的繞過配方。** 目的是讓紅隊理解防線、讓藍隊知道怎麼抓。僅限授權演練。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

了解規避是為了**評估偵測成熟度**（紫隊對帳）與**強化偵測**，不是教人躲避究責或做惡意用途。本庫不收武器化繞過程式碼。

## EDR 怎麼看你 / How EDR detects

| 遙測來源 | 看什麼 |
|---|---|
| **使用者態 hook** | 攔截敏感 API 呼叫 |
| **核心回呼 / ETW** | 行程/執行緒/映像載入、網路 |
| **AMSI** | 記憶體中腳本/payload 掃描 |
| **行為關聯** | 一連串動作的可疑模式（非單一事件） |

## 規避「類別」（概念層）/ Evasion categories (concept-level)

| 類別 | 概念 | 偵測著力點 |
|---|---|---|
| 無檔案/記憶體內執行 | 不落地檔案 | 記憶體掃描、可疑記憶體權限（RWX） |
| 遙測致盲 | 嘗試關 ETW/AMSI/卸 hook | 遙測中斷本身就是強告警 |
| LOLBins | 用系統合法工具 | 異常的 parent-child、參數模式 |
| 混淆/封裝 | 改變靜態特徵 | 偏重行為而非特徵碼 |
| 時機/環境感知 | 偵測沙箱/延遲執行 | 環境指紋存取、長睡眠 |

> 重點：成熟 EDR 靠**行為與遙測完整性**，不只特徵碼。規避最常見的破綻是「動了遙測」或「行為鏈太典型」。

## 藍隊偵測建議 / Detection (actionable)

- 監控 **ETW/AMSI 被停用或 provider 被移除**——這類「致盲」行為設高優先告警。
- 抓**異常 parent-child**（office→powershell、LOLBins 異常用法）。
- 記憶體掃描找 RWX、反射載入痕跡。
- 行為關聯（ATT&CK）勝過單一 IOC；用 Atomic Red Team 驗證規則涵蓋。

## 紫隊用法 / Purple-team usage

把這些「類別」當 ATT&CK 技術清單，在授權下安全觸發（Atomic Red Team），逐條對帳 SOC 有沒有亮、亮得夠不夠快，產出偵測缺口（見 [`../enterprise/attack-testing.md`](../enterprise/attack-testing.md) 與紫隊角色）。

## 深入 / Go deeper

- [MITRE ATT&CK – Defense Evasion](https://attack.mitre.org/tactics/TA0005/)
- [Red Canary – Atomic Red Team](https://github.com/redcanaryco/atomic-red-team)
