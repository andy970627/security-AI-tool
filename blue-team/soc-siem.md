# SOC 營運與 SIEM / 偵測工程 / SOC, SIEM & Detection Engineering

> 防禦導向：集中日誌、寫偵測、分流告警的日常營運。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。偵測規則與獵捕見 [`threat-hunting.md`](threat-hunting.md)。

SOC（Security Operations Center，資安維運中心）的核心引擎是 **SIEM**（Security Information and Event Management，把各處日誌集中、關聯、告警）。做得好不好看**偵測工程**與**分流品質**。

## 日誌來源 / What to collect

| 來源 | 看什麼 |
|---|---|
| 端點 | Sysmon（行程/網路/登錄）、EDR 遙測 |
| 身分 | AD/Entra 登入、權限變更、Kerberos |
| 網路 | Zeek、防火牆、Proxy、DNS |
| 雲端 | CloudTrail、Azure Activity、GCP Audit |
| 應用 | Web/DB/郵件稽核日誌 |

## 偵測工程 / Detection engineering

```
ATT&CK 技術 → 可觀測的日誌/行為 → 偵測規則 → 測試(Atomic Red Team) → 調校誤報
規則格式：Sigma（通用，可轉各 SIEM 查詢語言）
```

- **金字塔思維**：優先寫 TTP 層偵測（對手難換），IOC 層當輔助。
- **可測試**：用 **Atomic Red Team** 安全地觸發技術，驗證規則會不會亮。
- **可維運**：每條規則要有說明、嚴重度、處置指引（runbook）。

## 分流 / Triage

```
1. 告警進來 → 去重、聚合（同一事件多條）
2. 判真偽：對照基線、使用者行為、已知白名單
3. 定範圍：涉及哪些主機/帳號/資料
4. 升級或關閉：真事件 → 走 IR（sop/dfir-sop.md）；誤報 → 回頭調規則
```

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Wazuh** | 開源 SIEM+EDR | [wazuh.com](https://wazuh.com/) |
| **Elastic / OpenSearch** | 日誌儲存與查詢 | [elastic](https://www.elastic.co/security) |
| **Sigma** | 通用偵測規則 | [github](https://github.com/SigmaHQ/sigma) |
| **Atomic Red Team** | 安全地測試偵測 | [github](https://github.com/redcanaryco/atomic-red-team) |
| **Sysmon**（含 modular config） | Windows 深度遙測 | [SwiftOnSecurity config](https://github.com/SwiftOnSecurity/sysmon-config) |

## 深入 / Go deeper

- [MITRE ATT&CK](https://attack.mitre.org/)
- [Sigma HQ](https://github.com/SigmaHQ/sigma)
