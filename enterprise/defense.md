# 企業防禦機制 / Enterprise Defense (Defense in Depth)

「縱深防禦」：一層被突破還有下一層。以下由外而內、由治理到回應。藍隊基礎見 [`../blue-team/README.md`](../blue-team/README.md)。

## 分層 / Layers

| 層 | 機制 | 說明 | 常見/開源工具 |
|---|---|---|---|
| **治理 GRC** | 政策、風險、合規 | ISO27001/NIST CSF、資產盤點 | — |
| **身分 IAM** | MFA、SSO、PAM、最小權限、**Zero Trust** | 「永不信任、始終驗證」 | Keycloak |
| **網路** | 防火牆/NGFW、網段切割、VPN、NAC、**WAF**、DDoS 防護 | 控制南北/東西向流量 | pfSense、OPNsense、ModSecurity |
| **端點** | EPP（防毒）、**EDR/XDR**、應用白名單、修補管理 | 端點行為監控與阻擋 | Wazuh、Velociraptor |
| **偵測 SOC** | **SIEM**、日誌集中、UEBA、威脅獵捕 | 關聯事件、找異常 | Wazuh、Elastic、Suricata、Zeek |
| **自動回應** | **SOAR** | 自動化處置劇本 | Shuffle、TheHive/Cortex |
| **資料** | **DLP**、加密、分類、**備份/DR** | 防外洩、可復原 | — |
| **郵件/網頁** | 郵件安全閘道、防釣魚、網頁過濾 | 擋最常見入口 | — |
| **弱點管理** | 弱掃、修補、SCA | 見 [`../compliance/cve-vulnerability-mgmt.md`](../compliance/cve-vulnerability-mgmt.md) | OpenVAS、Trivy、DefectDojo |
| **威脅情資 CTI** | IOC、對手情報 | 提早預警 | MISP、OpenCTI |
| **人員** | 資安意識訓練、釣魚演練 | 人是最常見破口 | GoPhish（授權內） |
| **事件回應 IR** | IR 計畫、演練 | NIST SP 800-61 Rev. 3 | TheHive、Velociraptor |

## 偵測工程 / Detection engineering

- 把每個 [ATT&CK](https://attack.mitre.org/) 技術 → 對應可觀測的日誌/行為 → 寫成偵測規則。
- 規則格式：[Sigma](https://github.com/SigmaHQ/sigma)（通用）、[YARA-X](https://github.com/VirusTotal/yara-x)（檔案/惡意樣本；取代維護模式的舊 YARA）。

## 事件回應流程 / IR（NIST SP 800-61 Rev. 3）

準備 → 偵測與分析 → 遏制 → 根除 → 復原 → 事後檢討；Rev. 3（2025-04）整合進 CSF 2.0 六功能。詳見 [`../sop/dfir-sop.md`](../sop/dfir-sop.md)。

## 開源堆疊範例 / Open-source blue stack

| 功能 | 工具 |
|---|---|
| SIEM + EDR | [Wazuh](https://wazuh.com/) |
| 網路 IDS | [Suricata](https://suricata.io/) · [Zeek](https://zeek.org/) |
| 端點鑑識/獵捕 | [Velociraptor](https://github.com/Velocidex/velociraptor) |
| 案件管理/SOAR | [TheHive / Cortex](https://github.com/TheHive-Project) |
| 威脅情資 | [MISP](https://www.misp-project.org/) |
| 弱點管理 | [OpenVAS](https://www.openvas.org/) · [DefectDojo](https://www.defectdojo.org/) |

## 深入 / Go deeper

- [fabacab / awesome-cybersecurity-blueteam](https://github.com/fabacab/awesome-cybersecurity-blueteam)
- [CIS Controls](https://www.cisecurity.org/controls) · [NIST CSF](https://www.nist.gov/cyberframework) · [MITRE D3FEND](https://d3fend.mitre.org/)
