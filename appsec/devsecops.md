# DevSecOps / 安全左移 / Security in CI/CD

> 把安全檢測自動化到開發管線。適用自有專案；對他人系統掃描需授權。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

DevSecOps＝把安全檢測嵌進 CI/CD，越早發現越便宜（shift-left，安全左移）。四類自動化檢測各補一個面向。

## 四類檢測 / The four scans

| 類別 | 測什麼 | 工具 |
|---|---|---|
| **SAST** 靜態 | 原始碼邏輯弱點（不跑程式） | Semgrep、CodeQL、SonarQube |
| **DAST** 動態 | 跑起來的 app 的行為弱點 | OWASP ZAP、Nuclei |
| **SCA** 組成分析 | 第三方相依的已知 CVE | Trivy、Grype、Dependabot、OSV-Scanner |
| **Secrets** 機密 | 誤commit 的金鑰/token | gitleaks、trufflehog |
| **IaC** 基礎設施即碼 | Terraform/K8s/Dockerfile 設定錯 | Trivy、Checkov、tfsec、kube-bench |

## 典型管線 / Pipeline（自有專案範例）

```yaml
# 概念示意（GitHub Actions / GitLab CI 皆可對應）
pre-commit:  gitleaks（擋機密）、lint
PR 階段:     semgrep（SAST）、trivy fs（SCA＋IaC）、osv-scanner
build:       容器映像掃描 trivy image
deploy 前:   ZAP baseline（DAST，打自家 staging）
持續:        Dependabot/Renovate 自動升級相依
```

## 原則 / Principles

- **擋 vs 警示**：高信度（機密外洩、Critical CVE）設為**擋**（fail build）；低信度設警示，避免疲勞。
- **基線化**：先掃一次建基線，只對「新增」問題擋，避免舊債卡住管線。
- **SBOM 併行**：建置時產生 SBOM（見 [`supply-chain.md`](supply-chain.md)），供事後比對新 CVE。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Semgrep** | SAST | [github](https://github.com/semgrep/semgrep) |
| **Trivy** | SCA＋IaC＋容器＋SBOM（一站） | [github](https://github.com/aquasecurity/trivy) |
| **OWASP ZAP** | DAST | [site](https://www.zaproxy.org/) |
| **gitleaks** | 機密掃描 | [github](https://github.com/gitleaks/gitleaks) |
| **OSV-Scanner** | 相依 CVE（Google OSV） | [github](https://github.com/google/osv-scanner) |

## 深入 / Go deeper

- [OWASP DevSecOps Guideline](https://owasp.org/www-project-devsecops-guideline/)
- [OWASP ZAP 文件](https://www.zaproxy.org/docs/)
