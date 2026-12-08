# GCP 安全 / Google Cloud Security

> **僅限自有專案或書面授權。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。雲端總覽見 [`README.md`](README.md)。

GCP 攻防重點：**IAM 繼承與服務帳號**、OAuth 範圍、中繼資料伺服器。

## 高風險面向 / Key risks

| 面向 | 說明 |
|---|---|
| **服務帳號濫用** | actAs/權限借用、金鑰外洩、過寬角色 |
| **IAM 繼承** | 組織→資料夾→專案的權限向下繼承，易過授權 |
| **metadata server** | SSRF 偷 token（`metadata.google.internal`） |
| **GCS bucket** | 公開/可列/可寫儲存桶 |
| **OAuth 範圍過寬** | token 能動的範圍超過必要 |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **ScoutSuite / Prowler** | 態勢稽核（含 GCP） | [prowler](https://github.com/prowler-cloud/prowler) |
| **GCPBucketBrute** | 找可列/可寫 GCS bucket | [github](https://github.com/RhinoSecurityLabs/GCPBucketBrute) |
| **Security Command Center** | GCP 原生威脅/態勢（防守） | — |

## SOP（自有專案稽核）

```
1. 態勢：ScoutSuite/Prowler 掃專案與組織層 IAM
2. 服務帳號：盤點、找過寬角色與可提權的 actAs 路徑、金鑰輪替
3. 暴露：GCPBucketBrute 找公開/可寫 bucket
4. 強化：最小權限、組織政策（Org Policy）、關閉預設服務帳號的廣泛權限
5. 偵測：開 Cloud Audit Logs、Security Command Center
```

## 深入 / Go deeper

- [GCP CIS Benchmark](https://www.cisecurity.org/benchmark/google_cloud_computing_platform)
- [HackTricks Cloud – GCP](https://cloud.hacktricks.wiki/)
