# 標準作業流程 / SOPs

SOP（Standard Operating Procedure）= 遇到某類情境時「**先做什麼、再做什麼**」的固定流程。工具會變，流程不太變；先想流程，再挑工具。

> 🧭 不知道該走哪條？先看頂層決策樹 [`../SECURITY-PLAYBOOK.md`](../SECURITY-PLAYBOOK.md)。

| SOP | 檔案 | 用在 |
|---|---|---|
| 滲透測試方法論 | [`pentest-methodology.md`](pentest-methodology.md) | 一次完整的授權滲透測試 |
| Web 攻擊方法 | [`web-attack-sop.md`](web-attack-sop.md) | 測一個 Web 應用 |
| 逆向工程 SOP | [`reverse-engineering-sop.md`](reverse-engineering-sop.md) | 拿到一個 binary 要逆向 |
| 從逆向找漏洞 | [`vuln-discovery-from-re-sop.md`](vuln-discovery-from-re-sop.md) | 對 app/binary 找可分析的漏洞點（capstone） |
| Android App 逆向 | [`android-re-sop.md`](android-re-sop.md) | 逆一個 APK |
| iOS App 逆向 | [`ios-re-sop.md`](ios-re-sop.md) | 逆一個 iOS App |
| 韌體逆向 | [`firmware-re-sop.md`](firmware-re-sop.md) | 逆路由器/IoT 韌體 |
| 程式分析技術 | [`program-analysis-techniques.md`](program-analysis-techniques.md) | 污點/符號執行/fuzzing/diffing/LLM 怎麼選 |
| 攔封包 SOP | [`packet-capture-sop.md`](packet-capture-sop.md) | 要抓/分析網路流量 |
| CTF 解題流程 | [`ctf-playbook.md`](ctf-playbook.md) | 比賽當下的節奏與賽後整理 |
| 競賽解題 SOP（完整） | [`competition-solving-sop.md`](competition-solving-sop.md) | 一場 CTF 從賽前準備→分題→各類別打法→卡關判斷→分工→覆盤 |
| 事件回應 IR | [`dfir-sop.md`](dfir-sop.md) | 被駭後的查證與善後（NIST 800-61 r3） |
| 惡意程式分析 | [`malware-analysis-sop.md`](malware-analysis-sop.md) | 拿到可疑樣本的分析流程 |
| OT/ICS 評估 | [`ot-ics-sop.md`](ot-ics-sop.md) | 工控系統的保守評估流程 |
| 被動偵查 OSINT | [`osint-sop.md`](osint-sop.md) | 只用公開資訊的偵查 |
| 威脅建模 | [`threat-modeling.md`](threat-modeling.md) | 設計/規劃前系統化找威脅（STRIDE） |
| 延伸數位鑑識 | [`forensics-extended.md`](forensics-extended.md) | 雲端/行動/網路鑑識與證據保全 |
| 滲透報告範本 | [`report-template.md`](report-template.md) | 交付報告結構＋CVSS v4.0 評級 |

## ⚠️ 共同前提 / Gate

除了 CTF 靶機與自建實驗室，任何**對外主動行為**（掃描、連線、測試、抓他人流量）前，先確認：

1. 目標**是你自己的**，或你**有書面授權**（範圍、時間、方式都寫清楚）。
2. 動作在授權範圍內，沒有超出。
3. 發現真實漏洞走**負責任揭露**（[`../compliance/responsible-disclosure.md`](../compliance/responsible-disclosure.md)），不擴大測試。

沒過這關就不要做。詳見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。
