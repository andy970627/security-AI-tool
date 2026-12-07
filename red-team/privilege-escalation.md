# 提權 / Privilege Escalation（Linux + Windows）

> **僅限授權主機與自建實驗室。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

拿到低權限 shell 後的下一步。每台靶機幾乎都以提權收尾，是 OSCP/HTB 的核心技能。原則：**先自動列舉、再逐項驗證**。

## 工具 / Tools

| 工具 | 平台 | 用途 | 連結 |
|---|---|---|---|
| **PEASS-ng**（WinPEAS/LinPEAS） | 兩者 | 一鍵列舉提權面 | [github](https://github.com/peass-ng/PEASS-ng) |
| **GTFOBins** | Linux | 合法 binary 的濫用方式 | [site](https://gtfobins.github.io) |
| **LOLBAS** | Windows | 內建 binary 的濫用方式 | [site](https://lolbas-project.github.io) |
| **lse**（linux-smart-enumeration） | Linux | 分級列舉 | [github](https://github.com/diego-treitos/linux-smart-enumeration) |
| **pspy** | Linux | 無 root 監看 cron/程序 | [github](https://github.com/DominicBreuker/pspy) |
| **PrivescCheck** | Windows | PowerShell 提權檢查 | [github](https://github.com/itm4n/PrivescCheck) |
| **Seatbelt** | Windows | 主機情資蒐集 | [github](https://github.com/GhostPack/Seatbelt) |
| **WADComs** | Windows/AD | 情境對應指令查詢 | [site](https://wadcoms.github.io) |

> ⚠️ `PowerUp`/PowerSploit 已封存、停止維護，僅作歷史參考；改用 PrivescCheck/Seatbelt。PEASS-ng 已從 `carlospolop` 搬到 `peass-ng` org。

## Linux 檢查清單

| 向量 | 檢查 | 利用 |
|---|---|---|
| sudo 權限 | `sudo -l` | GTFOBins 對應 binary |
| SUID/SGID | `find / -perm -4000 2>/dev/null` | GTFOBins SUID |
| capabilities | `getcap -r / 2>/dev/null` | cap_setuid 等 |
| cron | `cat /etc/crontab`、pspy | 可寫腳本/PATH 劫持 |
| 可寫服務/路徑 | writable 的 service、`$PATH` | 替換執行檔 |
| kernel | `uname -a` → exploit-db | 核心漏洞（最後手段，易當機） |
| 憑證翻找 | 設定檔、history、`.ssh` | 重用登入 |

## Windows 檢查清單

| 向量 | 檢查 | 利用 |
|---|---|---|
| Token 權限 | `whoami /priv` | SeImpersonate → PrintSpoofer / GodPotato |
| Unquoted service path | `wmic service get name,pathname` | 放置惡意執行檔 |
| 弱服務 ACL | PrivescCheck | 改服務 binPath |
| AlwaysInstallElevated | 登錄機碼 | 以 SYSTEM 裝 MSI |
| 自動登入/憑證 | registry、Credential Manager | 重用 |
| 未修補 | `systeminfo` → KB 比對 | 本機提權 CVE |

工具：[PrintSpoofer](https://github.com/itm4n/PrintSpoofer)、[GodPotato](https://github.com/BeichenDream/GodPotato)（SeImpersonate 濫用）。

## SOP

```
1. 上傳並跑 LinPEAS/WinPEAS（或 PrivescCheck），存輸出
2. 照清單逐項過，標出紅色/高亮項
3. 查 GTFOBins/LOLBAS/WADComs 對應手法
4. 本機先試低風險向量（sudo/SUID/token），核心漏洞留最後
5. 提權後記下「怎麼修」——寫進報告的 remediation
```

## 實驗室走查 / Lab walkthrough

- TryHackMe「Linux PrivEsc」「Windows PrivEsc」、HTB「Linux/Windows Privilege Escalation」module。
- 練法：同一台機器跑完 PEAS 後，不看答案，把每個高亮項逐一驗證，記錄哪個真的可用、對應的修補方式。

## 深入 / Go deeper

- [HackTricks — Linux/Windows Privilege Escalation](https://book.hacktricks.xyz/)
- [GTFOBins](https://gtfobins.github.io) · [LOLBAS](https://lolbas-project.github.io)
