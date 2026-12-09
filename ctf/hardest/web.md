# Web — 最難題重解

> 高難度 web 題很少是單一 payload，多半要串鏈：資訊洩漏 → 邏輯/解析差異 → SSRF/原型鏈污染/反序列化 → RCE 或讀 flag。近年熱點是 **請求走私、原型鏈污染(prototype pollution)、SSRF 打內網、XSS+CSP 繞過**。

## 代表最難題 / Landmark problems

### PlaidCTF 2014 — *bronies*（web800）（⚪ 僅 writeup 脈絡）
- **來源**：[fail0verflow 官方題解](https://fail0verflow.com/blog/2014/plaidctf2014-web800-bronies)、[ctftime #14675](https://ctftime.org/writeup/14675)。
- **難度依據**：PlaidCTF 是傳奇強度賽；該題 800 分、極少隊解出。
- **考點**：多階段——從看似普通的網站挖出隱藏功能、串接解析/邏輯缺陷一路打到底。經典「web800 要像一條 kill-chain 來打」的範例。

### 現代高難度 web 常見骨架（⚪ 脈絡）
- **HTTP 請求走私**（CL.TE/TE.CL）：前後端對 Content-Length/Transfer-Encoding 解析不一致 → 污染他人請求。
- **原型鏈污染 → RCE**：污染 `Object.prototype` 影響模板引擎/子程序選項 → 命令注入。
- **SSRF → 雲端中繼資料/內網**：打 `169.254.169.254` 取憑證，或串內部服務。
- 官方題檔與解法多可在 [github.com/google/google-ctf](https://github.com/google/google-ctf) 的 web 題與各賽 writeup 找到。

## 🟢 本機重現 — boolean-based blind SQLi — [`repro/web/`](repro/web/)
把「盲注抽資料」這個 web 基本功做成可完整跑的題：
- **靶**（[`web_app.py`](repro/web/web_app.py)）：stdlib `http.server` + 記憶體 sqlite，登入查詢以字串拼接組 SQL（未參數化）——教科書注入點。另有 `secret(flag)` 表。
- **解題**（[`solve_web.py`](repro/web/solve_web.py)）：
  - 先用永真/永假確認注入與布林 oracle（回應 `Welcome` vs `Access Denied`）；
  - `UNION`-free 盲注：`unicode(substr((SELECT flag FROM secret),i,1))>mid` + **二分搜尋**逐字元抽出；
  - 先抽長度再抽內容。
- **驗證輸出**：
  ```
  [*] 抽出長度 = 42
  [*] 盲注還原 flag = FLAG{bl1nd_b00l34n_sqli_substr_3xtr4ct10n}
  ```
- **可遷移點**：盲注的核心是「把一個布林問題問很多次」，二分搜尋把每字元成本壓到 ~7 次請求；time-based 盲注只是把 oracle 換成延遲。這是打封閉回應型題目的通用武器。

## 高難度 Web 判題法
| 看到 | 多半是 | 先試 |
|---|---|---|
| 回應只有真/假、無錯誤 | 盲注 | boolean/time-based + 二分 |
| 代理/多層轉發 | 請求走私 | CL.TE/TE.CL 探測 |
| Node 後端、吃 JSON | 原型鏈污染 | `__proto__` 注入 → 看副作用 |
| 可輸入 URL 的功能 | SSRF | 打內網/雲 metadata、繞 filter |
| 模板可控 | SSTI | `{{7*7}}` 探測 → 沙箱逃逸 |
| 嚴格 CSP 的 XSS | 繞 CSP | nonce 竊取、JSONP、dangling markup |

Web 攻擊流程見 [`../../sop/web-attack-sop.md`](../../sop/web-attack-sop.md)、題型清單 [`../web.md`](../web.md)、進階身分/走私 [`../../appsec/web-advanced-auth.md`](../../appsec/web-advanced-auth.md)。
