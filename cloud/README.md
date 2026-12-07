# 雲端安全 / Cloud Security

> **僅稽核/測試你自己擁有或已獲書面授權的雲端帳號與資源。** 對他人雲端資產掃描或列舉同樣違法。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

雲端（AWS / Azure / GCP）的攻防重點不在主機漏洞，而在 **身分與權限錯誤設定（IAM）**、公開儲存桶、過度授權的角色、以及可被濫用的中繼資料服務。

| 檔案 | 內容 | 狀態 |
|---|---|---|
| 本檔 | 雲端 IAM/設定稽核與攻防總覽 | ✅ |
| [`container-k8s.md`](container-k8s.md) | 容器與 Kubernetes 安全 | ✅ |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Prowler** | 多雲組態與合規稽核（CIS/對應框架） | [github](https://github.com/prowler-cloud/prowler) |
| **ScoutSuite** | 多雲安全態勢稽核（報告式） | [github](https://github.com/nccgroup/ScoutSuite) |
| **Pacu** | AWS 攻擊框架（利用面，授權限定） | [github](https://github.com/RhinoSecurityLabs/pacu) |
| **pmapper** | AWS IAM 權限提升路徑分析 | [github](https://github.com/nccgroup/PMapper) |
| **AzureHound** | Azure/Entra ID 攻擊路徑蒐集（BloodHound 生態） | [github](https://github.com/SpecterOps/AzureHound) |
| **ROADtools** | Entra ID（Azure AD）列舉 | [github](https://github.com/dirkjanm/ROADtools) |

> AzureHound 已在 **SpecterOps** org。雲端稽核（Prowler/ScoutSuite）屬防禦面，可對自有帳號常態執行。

## 常見錯誤設定 / Common misconfigs

| 類別 | 例子 |
|---|---|
| 身分 IAM | 萬用 `*` 權限、可自我提權的角色、長期金鑰不輪替 |
| 儲存 | 公開 S3/Blob、可列舉的 bucket |
| 網路 | 對 0.0.0.0/0 開放的管理埠、過寬安全群組 |
| 中繼資料 | SSRF → 雲端 metadata（IMDSv1）取臨時憑證 |
| 日誌 | CloudTrail/Activity Log 未開或未集中 |

## SOP（防禦/授權攻防）

```
1. 盤點：對自有帳號跑 Prowler/ScoutSuite，產出錯誤設定與合規落差
2. 分析提權：pmapper 畫 IAM 權限路徑，找「誰能變成 admin」
3. 攻擊路徑（授權）：Pacu 針對特定錯誤設定驗證影響
4. Azure/Entra：AzureHound 蒐集 → BloodHound 看跨租戶/角色路徑
5. 修補：收斂權限、關 IMDSv1、關閉公開儲存、開啟集中日誌，重跑稽核
```

## 各雲深入 / Per-provider deep dives

| 雲 | 檔案 |
|---|---|
| AWS | [`aws.md`](aws.md) |
| GCP | [`gcp.md`](gcp.md) |
| Azure / Entra | [`azure.md`](azure.md) |
| 容器 / Kubernetes | [`container-k8s.md`](container-k8s.md) |

雲端鑑識見 [`../sop/forensics-extended.md`](../sop/forensics-extended.md)；虛擬化/沙箱逃逸見 [`../tools/virtualization-escape.md`](../tools/virtualization-escape.md)。

## 實驗室走查 / Lab walkthrough

- **CloudGoat**（Rhino Security 的 AWS 刻意脆弱情境）：[github](https://github.com/RhinoSecurityLabs/cloudgoat)；**sadcloud**（Terraform 佈署錯誤設定）：[github](https://github.com/nccgroup/sadcloud)。
- 練法：用你自己的測試帳號佈署 CloudGoat 一個情境，先用 Prowler 掃出問題，再用 Pacu 走一條提權路徑，最後修補並確認掃描轉綠。**用完立即拆除資源避免費用與暴露。**

## 深入 / Go deeper

- [HackTricks Cloud](https://cloud.hacktricks.xyz/)
- [AWS/Azure/GCP CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
