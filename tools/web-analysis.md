# Web 分析工具 / Web Analysis Tools

打網站前先**偵查與分析**。CTF 解題見 [`../ctf/web.md`](../ctf/web.md)，攻擊流程見 [`../sop/web-attack-sop.md`](../sop/web-attack-sop.md)。**掃描前請確認目標為自有或已授權。**

## 攔截代理 Intercepting Proxy（核心）

| 工具 | 說明 | 連結 |
|---|---|---|
| **Burp Suite** | 攔截/改封包、Repeater、Intruder，必備 | [portswigger.net/burp](https://portswigger.net/burp) |
| **OWASP ZAP** | 開源替代，可自動掃描 | [zaproxy.org](https://www.zaproxy.org/) |
| **mitmproxy** | CLI/腳本化代理 | [mitmproxy.org](https://mitmproxy.org/) |
| **Caido** | 現代化輕量代理 | [caido.io](https://caido.io/) |

## 內容/目錄探索 Content discovery

| 工具 | 說明 | 連結 |
|---|---|---|
| **ffuf** | 快速 fuzzing（目錄/參數/vhost） | [github](https://github.com/ffuf/ffuf) |
| **feroxbuster** | 遞迴目錄爆破 | [github](https://github.com/epi052/feroxbuster) |
| **gobuster / dirsearch** | 目錄/DNS 爆破 | [gobuster](https://github.com/OJ/gobuster) · [dirsearch](https://github.com/maurosoria/dirsearch) |
| **SecLists** | 字典集（必備搭配） | [github](https://github.com/danielmiessler/SecLists) |

## 指紋/偵查 Fingerprint & Recon

| 工具 | 說明 | 連結 |
|---|---|---|
| **whatweb / Wappalyzer** | 辨識框架/CMS/技術 | [WhatWeb](https://github.com/urbanadventurer/WhatWeb) |
| **httpx** | 批次探測存活/標題/技術 | [github](https://github.com/projectdiscovery/httpx) |
| **subfinder / amass** | 子網域枚舉（授權範圍內） | [subfinder](https://github.com/projectdiscovery/subfinder) · [amass](https://github.com/owasp-amass/amass) |
| **nmap** | 連接埠/服務掃描 | [nmap.org](https://nmap.org/) |

## 掃描器 Scanners（需授權）

| 工具 | 說明 | 連結 |
|---|---|---|
| **nuclei** | 模板化已知弱點掃描 | [github](https://github.com/projectdiscovery/nuclei) |
| **nikto** | Web 伺服器弱點掃描 | [github](https://github.com/sullo/nikto) |
| **wpscan** | WordPress 專用 | [wpscan.com](https://wpscan.com/) |
| **Wapiti / Arachni** | 黑箱 Web 掃描 | [Wapiti](https://wapiti-scanner.github.io/) · [Arachni](https://github.com/Arachni/arachni)（⚠ 已封存停止開發，僅作參考） |

## 深入 / Go deeper

- [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/)
- [ProjectDiscovery 工具生態](https://github.com/projectdiscovery)
