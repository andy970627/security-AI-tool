# SOAR / 自動化回應 / Security Orchestration, Automation & Response

> 防禦導向：把重複的回應動作自動化，讓分析師專注判斷。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

SOAR＝用 **playbook**（劇本）把跨工具的回應步驟串成自動或半自動流程，縮短 MTTR（平均回應時間）、減少人為漏步。

## 自動化什麼 / What to automate

| 場景 | 自動步驟 | 人工關卡 |
|---|---|---|
| 釣魚通報 | 取信、取 IOC、查情資、搜同批收件者 | 是否全域封鎖/下架由人核 |
| 惡意登入 | 標記 session、查裝置/地理、拉近期活動 | 停用帳號前人核 |
| 惡意程式告警 | EDR 隔離主機、採 triage、查 IOC 擴散 | 重建/還原由人核 |
| IOC 擴充 | 新 IOC 自動進情資平台並下發偵測 | — |

> **原則**：破壞性或不可逆動作（停帳號、隔離、封鎖網段）預設設**人工確認關卡**，只讓蒐集/查詢/標記全自動。

## 設計 playbook

```
觸發（SIEM 告警/郵件通報）
 → 自動 enrich（情資、資產、使用者、歷史）
 → 判斷分支（嚴重度/信度）
 → 自動處置（低風險）或 建案+通知分析師（高風險）
 → 記錄每步到案件，供事後檢討
```

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **TheHive + Cortex** | 開源案件管理＋自動分析器 | [github](https://github.com/TheHive-Project/TheHive) |
| **Shuffle** | 開源 SOAR 工作流 | [github](https://github.com/Shuffle/Shuffle) |
| **n8n** | 泛用自動化（可做輕量 SOAR） | [github](https://github.com/n8n-io/n8n) |
| **Tines / Splunk SOAR** | 商用 SOAR | [tines](https://www.tines.com/) |

## 深入 / Go deeper

- [TheHive Project](https://thehive-project.org/)
- [Atomic Red Team（測 playbook 觸發）](https://github.com/redcanaryco/atomic-red-team)
