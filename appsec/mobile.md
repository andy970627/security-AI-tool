# 行動 App 安全 / Mobile Application Security

> **僅限自有 App 或授權測試。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。逆向細節見 [`../sop/android-re-sop.md`](../sop/android-re-sop.md)、[`../sop/ios-re-sop.md`](../sop/ios-re-sop.md)；本頁談應用層安全測試。

行動 App 的攻擊面：本地儲存、傳輸、API、用戶端信任過度。基準用 **OWASP MASVS**（Mobile Application Security Verification Standard）＋ **MASTG** 測試指南。

## 測什麼 / What to test（MASVS 面向）

| 面向 | 重點 |
|---|---|
| **儲存** | 敏感資料是否明文存 SharedPrefs/plist/SQLite？ |
| **傳輸** | 有無 TLS？憑證綁定（pinning）是否可繞？ |
| **認證** | token 存哪？生物辨識可繞？ |
| **程式碼品質** | 混淆？反除錯/反 root/反 Frida？（可被繞） |
| **平台互動** | 匯出的 component、deeplink、WebView JS 介面 |
| **後端 API** | 多半漏洞其實在 API（見 [`api-security.md`](api-security.md)） |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **MobSF** | 自動化靜/動態分析（Android/iOS） | [github](https://github.com/MobSF/Mobile-Security-Framework-MobSF) |
| **Frida** | 執行期 hook/instrument（繞 pinning、看邏輯） | [site](https://frida.re/) |
| **objection** | 基於 Frida 的執行期探索 | [github](https://github.com/sensepost/objection) |
| **jadx** | Android APK 反編譯讀 Java | [github](https://github.com/skylot/jadx) |
| **apktool** | 拆/重打包 APK 資源 | [github](https://github.com/iBotPeaches/Apktool) |

## SOP（自有 App）

```
1. 靜態：MobSF 掃一遍（權限、硬編碼金鑰、不安全設定）
2. 反編譯：jadx 看邏輯、找端點與金鑰；apktool 看 Manifest 匯出項
3. 動態：模擬器/實機 + Frida/objection，看執行期行為
4. 傳輸：Burp 代理手機流量（見 web 工具），測 TLS pinning 繞過
5. 收斂：多數真洞在後端 API，回到 api-security.md 測
```

## 防禦 / Defense

- 敏感資料用平台 Keystore/Keychain，不落明文；傳輸強制 TLS＋pinning。
- 用戶端不可信：所有授權在後端判；反 root/Frida 只是增加成本不是防線。

## 深入 / Go deeper

- [OWASP MAS（MASVS/MASTG）](https://mas.owasp.org/)
