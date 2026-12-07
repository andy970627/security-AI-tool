# Web 攻擊方法 SOP / Web Testing Workflow

測一個 Web 應用的固定流程，對應 [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/)。工具見 [`../tools/web-analysis.md`](../tools/web-analysis.md)，CTF 版見 [`../ctf/web.md`](../ctf/web.md)。**限授權或 CTF 目標。**

## 1. 偵查與測繪 / Recon & Mapping

- 全站流量過 **Burp**；手動點完所有功能（登入、搜尋、上傳、API）。
- 看：原始碼、JS 檔、`robots.txt`、`/.git`、HTTP headers、cookie、錯誤頁。
- 指紋：框架/CMS/語言（`whatweb`、Wappalyzer）。
- 目錄探索：`ffuf -w SecLists -u http://host/FUZZ`。

## 2. 分析進入點 / Map inputs

列出每個**使用者可控輸入**：URL 參數、表單、JSON、header、cookie、檔名、WebSocket。每個都是測試點。

## 3. 逐類測試 / Test by category（WSTG）

| 面向 | 重點 |
|---|---|
| 身分驗證 | 弱密碼、爆破、帳號枚舉、重設流程 |
| 連線/Session | cookie 屬性、固定 session、登出失效 |
| 授權 | IDOR、越權、強制瀏覽、提權 |
| 輸入驗證 | SQLi、XSS、命令注入、SSTI、LFI、XXE |
| 商業邏輯 | 流程繞過、價格竄改、競態 |
| 伺服端 | SSRF、反序列化、檔案上傳 |
| 設定 | 預設帳密、目錄列表、CORS、洩漏資訊 |

對每個輸入點丟探針：`'` `<script>` `{{7*7}}` `../` `;id` `${7*7}`，看回應差異。

## 4. 利用與串接 / Exploit & Chain

- 確認有洞後再深入（手動優先，自動化工具驗證）。
- 串漏洞：如 SSRF → 內網 → metadata → 憑證。
- 目標：示範影響（讀檔、RCE、拿資料），**不破壞**。

## 5. 記錄與回報 / Document

- 每個發現：位置、payload、重現步驟、截圖、影響、CVSS、修補建議。
- 授權測試走報告；若是第三方真實系統 → **停手**，走 [`../compliance/responsible-disclosure.md`](../compliance/responsible-disclosure.md)。

## 速查字典 / Cheat refs

- [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) · [HackTricks](https://book.hacktricks.xyz/) · [PortSwigger Academy](https://portswigger.net/web-security)
