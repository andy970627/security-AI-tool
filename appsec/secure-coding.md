# 安全程式設計與程式碼審查 / Secure Coding & Code Review

> 從「找洞」轉到「不產生洞」。對開發、CTF 出題、滲透報告的修補建議都有用。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

安全不是事後掃描，而是設計與編碼時就內建。基準用 **OWASP ASVS 5.0**（Application Security Verification Standard，應用程式安全驗證標準，2025 發布），分三級驗證需求。

## 安全設計原則 / Secure design principles

| 原則 | 意思 |
|---|---|
| 最小權限 | 只給完成工作所需的權限 |
| 預設安全 | 預設關閉危險功能，白名單優於黑名單 |
| 縱深防禦 | 多層防線，單層失效不致全破 |
| 不信任輸入 | 所有外部輸入皆驗證、正規化、輸出編碼 |
| 安全失敗 | 出錯時落到安全狀態（fail closed） |
| 完整中介 | 每次存取都檢查授權，不只第一次 |

## 常見弱點類別 / What review looks for（對照 CWE Top 25）

| 類別 | 審查重點 |
|---|---|
| 注入 | 參數化查詢？輸出有無按情境編碼（HTML/JS/SQL/shell）？ |
| 認證/會話 | 密碼雜湊（argon2id）？session 固定/逾時？MFA？ |
| 存取控制 | 每個端點都驗授權？IDOR（直接物件參照）？ |
| 密碼學 | 見 [`crypto-weaknesses.md`](crypto-weaknesses.md) |
| 反序列化 | 是否反序列化不可信資料？ |
| SSRF/路徑穿越 | 外部可控的 URL/路徑有無白名單？ |
| 機密管理 | 金鑰是否 hardcode？（見 [`devsecops.md`](devsecops.md)） |

## 程式碼審查 SOP

```
1. 先畫信任邊界：輸入從哪來、權限在哪轉換（配合威脅建模 sop/threat-modeling.md）
2. 追資料流：外部輸入 → 危險 sink（查詢/指令/反序列化/檔案）
3. 檢查授權：每個敏感操作前有無驗權限與擁有者
4. 比對 ASVS L1/L2 清單逐項過
5. 自動化打底（SAST/SCA）＋人工看邏輯與授權（工具抓不到的）
```

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Semgrep** | 規則式靜態分析（多語） | [github](https://github.com/semgrep/semgrep) |
| **CodeQL** | 語意查詢找漏洞 | [site](https://codeql.github.com/) |
| **ASVS 清單** | 驗證需求對照 | [OWASP ASVS](https://github.com/OWASP/ASVS) |

## 深入 / Go deeper

- [OWASP ASVS 5.0](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [CWE Top 25](https://cwe.mitre.org/top25/)
