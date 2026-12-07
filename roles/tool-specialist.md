# 🧰 工具專家 / Tool Specialist

> 讓每個角色**拿到對的工具、可信的版本、能重現的環境**。工具清單本身在 [`../tools/`](../tools/)，這頁講的是怎麼選、怎麼驗、怎麼維護。總覽見 [`README.md`](README.md)。

## 職責 / Responsibilities
1. **選型**：依任務與角色推薦工具組合，說清楚為什麼選它、替代品是什麼。
2. **驗證來源與完整性**：只從官方來源安裝，核對雜湊或簽章，避免裝到被植入的「資安工具」。
3. **追維護狀態**：定期檢查工具是否封存、改名、改授權或有破壞性更新，更新 `tools/` 與 `CAPABILITY-MATRIX.md`。
4. **建環境**：維護可重建的攻擊機、逆向機、分析機設定，快照與網路隔離到位。
5. **授權合規**：商業工具的授權條件（非商用版、訂閱制）是否符合用途。

## 選型準則 / Selection checklist
- [ ] **維護中**：最近一年有 release 或 commit；GitHub 沒有 archived 標記
- [ ] **官方來源**：官網或官方 GitHub；不用來路不明的「破解版」「整合包」
- [ ] **授權**：開源授權或商業授權允許你的用途（學習、比賽、商業案）
- [ ] **社群與文件**：有文件、有 issue 回應；CTF 與業界有人在用
- [ ] **可重現**：能寫進安裝腳本或容器，版本可固定
- [ ] **風險**：工具本身會不會連外回報、需要什麼權限

## 完整性驗證 / Verify before you run
```bash
sha256sum tool.tar.gz                       # 對照官方公布的雜湊
gpg --verify tool.tar.gz.asc tool.tar.gz    # 有簽章就驗簽（先匯入官方公鑰）
gh api repos/<owner>/<repo> --jq '.archived, .pushed_at, .license.spdx_id'   # 看是否封存、最後更新、授權
gh api repos/<owner>/<repo>/releases/latest --jq '.tag_name, .published_at'
```
- 開源專案健康度可參考 [OpenSSF Scorecard](https://github.com/ossf/scorecard)。
- 假冒資安工具（假 PoC、植入後門的 GitHub repo）是真實存在的攻擊手法：**PoC 先讀完原始碼、在 VM 裡跑**。

## 各角色的標準工具組 / Kits by role
| 角色 | 環境 | 核心工具（細節見對應檔） |
|---|---|---|
| 紅隊 | Kali / Parrot VM | Nmap、Burp Suite、Metasploit、NetExec、BloodHound → [`../tools/`](../tools/)、[`../red-team/`](../red-team/) |
| 藍隊 | SIEM 實驗環境 | Sysmon、Wazuh/Elastic、Zeek、Suricata、Velociraptor → [`../blue-team/`](../blue-team/) |
| 紫隊 | 紅藍環境＋紀錄 | Atomic Red Team、Caldera、VECTR、ATT&CK Navigator → [`purple-team.md`](purple-team.md) |
| 逆向研究 | Linux 分析 VM＋FLARE-VM／REMnux | Ghidra、gdb+pwndbg、frida、angr、z3、capa → [`../tools/reverse-engineering.md`](../tools/reverse-engineering.md) |
| CTF 通用 | 一台 Linux VM | pwntools、CyberChef、Wireshark → [`../ctf/`](../ctf/) |

環境建置與隔離見 [`../tools/virtualization.md`](../tools/virtualization.md)。

## 維護節奏 / Maintenance
| 頻率 | 做什麼 |
|---|---|
| 每次任務前 | 更新工具、拍快照、確認授權範圍內才開網路 |
| 每月 | 掃一遍 `tools/` 的連結與 archived 狀態，記錄破壞性更新（例：大版本 API 改動） |
| 每季 | 檢視替代品；商業工具授權與價格變動 |

發現工具狀態改變時：改對應 `tools/*.md`，在表格加 ⚠ 註記與日期，必要時更新 `CAPABILITY-MATRIX.md`。

## 交接 / Handoffs
- **收進**：各角色的工具需求或「工具壞了／不能用」回報
- **給出**：推薦組合與安裝方式（含驗證步驟）→ 需求角色；工具狀態更新 → 知識庫

## 紅線 / Hard limits
不推薦盜版或破解的商業工具；不推薦專為規避防護而設計的犯罪工具；未驗證來源的 PoC 不進主機。
