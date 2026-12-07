# Web 進階：身分協定與現代攻擊 / Advanced Web Auth & Attacks

> **僅限授權測試與自建靶。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。CTF Web 打底（[`../ctf/web.md`](../ctf/web.md)），本頁接高分題與實務：身分協定（OAuth/OIDC/SAML/JWT）與現代 Web 類漏洞。

現代 Web 的高價值漏洞多在**授權與身分流程**，以及框架/代理的**解析差異**。

## 身分協定 / Identity protocols

| 協定 | 用途 | 常見弱點 |
|---|---|---|
| **OAuth 2.0 / OIDC** | 委任授權 / 登入 | `redirect_uri` 驗證不全、缺 `state`（CSRF）、授權碼竊取、PKCE 未強制、scope 升權 |
| **SAML** | 企業 SSO | XML 簽章包覆（XSW）、未驗簽、`Recipient`/`Audience` 不檢查 |
| **JWT** | 無狀態 token | `alg:none`、HS/RS 混淆（用公鑰當 HMAC 金鑰）、弱簽章金鑰、不檢 `exp`/`aud`、`kid` 注入 |

```
JWT 快速檢查（授權測試）：
- 解碼 header：alg 是否可被改 none？是否接受不同 alg？
- RS256→HS256 混淆：拿公鑰當 HMAC 密鑰重簽
- 弱 secret：hashcat -m 16500 離線爆 HS256
- 是否驗 exp / aud / iss？token 是否可跨服務重用？
```

## 現代 Web 攻擊面 / Modern web bugs

| 類別 | 說明 |
|---|---|
| **HTTP Request Smuggling** | 前後端對 `Content-Length`/`Transfer-Encoding` 解析不一致，走私請求 |
| **Web Cache Poisoning / Deception** | 用 unkeyed input 污染快取，或誘導快取敏感頁 |
| **Prototype Pollution** | 污染 JS `Object.prototype`，升級為 XSS/RCE（前後端皆有） |
| **SSRF** | 讓伺服器代打內網/雲端 metadata（169.254.169.254） |
| **CORS 設定錯誤** | 反射 Origin + credentials，跨站讀資料 |
| **GraphQL** | introspection 外洩 schema、批次查詢繞速率限、巢狀 DoS |
| **OAuth/帳號接管鏈** | open redirect + 授權碼洩漏 → 接管帳號 |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Burp Suite** | 攔截/重放/掃描（+ 社群擴充） | [site](https://portswigger.net/burp) |
| **jwt_tool** | JWT 攻擊測試 | [github](https://github.com/ticarpi/jwt_tool) |
| **Param Miner / HTTP Request Smuggler** | 快取/走私（Burp 擴充） | [BApp](https://portswigger.net/bappstore) |
| **ffuf** | fuzzing 端點/參數 | [github](https://github.com/ffuf/ffuf) |

## SOP（授權測試）

```
1. 盤身分流程：登入走 OAuth/OIDC/SAML？token 是 JWT 還是 session？
2. token 檢查：jwt_tool 跑 alg/none、混淆、弱 secret、過期驗證
3. OAuth：測 redirect_uri 白名單、state、PKCE、授權碼一次性
4. 解析差異：HTTP Request Smuggler、Param Miner 測走私與快取
5. 伺服端信任：SSRF 打 metadata、原型鏈污染找 sink
```

## 深入 / Go deeper

- [PortSwigger Web Security Academy](https://portswigger.net/web-security)（免費實驗室）
- [OAuth 2.0 Security BCP（RFC 9700）](https://www.rfc-editor.org/rfc/rfc9700)
