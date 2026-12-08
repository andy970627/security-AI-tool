# Azure / Entra ID 安全 / Azure & Entra Security

> **僅限自有租戶或書面授權。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。雲端總覽見 [`README.md`](README.md)；身分防禦見 [`../blue-team/iam-defense.md`](../blue-team/iam-defense.md)。

Azure 攻防與 **Entra ID（原 Azure AD）**深度綁定：雲端身分、角色、應用註冊是主戰場。

## 高風險面向 / Key risks

| 面向 | 說明 |
|---|---|
| **Entra 角色提權** | 過寬目錄角色、可改群組/應用的權限鏈 |
| **應用註冊/服務主體** | 過寬 API 權限、憑證/密鑰外洩、同意釣魚（illicit consent） |
| **條件式存取缺口** | 無 MFA、legacy auth 未封、例外過多 |
| **受管身分 / IMDS** | SSRF 取 token |
| **混合 AD** | 地端 AD 與 Entra 同步的攻擊路徑（PHS/PTA、ADFS） |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **AzureHound** | Entra/Azure 攻擊路徑（BloodHound 生態） | [github](https://github.com/SpecterOps/AzureHound) |
| **ROADtools** | Entra ID 列舉 | [github](https://github.com/dirkjanm/ROADtools) |
| **ScoutSuite / Prowler** | 態勢稽核 | [prowler](https://github.com/prowler-cloud/prowler) |
| **Microsoft Defender / Entra 日誌** | 偵測（防守） | — |

## SOP（自有租戶稽核）

```
1. 收集：AzureHound/ROADtools 盤點身分、角色、應用、群組
2. 路徑：BloodHound 看跨租戶/角色提權與同意釣魚風險
3. 條件式存取：封 legacy auth、全面上 MFA、檢視例外
4. 應用治理：審 API 權限與服務主體憑證、關過寬同意
5. 偵測：Entra 登入/稽核日誌接 SIEM，開 Defender for Cloud
```

## 深入 / Go deeper

- [Azure CIS Benchmark](https://www.cisecurity.org/benchmark/azure)
- [HackTricks Cloud – Azure](https://cloud.hacktricks.wiki/)
