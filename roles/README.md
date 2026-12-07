# 多角色資安分工 / Security Roles

> **一個任務，分給不同角色做。** 每個角色有自己的職責、工具、SOP 與交接物，避免「一個人什麼都想做、什麼都漏」。
> 全部角色的前提相同：**只在自己擁有、書面授權或實驗/CTF 環境內動手**，見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

## 角色一覽 / Roles

| 角色 | 一句話職責 | 角色卡 | Claude 子代理 |
|---|---|---|---|
| 🎖️ 指揮官 Commander | 守授權範圍、分派、收交接、出總報告 | [`commander.md`](commander.md) | `sec-commander` |
| 🔴 紅隊 Red Team | 在 RoE 內模擬攻擊者，證明風險 | [`red-team.md`](red-team.md) | `sec-red-team` |
| 🔵 藍隊 Blue Team | 偵測、分流、事件回應、強化 | [`blue-team.md`](blue-team.md) | `sec-blue-team` |
| 🟣 紫隊 Purple Team | 紅藍逐步對帳，產出偵測缺口與改善清單 | [`purple-team.md`](purple-team.md) | `sec-purple-team` |
| 🔬 逆向/漏洞研究 | 逆向程式、找漏洞根因、寫實驗室 PoC | [`re-researcher.md`](re-researcher.md)（練習：[`../labs/re/`](../labs/re/)） | `sec-re-researcher` |
| 🧰 工具專家 | 環境、工具選型、版本與維護狀態 | [`tool-specialist.md`](tool-specialist.md) | `sec-tool-specialist` |
| ⚖️ 法規合規 | 台灣法規、ISO 27001、揭露流程把關 | [`compliance-officer.md`](compliance-officer.md) | `sec-compliance-officer` |

> **RoE（Rules of Engagement，交戰規則）**：事前書面約定能測什麼、何時測、哪些手法禁止、出事找誰。沒有 RoE，紅隊不出手。

## 任務怎麼流 / Workflow

```
           ┌────────────── 指揮官：確認授權/RoE、定目標、分派 ──────────────┐
           ▼                                                              │
  紅隊：偵查→利用→橫向（每步留時間戳紀錄）                                  │
           │ 交接①：攻擊紀錄（時間、手法 ATT&CK ID、主機、指令）              │
           ▼                                                              │
  紫隊：逐步對帳「這一步藍隊看到了嗎？」                                    │
           │ 交接②：偵測缺口清單（漏抓/晚抓/誤報）                           │
           ▼                                                              │
  藍隊：補規則、強化、重跑驗證                                              │
           │ 交接③：改善結果（新規則、修補、重測結果）                        │
           └──────────────────────────────────────────────→ 指揮官：總報告 ┘
```

- **CTF 解題**：指揮官＝自己，拆題後找對應角色（Web/Pwn → 紅隊；Forensics → 藍隊；Reverse → 逆向研究）。
- **攻防賽（AD 模式）**：紅隊打別隊、藍隊守自己服務、紫隊把被打的 payload 轉成防護規則。
- **被駭了（真實事件）**：藍隊主導，指揮官控節奏與對外溝通，法規合規判斷是否須通報；紅隊**不**對攻擊來源反擊。

## 交接格式 / Handoff template

每次交接用同一張卡，讓下一個角色不必回頭問：

```markdown
## 交接：<來源角色> → <接手角色>
- 任務 / 範圍：<RoE 編號或 CTF 題名>
- 時間窗：<開始–結束，含時區>
- 做了什麼：<條列，附 ATT&CK 技術 ID>
- 證據：<檔案、截圖、log 路徑、雜湊值>
- 結論：<成功/失敗/未確定，及信心>
- 交給你的問題：<接手要回答的具體問題>
- 不要碰：<範圍外資產、正式環境、尚未取證的主機>
```

## 誰負責什麼 / RACI

R＝執行、A＝最終負責、C＝諮詢、I＝知會。

| 工作 | 指揮官 | 紅隊 | 藍隊 | 紫隊 | 法規合規 |
|---|---|---|---|---|---|
| 簽授權書 / RoE | A | C | C | C | R |
| 攻擊執行 | A | R | I | C | — |
| 偵測與告警分流 | I | — | R/A | C | — |
| 紅藍對帳、缺口清單 | I | C | C | R/A | — |
| 事件回應、對外通報 | A | — | R | C | C |
| 總報告 | R/A | C | C | C | C |

## 怎麼叫出角色 / Using with Claude Code

`.claude/agents/` 有對應子代理定義（子代理＝帶專屬指示、獨立上下文的 Claude 分身）。在本 repo 開 Claude Code 後：

- 直接說「用 sec-red-team 規劃這個靶機的列舉步驟」，或讓 Claude 依描述自動委派。
- 指揮官的工作建議由**主對話**擔任（子代理不能再開子代理），需要時叫 `sec-commander` 產出分派與 RoE 檢查表。
- 子代理只讀這份庫與網路查證，**預設不執行指令**；要在實驗室動手，由你在主對話確認後執行。

格式依據：[Claude Code 子代理文件](https://code.claude.com/docs/en/sub-agents)。

## 依據 / Sources

- [MITRE ATT&CK](https://attack.mitre.org/)（攻擊技術共同語言）
- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)（2025-04 事件回應建議，對齊 CSF 2.0）
- [SCYTHE Purple Team Exercise Framework](https://github.com/scythe-io/purple-team-exercise-framework)（紫隊演練框架）
- 企業測試型態與 RoE 要點見 [`../enterprise/attack-testing.md`](../enterprise/attack-testing.md)
