# SOP：OT/ICS 安全評估 / OT Security Assessment

> **只在模擬器/自建實驗室執行主動測試；真實產線一律被動。** 工具見 [`../tools/ot-ics.md`](../tools/ot-ics.md)。

OT 評估與一般滲透測試最大的不同：**可用性與人身安全優先**，一個不當封包可能讓設備停機或造成實體危害。流程必須保守。

## 流程 / Workflow

```
1. 範圍與安全前提
   - 書面授權 + 工程/維運人員在場
   - 明確禁止：主動掃描產線、寫入控制器、重啟設備
2. 被動測繪（優先且常常是全部）
   - 鏡像/TAP 取流量 → Malcolm/Zeek 解析
   - 盤點資產、協定、通訊關係，畫出 Purdue 層級
3. 設定與架構審查（離線）
   - IT/OT 隔離、遠端存取、修補狀況、預設憑證、單向閘道
4. 主動測試（僅限模擬器/測試床）
   - 在 OpenPLC/Conpot 或離線備援上，才做 nmap ICS NSE、協定互動
5. 對應與報告
   - 對 MITRE ATT&CK for ICS；風險以「對流程/安全的影響」表達
   - 修補建議以不影響可用性為前提（分階段、維護窗）
```

## 安全守則 / Safety rules
- 真實產線：**不主動發包、不寫入、不壓力測試**。
- 任何主動動作先在離線測試床驗證。
- 全程與維運協調，保留緊急停止與回復計畫。

## 檢核清單 / Checklist
- [ ] 書面授權 + 維運在場 + 禁止事項白紙黑字
- [ ] 被動流量測繪完成、資產清單與 Purdue 層級圖
- [ ] 架構/設定/遠端存取審查
- [ ] 主動測試僅在模擬器執行並記錄
- [ ] 風險對應 ATT&CK for ICS、修補不影響可用性
- [ ] 報告含實體/安全影響評估

## 深入 / Go deeper
- [MITRE ATT&CK for ICS](https://attack.mitre.org/matrices/ics/)
- [NIST SP 800-82（ICS 安全指南）](https://csrc.nist.gov/pubs/sp/800/82/r3/final)
