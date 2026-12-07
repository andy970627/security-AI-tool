# 供應鏈安全 / Software Supply Chain Security

> 攻擊者不打你，打你信任的東西：相依套件、建置管線、容器基底。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

近年重大事件（SolarWinds、XZ Utils 後門、npm/PyPI 惡意套件）都走供應鏈。防禦核心：**知道你用了什麼（SBOM）＋驗證它沒被竄改（簽章/來源證明）**。

## 攻擊手法 / Attack vectors

| 手法 | 說明 |
|---|---|
| **惡意套件** | 上傳偽裝套件到 npm/PyPI/crates |
| **拼寫搶註 Typosquatting** | `reqeusts` 混充 `requests` |
| **相依混淆 Dependency confusion** | 內部套件名被公開 registry 的同名高版本搶先 |
| **上游後門** | 合法套件被植入（如 XZ） |
| **建置管線汙染** | CI 憑證/快取被濫用注入惡意產物 |

## 防禦：SBOM 與來源證明 / SBOM & provenance

- **SBOM**（Software Bill of Materials，軟體物料清單）：列出所有相依與版本，格式 **SPDX / CycloneDX**。有了它，新 CVE 一出就能查「我有沒有受影響」。
- **簽章與來源證明**：用 **Sigstore/cosign** 對產物簽章；**SLSA**（Supply-chain Levels for Software Artifacts）框架定義建置來源可驗證等級。
- **鎖版本**：lockfile＋雜湊鎖定（pip hash、npm `--frozen-lockfile`），關閉自動抓最新。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Syft** | 產生 SBOM | [github](https://github.com/anchore/syft) |
| **Grype** | 用 SBOM 比對 CVE | [github](https://github.com/anchore/grype) |
| **Trivy** | SBOM＋漏洞＋設定（一站） | [github](https://github.com/aquasecurity/trivy) |
| **cosign（Sigstore）** | 產物簽章與驗章 | [github](https://github.com/sigstore/cosign) |
| **OSV-Scanner** | 相依漏洞查詢 | [github](https://github.com/google/osv-scanner) |

## SOP（自有專案）

```
1. 產 SBOM：syft dir:. -o cyclonedx-json > sbom.json
2. 掃漏洞：grype sbom:sbom.json（或 trivy）
3. 鎖定：用 lockfile＋雜湊，審查新增相依的來源與維護狀況
4. 簽章：cosign sign 容器映像；部署端 cosign verify
5. 持續：新 CVE 出 → 拿 SBOM 比對受影響範圍
```

## 深入 / Go deeper

- [SLSA 框架](https://slsa.dev/)
- [Sigstore](https://www.sigstore.dev/)
- [CISA SBOM](https://www.cisa.gov/sbom)
