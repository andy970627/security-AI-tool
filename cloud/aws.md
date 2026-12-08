# AWS 安全 / Amazon Web Services Security

> **僅限自有帳號或書面授權。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。雲端總覽見 [`README.md`](README.md)。

AWS 的攻防核心在 **IAM 錯誤設定**與**可被濫用的服務**，不是主機漏洞。

## 高風險面向 / Key risks

| 面向 | 說明 |
|---|---|
| **IAM 過度授權** | 萬用 `*` 權限、可自我提權的策略（iam:PassRole＋建資源） |
| **S3 公開/可列** | 公開 bucket、可寫 bucket、ACL 錯設 |
| **IMDS 中繼資料** | SSRF 打 `169.254.169.254` 偷實例角色憑證（用 IMDSv2 緩解） |
| **暴露憑證** | 程式碼/CI 外洩 access key；長期金鑰未輪替 |
| **Lambda/資源策略** | 過寬的 resource policy、跨帳號信任 |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Prowler** | 安全稽核（CIS/合規，防禦常態跑） | [github](https://github.com/prowler-cloud/prowler) |
| **ScoutSuite** | 多雲態勢稽核 | [github](https://github.com/nccgroup/ScoutSuite) |
| **Pacu** | AWS 攻擊框架（授權測試） | [github](https://github.com/RhinoSecurityLabs/pacu) |
| **cloudsplaining** | IAM 策略過度授權分析 | [github](https://github.com/salesforce/cloudsplaining) |
| **CloudTrail / GuardDuty** | 稽核日誌與威脅偵測（防守） | — |

## SOP（自有帳號稽核）

```
1. 態勢：prowler 全帳號掃，看 CIS 落差與公開資源
2. IAM：cloudsplaining 找過度授權與自我提權路徑
3. 暴露：找公開 S3、未輪替金鑰、對外資源
4. 強化：強制 IMDSv2、最小權限、SCP 護欄、開 GuardDuty/CloudTrail
5. 攻防驗證：Pacu 在授權下模擬列舉/提權，修掉路徑
```

## 深入 / Go deeper

- [AWS CIS Benchmark](https://www.cisecurity.org/benchmark/amazon_web_services)
- [HackTricks Cloud – AWS](https://cloud.hacktricks.wiki/)
