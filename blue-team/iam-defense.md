# 身分與存取管理（防禦）/ Identity & Access Management (Defense)

> 防禦導向：身分是現代攻擊主戰場（「身分是新的邊界」）。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。攻擊面見 [`../red-team/credential-attacks.md`](../red-team/credential-attacks.md)、[`../cloud/README.md`](../cloud/README.md)。

多數入侵最終都走帳號：釣來的憑證、過度授權的角色、沒 MFA 的入口。IAM 防禦把這些收緊。

## 核心控制 / Core controls

| 控制 | 做什麼 |
|---|---|
| **防釣魚 MFA** | FIDO2/passkey 抗 AiTM，取代 OTP/推播 |
| **最小權限** | 角色只給必要權限，定期審查（entitlement review） |
| **PAM 特權存取管理** | 特權帳號集中保管、即時提權（JIT）、側錄 |
| **條件式存取** | 依裝置合規/地理/風險動態決定放行或加驗 |
| **SSO + 集中身分** | 減少散落憑證，集中稽核與撤銷 |
| **服務帳號治理** | 非人帳號（service principal、token、金鑰）盤點與輪替 |

## 常見弱點（要防的）/ What attackers exploit

- 無 MFA 或可繞的 MFA（簡訊/推播疲勞）。
- 過度授權：舊權限沒收回、萬用管理員、過寬雲端角色。
- 殭屍帳號、共用帳號、硬編碼服務憑證。
- Entra/AD 設定錯誤（見 [`../cloud/README.md`](../cloud/README.md) 的 AzureHound/ROADtools 攻擊路徑）。

## SOP（自有環境強化）

```
1. 盤點身分：人/非人帳號、權限、MFA 覆蓋率
2. 補 MFA：高權限與對外入口優先上 FIDO2/passkey
3. 收權限：移除未用權限，改 JIT 提權，管理員走 PAM
4. 條件式存取：綁受管裝置、縮短 session、對風險登入加驗
5. 監控：異常登入、權限提升、服務帳號異常（接 SIEM）
6. 攻防驗證：用 BloodHound/AzureHound 對自有環境找提權路徑並修
```

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **BloodHound CE** | AD/Entra 攻擊路徑分析（防禦也用） | [github](https://github.com/SpecterOps/BloodHound) |
| **ROADtools** | Entra ID 盤點 | [github](https://github.com/dirkjanm/ROADtools) |
| **ScoutSuite / Prowler** | 雲端 IAM 稽核 | [prowler](https://github.com/prowler-cloud/prowler) |

## 深入 / Go deeper

- [CISA Zero Trust Maturity Model](https://www.cisa.gov/zero-trust-maturity-model)
- [NIST SP 800-63（數位身分）](https://pages.nist.gov/800-63-4/)
