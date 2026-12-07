# 標準作業流程 / SOPs

SOP（Standard Operating Procedure）= 遇到某類情境時「**先做什麼、再做什麼**」的固定流程。工具會變，流程不太變；先想流程，再挑工具。

| SOP | 檔案 | 用在 |
|---|---|---|
| 滲透測試方法論 | [`pentest-methodology.md`](pentest-methodology.md) | 一次完整的授權滲透測試 |
| Web 攻擊方法 | [`web-attack-sop.md`](web-attack-sop.md) | 測一個 Web 應用 |
| 逆向工程 SOP | [`reverse-engineering-sop.md`](reverse-engineering-sop.md) | 拿到一個 binary 要逆向 |
| 攔封包 SOP | [`packet-capture-sop.md`](packet-capture-sop.md) | 要抓/分析網路流量 |
| CTF 解題流程 | [`ctf-playbook.md`](ctf-playbook.md) | 比賽當下的節奏與賽後整理 |

## ⚠️ 共同前提 / Gate

除了 CTF 靶機與自建實驗室，任何**對外主動行為**（掃描、連線、測試、抓他人流量）前，先確認：

1. 目標**是你自己的**，或你**有書面授權**（範圍、時間、方式都寫清楚）。
2. 動作在授權範圍內，沒有超出。
3. 發現真實漏洞走**負責任揭露**（[`../compliance/responsible-disclosure.md`](../compliance/responsible-disclosure.md)），不擴大測試。

沒過這關就不要做。詳見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。
