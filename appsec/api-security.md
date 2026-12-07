# API 安全 / API Security（REST & GraphQL）

> **僅限授權測試與自建靶站。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

現代應用多以 API 為核心，攻擊面與傳統網頁不同——授權邏輯（誰能存取哪筆資料）才是重點，而非單純的注入。

## OWASP API Security Top 10（2023）

| # | 風險 | 一句話 |
|---|---|---|
| 1 | BOLA（物件層級授權失效） | 改 ID 就能看到別人的資料（最常見） |
| 2 | 身分驗證失效 | 弱 token、無到期、可偽造 |
| 3 | 物件屬性層級授權失效 | 能改不該改的欄位（mass assignment） |
| 4 | 資源消耗無限制 | 無速率限制 → DoS/爆破 |
| 5 | 功能層級授權失效 | 一般用戶可呼叫管理端點 |
| 6 | 敏感業務流程無限制存取 | 自動化濫用（搶購、灌票） |
| 7 | SSRF | 讓伺服器去打內部資源 |
| 8 | 安全設定錯誤 | CORS、冗餘方法、debug 開啟 |
| 9 | 盤點管理不當 | 影子/舊版 API 端點 |
| 10 | 第三方 API 不安全使用 | 盲目信任外部回應 |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **mitmproxy** | 攔截/改寫/重放 API 流量 | [site](https://mitmproxy.org/) |
| **Postman / Insomnia** | 建構與重放 API 請求 | [Postman](https://www.postman.com/) |
| **Burp Suite** | 攔截代理 + 擴充（Autorize 測 BOLA） | [site](https://portswigger.net/burp) |
| **kiterunner** | API 端點/路由探索 | [github](https://github.com/assetnote/kiterunner) |
| **Arjun** | 隱藏參數探測 | [github](https://github.com/s0md3v/Arjun) |
| **graphw00f** | GraphQL 指紋辨識 | [github](https://github.com/dolevf/graphw00f) |
| **clairvoyance** | 從關閉內省的 GraphQL 還原 schema | [github](https://github.com/nikitastupin/clairvoyance) |
| **nuclei** | 範本化 API 錯誤設定掃描 | [github](https://github.com/projectdiscovery/nuclei) |

## SOP

```
1. 取得規格：找 Swagger/OpenAPI、GraphQL introspection；沒有就用 kiterunner/Arjun 探
2. 建立兩個低權帳號 A/B：測 BOLA——用 A 的 token 去存取 B 的物件 ID
3. 測功能層級：拿一般帳號打 admin 端點
4. 測 mass assignment：在 JSON 多塞 role/isAdmin 等欄位
5. 測速率/資源：有無限制、分頁與批次是否可被濫用
6. GraphQL：graphw00f 指紋 → introspection/clairvoyance 還原 → 測深度/批次查詢 DoS
```

## 實驗室走查 / Lab walkthrough

- **crAPI**（OWASP 的刻意脆弱 API 靶站）：[github](https://github.com/OWASP/crAPI)；**VAmPI**：[github](https://github.com/erev0s/VAmPI)。
- 練法：在 crAPI 上專練 BOLA——用 Burp 的 Autorize 擴充，以低權 token 重放高權請求，找出哪些端點沒做物件授權檢查。

## 深入 / Go deeper

- [OWASP API Security Top 10](https://owasp.org/API-Security/)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) · 本庫 [`../sop/web-attack-sop.md`](../sop/web-attack-sop.md)
