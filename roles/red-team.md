# 🔴 紅隊 / Red Team

> **僅限書面授權範圍、實驗環境或 CTF 靶機。** 目標不是「打下多少台」，而是**證明風險**並留下讓藍隊對帳的完整紀錄。總覽見 [`README.md`](README.md)。

## 職責 / Responsibilities
1. 依 RoE 執行攻方鏈：偵查 → 列舉 → 找破口 → 利用 → 提權 → 橫向 → 達成目標。
2. **每一步留紀錄**：時間（含時區）、來源/目標主機、指令、ATT&CK 技術 ID、結果。這份紀錄是紫隊對帳的唯一依據。
3. 證明影響就停：拿到目標證據（截圖、旗標、雜湊）即可，不擴大、不破壞、不外流真實資料。
4. 寫出可重現的發現與修補建議。

## 走哪條 SOP / Playbooks
| 階段 | 檔案 |
|---|---|
| 方法論總綱（PTES） | [`../sop/pentest-methodology.md`](../sop/pentest-methodology.md) |
| 偵查 OSINT | [`../sop/osint-sop.md`](../sop/osint-sop.md)、[`../tools/osint.md`](../tools/osint.md) |
| 列舉 | [`../red-team/enumeration.md`](../red-team/enumeration.md) |
| Web 破口 | [`../sop/web-attack-sop.md`](../sop/web-attack-sop.md)、[`../ctf/web.md`](../ctf/web.md) |
| 記憶體利用 | [`../ctf/pwn.md`](../ctf/pwn.md) |
| 提權 / 橫向 / AD | [`../red-team/privilege-escalation.md`](../red-team/privilege-escalation.md)、[`../red-team/lateral-movement.md`](../red-team/lateral-movement.md)、[`../red-team/active-directory.md`](../red-team/active-directory.md) |
| 憑證 / C2 | [`../red-team/credential-attacks.md`](../red-team/credential-attacks.md)、[`../red-team/c2-post-exploitation.md`](../red-team/c2-post-exploitation.md) |

## 主要工具 / Tools
細節與版本見各檔；這裡只列角色常用組合。
| 用途 | 工具 |
|---|---|
| 掃描列舉 | Nmap、ffuf |
| Web | Burp Suite、sqlmap |
| 利用框架 | Metasploit |
| AD | BloodHound、NetExec、Impacket |
| 對手模擬（給紫隊用） | [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team)、[MITRE Caldera](https://github.com/mitre/caldera) |

## 攻擊紀錄格式 / Attack log（交接①）
```
| 時間 (UTC+8) | 來源 → 目標 | ATT&CK | 動作/指令摘要 | 結果 |
|---|---|---|---|---|
| 12-07 14:02 | kali → 10.0.0.5 | T1046 | nmap -sV 全埠 | 發現 445/3389 |
```

## 交接 / Handoffs
- **收進**：指揮官的任務簡報與 RoE；逆向研究的漏洞與 PoC（第 2 批角色）
- **給出**：攻擊紀錄 → 紫隊；發現與修補建議 → 指揮官

## 紅線 / Hard limits
- 範圍外資產、正式服務的破壞性測試（DoS、刪資料）一律不做，除非 RoE 明文允許。
- 碰到真實個資或疑似他人入侵痕跡：停手、截證據、通報指揮官。
- AV/EDR 規避只談概念與偵測面，本庫不收繞過配方。
