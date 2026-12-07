# 賽事知識點 × 工具對應 / Knowledge & Tool Map

把「每個比賽要會什麼」對應到本 repo 裡學它的地方。先看你要打的賽（下半部），再回到對應知識點（上半部）補工具與流程。

## 知識點 → 在這裡學 + 主要工具

| 知識點領域 | 學習/流程檔 | 主要工具 |
|---|---|---|
| **Web 漏洞** | [`../ctf/web.md`](../ctf/web.md)、[`../sop/web-attack-sop.md`](../sop/web-attack-sop.md) | Burp Suite、sqlmap、ffuf |
| **二進位利用 Pwn** | [`../ctf/pwn.md`](../ctf/pwn.md) | pwntools、gdb+pwndbg、ROPgadget |
| **逆向工程** | [`../ctf/reverse.md`](../ctf/reverse.md)、[`../sop/reverse-engineering-sop.md`](../sop/reverse-engineering-sop.md) | Ghidra、IDA、radare2、angr |
| **密碼學** | [`../ctf/crypto.md`](../ctf/crypto.md) | CyberChef、SageMath、RsaCtfTool |
| **數位鑑識** | [`../ctf/forensics.md`](../ctf/forensics.md)、[`../sop/packet-capture-sop.md`](../sop/packet-capture-sop.md) | Wireshark、Volatility、binwalk |
| **雜項 / OSINT** | [`../ctf/misc.md`](../ctf/misc.md) | CyberChef、exiftool |
| **滲透測試方法論** | [`../sop/pentest-methodology.md`](../sop/pentest-methodology.md) | nmap、Metasploit |
| **紅隊** | [`../red-team/README.md`](../red-team/README.md) | 見該區（ATT&CK） |
| **藍隊 / 防禦 / DFIR** | [`../blue-team/README.md`](../blue-team/README.md)、[`../enterprise/defense.md`](../enterprise/defense.md) | Wazuh、Suricata、Volatility |
| **匿名 / 隱藏 IP** | [`../tools/anonymity.md`](../tools/anonymity.md) | Tor、proxychains |
| **CVE / 漏洞管理** | [`../compliance/cve-vulnerability-mgmt.md`](../compliance/cve-vulnerability-mgmt.md) | NVD、nuclei（授權內） |

## 賽事 → 要會的知識點

| 賽事 | 主要考點 | 重點準備 |
|---|---|---|
| **AIS3 pre-exam** | Web · Pwn · Reverse · Crypto · Misc | 六大題型（少 Forensics） |
| **AIS3 My First CTF** | 基礎 Web / Crypto / Misc | 新手友善，打基礎 |
| **金盾獎** | 六大題型 ＋ 決賽攻防 | 初賽解題、決賽 attack-defense |
| **神盾盃** | 六大題型 ＋ 攻防 ＋ **AI 資安 / 國防** | 另補 AI 攻擊面、OT/ICS 概念 |
| **HITCON CTF** | 進階 Pwn / Reverse / Web / Crypto | 國際難度，需深厚功力＋團隊 |
| **HITCON Cyber Range** | **藍隊**：偵測 / 鑑識 / IR | 走防禦方向者首選 |
| **Hack the Tainan** | 滲透 ＋ **紅藍軍攻防** | 攻守兼備 |
| **picoCTF** | 六大題型入門 | 全年可練，打地基 |
| **DEF CON CTF** | 頂尖 Pwn / 攻防 | 透過 HITCON CTF 等預選晉級 |

> 想一次補齊：先用 [picoCTF](https://picoctf.org/) 把六大題型過一遍 → 依目標賽事深化對應領域。
