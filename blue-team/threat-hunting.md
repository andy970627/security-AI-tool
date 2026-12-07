# 威脅獵捕與偵測工程 / Threat Hunting & Detection Engineering

> 防禦性內容。模擬攻擊（Atomic Red Team 等）只在自建實驗室執行，部分測試具破壞性。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

把 ATT&CK 知識變成能運作的偵測規則。術語：**威脅獵捕**（threat hunting，主動假設攻擊存在、去資料裡找證據）、**偵測工程**（detection engineering，把攻擊技術寫成可運作的告警規則）、**telemetry**（遙測，端點與網路產生的日誌/事件）。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Sigma + pySigma/sigma-cli** | 通用偵測規則語言與轉換器 | [github](https://github.com/SigmaHQ/sigma) · [site](https://sigmahq.io/) |
| **Atomic Red Team** | 對照 ATT&CK 的單技術點測試 | [github](https://github.com/redcanaryco/atomic-red-team) |
| **MITRE Caldera** | 自動化多階段對手模擬 | [github](https://github.com/mitre/caldera) |
| **Elastic detection-rules** | Elastic 官方偵測規則庫 | [github](https://github.com/elastic/detection-rules) |
| **Splunk Security Content (ESCU)** | Splunk 偵測內容庫 | [github](https://github.com/splunk/security_content) |
| **Sysmon** | Windows 深度行為遙測來源 | [docs](https://learn.microsoft.com/sysinternals/downloads/sysmon) |

## 偵測工程循環 / Detection loop

```
1. 選一個 ATT&CK 技術（例：T1558.003 Kerberoasting）
2. 用 Atomic Red Team 在實驗室觸發它
3. 觀察產生的 telemetry（Sysmon/Security log/EDR）
4. 寫 Sigma 規則描述該行為
5. 用 sigma-cli 轉成 Splunk SPL / Elastic EQL 等後端語法
6. 部署 → 重放攻擊驗證命中 → 調整誤報 → 納入規則庫
```

## 威脅獵捕方法 / Hunting methodology

- **假設驅動**：先提假設（「有人在做 Kerberoast」），再找對應證據（異常 4769、RC4 票據）。
- 框架：**PEAK**、**TaHiTI**——把獵捕變成可重複、可衡量的流程，而非隨機翻日誌。
- 成熟度：從「規則告警」→「異常偵測」→「主動假設獵捕」。

## 實驗室走查 / Lab walkthrough

- 建一台裝 Sysmon + 送日誌到本機 Wazuh/Elastic 的 Windows VM：
  ```powershell
  # 觸發一個 Atomic 測試（例：T1053 排程工作持續化）
  Invoke-AtomicTest T1053.005 -TestNumbers 1
  ```
- 練法：跑一個 Atomic 測試 → 在日誌裡找出它留下的事件 → 寫一條 Sigma 規則 → 用 sigma-cli 轉成你 SIEM 的查詢 → 重跑測試確認命中。
- 搭配：Caldera 跑一整串多階段模擬，驗證 SOC 能否偵測整條鏈（紫隊，見 [`../enterprise/attack-testing.md`](../enterprise/attack-testing.md)）。

## 深入 / Go deeper

- [MITRE ATT&CK](https://attack.mitre.org/) · [Sigma 規則庫](https://github.com/SigmaHQ/sigma)
- [Red Canary — Atomic Red Team 文件](https://github.com/redcanaryco/atomic-red-team/wiki)
