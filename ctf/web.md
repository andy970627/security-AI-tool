# CTF — Web

打 Web 應用程式的漏洞。流程化版本見 [`../sop/web-attack-sop.md`](../sop/web-attack-sop.md)。

## 常見題型 / Common bugs

| 類別 | 說明 |
|---|---|
| **SQL Injection (SQLi)** | 把惡意 SQL 塞進輸入，讀/改資料庫 |
| **XSS** | 注入 JavaScript 到頁面，偷 cookie / 打 admin |
| **SSRF** | 讓伺服器幫你連內網 / metadata（如 `169.254.169.254`） |
| **SSTI** | 樣板注入（Jinja2 `{{7*7}}`、Twig…）常可 RCE |
| **LFI / RFI** | 檔案包含，讀 `/etc/passwd`、`php://filter`、log poisoning |
| **Command Injection** | 參數塞 `; id`、`$(...)`、`` `...` `` |
| **Deserialization** | PHP/Java/Python 反序列化 → RCE |
| **IDOR / 權限** | 改 id/參數存取他人資料；越權 |
| **Auth / JWT** | 弱密碼、JWT `alg:none`、密鑰爆破 |
| **File Upload** | 上傳 webshell、繞副檔名/MIME |
| **XXE** | XML 外部實體，讀檔 / SSRF |

## 核心工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Burp Suite** | 攔截/改封包、Repeater、Intruder（必備） | [portswigger.net/burp](https://portswigger.net/burp) |
| **OWASP ZAP** | 開源攔截代理 + 掃描 | [zaproxy.org](https://www.zaproxy.org/) |
| **sqlmap** | 自動化 SQLi | [github](https://github.com/sqlmapproject/sqlmap) |
| **ffuf / feroxbuster** | 目錄/參數 fuzzing | [ffuf](https://github.com/ffuf/ffuf) · [ferox](https://github.com/epi052/feroxbuster) |
| **gobuster / dirsearch** | 目錄爆破 | [gobuster](https://github.com/OJ/gobuster) · [dirsearch](https://github.com/maurosoria/dirsearch) |
| **jwt_tool** | JWT 分析/竄改/爆破 | [github](https://github.com/ticarpi/jwt_tool) |
| **nuclei** | 已知弱點模板掃描（需授權目標） | [github](https://github.com/projectdiscovery/nuclei) |
| **CyberChef** | 編碼/解碼/轉換瑞士刀 | [gchq.github.io](https://gchq.github.io/CyberChef/) |

## 速查 / Quick approach

1. **偵查**：看原始碼、`robots.txt`、`/sitemap.xml`、註解、JS 檔、HTTP headers、cookie。
2. **跑目錄**：`ffuf -w wordlist -u http://host/FUZZ`。
3. **測每個輸入點**：參數、header、cookie、JSON 欄位都試 `'`、`<>`、`{{7*7}}`、`../`、`;id`。
4. **過 Burp**：所有流量走 Burp，重點請求丟 Repeater 慢慢調。
5. **拿到 RCE / 讀檔**後找 flag（常在 `/flag`、`/home/*/flag.txt`、環境變數、DB）。

## Payload 字典 / Payloads

- [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) — 各類 payload 大全
- [HackTricks — Web](https://book.hacktricks.xyz/) — 依漏洞類型查打法
- [SecLists](https://github.com/danielmiessler/SecLists) — 字典（目錄、帳密、fuzz）

## 深入 / Go deeper

- [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/) — 測試方法論
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) — 十大風險
- [PortSwigger Web Security Academy](https://portswigger.net/web-security) — 免費互動教材
