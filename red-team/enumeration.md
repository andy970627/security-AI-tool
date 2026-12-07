# 服務列舉 / Service Enumeration

> **僅限授權測試與自建實驗室。** 主動掃描非自有系統在台灣違法，見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

> OSCP 名言：**Enumeration is the key.** 多數 CTF 與攻防賽的立足點來自「列舉不徹底」而非 0-day。先問對每個開放服務「它洩漏了什麼」。

## 每個 port 怎麼看 / Per-service playbook

| Port / 服務 | 初探指令 | 抽什麼 | 下一步 |
|---|---|---|---|
| 21 FTP | `nmap --script ftp-anon` | 匿名登入、可寫目錄 | 上傳 webshell / 取檔 |
| 22 SSH | `nc -v host 22` | 版本、認證方式 | 使用者列舉、金鑰 |
| 25 SMTP | `smtp-user-enum -M VRFY` | 有效帳號 | 噴灑、釣魚情資 |
| 53 DNS | `dig axfr @host domain` | 區域轉送、子網域 | 擴大攻擊面 |
| 88 Kerberos | `kerbrute userenum` | 有效網域帳號 | AS-REP roast（見 AD 檔） |
| 111 RPC/NFS | `rpcinfo -p`、`showmount -e` | 匯出掛載點 | 掛載取檔、no_root_squash |
| 139/445 SMB | `nxc smb host -u '' -p ''`、`enum4linux-ng` | 共享、使用者、政策 | null session、共享翻找 |
| 161 SNMP | `snmpwalk -v2c -c public`、`onesixtyone` | community、程序、路由 | 設定/憑證外洩 |
| 389/636 LDAP | `ldapsearch -x -b <base>`、`windapsearch` | 使用者、群組、描述欄密碼 | AD 攻擊路徑 |
| 1433 MSSQL | `impacket-mssqlclient` | 版本、連結伺服器、xp_cmdshell | 命令執行、提權 |
| 3306 MySQL | `nmap --script mysql-*` | 版本、空密碼 | UDF、讀檔 |
| 3389 RDP | `nxc rdp host` | NLA、憑證重用 | PtH / 登入 |
| 80/443 HTTP | `whatweb`、`ffuf`、`nuclei` | 技術棧、目錄、已知漏洞 | 見 [`../ctf/web.md`](../ctf/web.md) |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **nmap (+NSE)** | 連接埠與服務腳本掃描 | [nmap.org](https://nmap.org) |
| **NetExec (nxc)** | SMB/LDAP/MSSQL/WinRM 批次列舉 | [github](https://github.com/Pennyw0rth/NetExec) |
| **enum4linux-ng** | SMB/RPC 綜合列舉 | [github](https://github.com/cddmp/enum4linux-ng) |
| **smbmap** | SMB 共享權限盤點 | [github](https://github.com/ShawnDEvans/smbmap) |
| **windapsearch / ldapdomaindump** | LDAP 使用者群組匯出 | [windapsearch](https://github.com/ropnop/windapsearch) · [ldapdomaindump](https://github.com/dirkjanm/ldapdomaindump) |
| **onesixtyone** | SNMP community 爆破 | [github](https://github.com/trailofbits/onesixtyone) |
| **smtp-user-enum** | SMTP 帳號列舉 | [github](https://github.com/pentestmonkey/smtp-user-enum) |
| **nuclei** | 範本化已知漏洞/錯誤設定掃描 | [github](https://github.com/projectdiscovery/nuclei) |

## SOP

```
1. 全埠掃描：nmap -p- --min-rate 2000 host → 開放埠清單
2. 服務深掃：nmap -sCV -p <ports> host
3. 逐服務照上表抽資訊（使用者、共享、版本、設定）
4. 彙整成「資產/帳號/版本」表，對照 CVE（見 ../compliance/cve-vulnerability-mgmt.md）
5. 選最可能的立足點，進對應攻擊（web/AD/DB）
```

## 實驗室走查 / Lab walkthrough

- HackTheBox「Starting Point」、TryHackMe「Enumeration」、OffSec Proving Grounds Play。
- 練法：對一台靶機，只准用列舉找出立足點，不先看 writeup；把每個埠的輸出整理成表，訓練「看到什麼就想到下一步」。

## 深入 / Go deeper

- [HackTricks — Pentesting 各服務](https://book.hacktricks.xyz/network-services-pentesting)
- [The Hacker Recipes](https://www.thehacker.recipes/)
