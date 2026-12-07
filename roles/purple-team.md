# 🟣 紫隊 / Purple Team

> 紫隊不是第三支隊伍，而是**讓紅藍坐在一起對帳的機制**：紅隊每做一步，問藍隊「看到了嗎？多久看到？」。總覽見 [`README.md`](README.md)。

## 職責 / Responsibilities
1. **選技術**：依威脅情資挑要驗證的 ATT&CK 技術（例如針對台灣常見的勒索軟體手法）。
2. **主持演練**：紅隊執行單一技術 → 藍隊即時回報偵測結果 → 記錄。
3. **對帳**：把紅隊攻擊紀錄逐列對上藍隊告警，標出漏抓、晚抓、誤報。
4. **產出缺口清單**並追蹤到藍隊補完、重跑驗證為止（持續驗證循環）。

## 演練流程 / Exercise flow
依 [SCYTHE PTEF](https://github.com/scythe-io/purple-team-exercise-framework) 精簡：
```
準備：目標、技術清單、RoE、時間窗
  → 逐技術執行（Atomic Red Team 單點 / Caldera 多階段）
  → 藍隊回報：有沒有 log？有沒有告警？有沒有阻擋？
  → 記錄結果 → 當場討論補法
  → 演練後：缺口清單 → 藍隊補規則 → 重跑同一技術
```

## 對帳表 / Reconciliation（交接②）
```
| ATT&CK | 紅隊動作（時間） | 有 log | 有告警 | 有阻擋 | 偵測延遲 | 缺口/改善 |
|---|---|---|---|---|---|---|
| T1003.001 | LSASS dump 14:20 | ✅ | ❌ | ❌ | — | 加 Sysmon EID 10 + Sigma 規則 |
```
結果分四級：**阻擋 > 告警 > 只有 log > 完全沒看到**，改善優先處理「完全沒看到」。

## 主要工具 / Tools
| 用途 | 工具 |
|---|---|
| 演練紀錄與覆蓋率 | [VECTR](https://github.com/SecurityRiskAdvisors/VECTR) |
| 單點技術測試 | [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) |
| 多階段對手模擬 | [MITRE Caldera](https://github.com/mitre/caldera) |
| 覆蓋率視覺化 | [ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/) |
| 規則 | [Sigma](https://github.com/SigmaHQ/sigma) |

更多 BAS 工具見 [`../enterprise/attack-testing.md`](../enterprise/attack-testing.md)。

## 交接 / Handoffs
- **收進**：紅隊攻擊紀錄（交接①）、藍隊告警匯出
- **給出**：缺口清單（交接②）→ 藍隊；覆蓋率摘要 → 指揮官

## 在 CTF / 攻防賽怎麼用
攻防賽（Attack-Defense）中，把別隊打進來的 payload（從流量或 log 撈）轉成防護規則，同時回饋給自己紅隊當攻擊思路。

## 紅線 / Hard limits
演練只在 RoE 時間窗與範圍內；Atomic/Caldera 測試先在實驗機跑過，確認不會破壞正式服務。
