# 勒索軟體復原與備援 / Ransomware Recovery, Backup & BCP/DR

> 防禦導向：假設最壞——資料被加密、系統被癱。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。事件處置流程見 [`../sop/dfir-sop.md`](../sop/dfir-sop.md)。

勒索事件考驗的是**能不能快速且乾淨地復原**。核心是可信備份＋演練過的復原計畫，不是付贖金。

## 備份策略 / Backup（3-2-1-1-0）

| 規則 | 意思 |
|---|---|
| **3** 份 | 至少三份資料 |
| **2** 種媒介 | 存在兩種不同媒介 |
| **1** 份異地 | 一份離線/異地 |
| **1** 份不可變 | 一份 **immutable / air-gapped**（勒索改不掉） |
| **0** 錯誤 | 定期**還原測試**，確認可用 |

> 現代勒索會先找並刪除備份、停用 VSS。因此**不可變備份**與**異地離線**是關鍵，備份系統的憑證要與生產隔離。

## 勒索事件復原流程 / Recovery flow

```
1. 遏制：隔離受影響網段，停擴散（走 dfir-sop.md）
2. 評估範圍：哪些系統/資料被加密，入侵點與停留時間
3. 保全證據：映像與日誌（供調查/通報/保險）
4. 乾淨重建：從已知乾淨、未被竄改的備份還原；重灌而非就地清
5. 重設憑證：全域密碼、AD krbtgt×2、服務帳號金鑰
6. 分階段復機：先核心、加強監控後再擴大，確認無殘留持久化
7. 通報：依法規時限通報（見 ../compliance/，台灣資安法/個資法）
```

> **別急著付贖**：不保證能解、可能觸法（制裁名單）、且標記你為可付費目標。先評估備份可用性與法規義務。

## BCP/DR 概念 / Business continuity

| 指標 | 意思 |
|---|---|
| **RTO** | 可容忍的中斷時間（多久要復機） |
| **RPO** | 可容忍的資料遺失量（回到多久前） |
| **BIA** | 業務衝擊分析，決定優先復原順序 |
| **演練** | 桌面演練＋實際還原測試，別只寫在紙上 |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Velociraptor** | 事件範圍界定與獵捕 | [github](https://github.com/Velocidex/velociraptor) |
| **No More Ransom** | 免費解密工具集（部分家族） | [nomoreransom.org](https://www.nomoreransom.org/) |
| 不可變備份 | 物件鎖（S3 Object Lock）、離線磁帶 | — |

## 深入 / Go deeper

- [CISA #StopRansomware Guide](https://www.cisa.gov/stopransomware)
- [NIST SP 800-34（應變計畫）](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)
