# 注入攻擊工具 / Injection Tools

「注入」是把惡意資料塞進會被**解譯**的地方（SQL、系統指令、樣板、LDAP…）。**只在 CTF 靶機或已書面授權的目標上使用**（見 [`../DISCLAIMER.md`](../DISCLAIMER.md)）。

## 注入類型 / Types

| 類型 | 被解譯的對象 | 典型徵兆 |
|---|---|---|
| **SQL Injection** | 資料庫查詢 | `'` 造成錯誤、布林/時間差異 |
| **Command Injection** | 作業系統 shell | `;id`、`$(id)`、`\|whoami` 有回應 |
| **Template Injection (SSTI)** | 樣板引擎 | `{{7*7}}` 回 `49` |
| **NoSQL Injection** | MongoDB 等 | `[$ne]`、`[$gt]` 繞過登入 |
| **LDAP / XPath Injection** | 目錄/XML 查詢 | `*)(uid=*` 類 payload |
| **XXE** | XML 解析器 | 外部實體讀檔/SSRF |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **sqlmap** | 自動化 SQLi（枚舉、dump、取 shell） | [github](https://github.com/sqlmapproject/sqlmap) |
| **commix** | 自動化命令注入 | [github](https://github.com/commixproject/commix) |
| **SSTImap**（tplmap 後繼） | 自動化 SSTI 偵測與利用 | [github](https://github.com/vladko312/SSTImap) · 舊版 [tplmap](https://github.com/epinna/tplmap)（⚠ 作者已聲明停止維護） |
| **NoSQLMap** | NoSQL 注入 | [github](https://github.com/codingo/NoSQLMap) |
| **Burp Suite** | 手動測試/驗證各類注入 | [portswigger](https://portswigger.net/burp) |
| **PayloadsAllTheThings** | 各類注入 payload 字典 | [github](https://github.com/swisskyrepo/PayloadsAllTheThings) |

## 方法 / Approach

1. **找注入點**：每個使用者可控輸入（參數、header、cookie、JSON、檔名）都試。
2. **先手動確認**：丟探針（`'`、`;id`、`{{7*7}}`）看回應/錯誤/延遲，確定有洞再用自動化。
3. **自動化**：`sqlmap -u "http://授權目標/?id=1" --batch`（務必是授權目標）。
4. **善用參數**：sqlmap `--dbs --tables --dump`、`--os-shell`；注意對目標的衝擊。

> **防禦面**（藍隊）：參數化查詢（prepared statement）、輸入驗證、最小權限、WAF。見 [`../blue-team/README.md`](../blue-team/README.md)。

## 深入 / Go deeper

- [HackTricks — 各類注入](https://book.hacktricks.xyz/)
- [OWASP — Injection](https://owasp.org/www-project-top-ten/)
