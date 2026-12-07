# 🔴 紅隊 / Red Team

模擬真實攻擊者，測試組織的防禦。以 [MITRE ATT&CK](https://attack.mitre.org/) 的戰術階段組織。**全程需書面授權**（見 [`../DISCLAIMER.md`](../DISCLAIMER.md)）；CTF 的攻防賽是合法練習場。

## 紅隊 vs 滲透測試 vs CTF

- **滲透測試**：找出並列出盡量多的弱點（廣）。
- **紅隊**：模擬特定對手，測「能不能達成目標」與「藍隊能不能發現」（深、隱匿）。
- **CTF 攻防賽**：在靶場裡同時攻擊別隊、防守自己（練習）。

## 攻擊階段 / Phases（對照 ATT&CK）

| 階段 | 做什麼 | 常用工具/手法 |
|---|---|---|
| **偵查 Recon** | OSINT、子網域、員工資訊 | amass、theHarvester、crt.sh |
| **初始入侵 Initial Access** | 釣魚、對外服務漏洞、弱密碼 | GoPhish、已知 CVE、密碼噴灑 |
| **執行 Execution** | 在目標上跑指令 | payload、巨集、LOLBins |
| **持久化 Persistence** | 維持存取（授權內、需清除） | 排程、服務、金鑰 |
| **提權 PrivEsc** | 拿更高權限 | [GTFOBins](https://gtfobins.github.io/)、[LOLBAS](https://lolbas-project.github.io/)、WinPEAS/LinPEAS |
| **防禦規避 Defense Evasion** | 避開偵測 | 混淆、免殺（授權演練） |
| **憑證存取 Cred Access** | 偷帳密/雜湊 | Mimikatz、responder、hashcat |
| **橫向移動 Lateral** | 擴散到其他主機 | PsExec、SMB、RDP、Pass-the-Hash |
| **命令控制 C2** | 遠端操控 | Cobalt Strike、Sliver、Mythic、Metasploit |
| **資料外洩 Exfil（演練）** | 示範能帶走什麼 | 僅示範，不真的外洩 |

## 框架與工具包 / Frameworks

| 工具 | 用途 | 連結 |
|---|---|---|
| **Metasploit** | 漏洞利用框架 | [metasploit.com](https://www.metasploit.com/) |
| **Sliver** | 開源 C2 | [github](https://github.com/BishopFox/sliver) |
| **Impacket** | Windows 網路協定工具組 | [github](https://github.com/fortra/impacket) |
| **BloodHound CE** | AD 攻擊路徑分析（SpecterOps，取代舊 BloodHoundAD） | [github](https://github.com/SpecterOps/BloodHound) |
| **NetExec (nxc)** | 網路滲透瑞士刀 | [github](https://github.com/Pennyw0rth/NetExec) |

## 各主題深入 / Deep dives

概覽之外，每個階段有專檔（工具表＋操作步驟＋實驗室走查＋偵測對應）：

| 主題 | 檔案 |
|---|---|
| AD 網域攻擊（Kerberoast→DCSync） | [`active-directory.md`](active-directory.md) |
| 服務列舉 | [`enumeration.md`](enumeration.md) |
| 提權（Linux+Windows） | [`privilege-escalation.md`](privilege-escalation.md) |
| 橫向移動 / pivoting | [`lateral-movement.md`](lateral-movement.md) |
| 密碼與憑證攻擊 | [`credential-attacks.md`](credential-attacks.md) |
| C2 與後滲透 | [`c2-post-exploitation.md`](c2-post-exploitation.md) |
| 初始入侵（社交工程/釣魚/AiTM） | [`initial-access.md`](initial-access.md) |
| 進階利用（kernel＋瀏覽器） | [`advanced-exploitation.md`](advanced-exploitation.md) |
| AV/EDR 規避（僅概念＋偵測） | [`evasion.md`](evasion.md) |


## 紀律 / Rules of engagement

- 嚴守授權範圍、時間窗；破壞性手法需明確許可。
- 留完整紀錄（時間、指令、結果），方便藍隊對帳與事後報告。
- 演練後**清除**所有植入物，交付修補建議。

## 深入 / Go deeper

- [infosecn1nja / Red-Teaming-Toolkit](https://github.com/infosecn1nja/Red-Teaming-Toolkit)
- [MITRE ATT&CK](https://attack.mitre.org/) · [HackTricks](https://book.hacktricks.xyz/)
