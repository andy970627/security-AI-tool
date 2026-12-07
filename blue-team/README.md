# 🔵 藍隊 / Blue Team

防守方：偵測、回應、強化、鑑識。懂紅隊怎麼打（[`../red-team/`](../red-team/)），才知道要防什麼、偵測什麼。

## 核心面向 / Domains

| 面向 | 做什麼 | 工具/標準 |
|---|---|---|
| **資產與盤點** | 知道自己有什麼才守得住 | CMDB、nmap 盤點 |
| **系統強化 Hardening** | 關閉不必要服務、安全設定 | [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)、Lynis |
| **日誌與 SIEM** | 集中蒐集/關聯事件 | Wazuh、Elastic (ELK)、Splunk |
| **入侵偵測 IDS/IPS** | 偵測/阻擋惡意流量 | Suricata、Snort、Zeek |
| **端點偵測 EDR** | 端點行為監控 | Wazuh、Velociraptor |
| **偵測工程** | 寫偵測規則 | [Sigma](https://github.com/SigmaHQ/sigma)、[YARA-X](https://github.com/VirusTotal/yara-x) |
| **威脅獵捕 Hunting** | 主動找潛伏威脅 | 對照 ATT&CK、假設驅動 |
| **事件回應 DFIR** | 處理與鑑識事件 | Volatility、Velociraptor、TheHive |
| **惡意程式分析** | 分析樣本、產偵測規則 | DIE、CAPA、CAPEv2、YARA-X |
| **威脅情資 CTI** | 蒐集 IOC/對手情報 | MISP、OpenCTI |
| **弱點管理** | 修補漏洞 | 見 [`../compliance/cve-vulnerability-mgmt.md`](../compliance/cve-vulnerability-mgmt.md) |

## 偵測邏輯 / Detection mindset

1. **知道正常長怎樣**（baseline），異常才看得出來。
2. **對照 ATT&CK**：每個攻擊技術 → 對應可觀測的日誌/行為 → 寫成偵測規則。
3. **縱深防禦**：一層被突破還有下一層（邊界、網段、端點、身分、資料）。
4. **假設已被入侵**（assume breach）：重點放在**快速偵測與回應**，不只防堵。

## 事件回應流程 / IR（NIST SP 800-61 Rev. 3）

準備 → 偵測與分析 → 遏制 → 根除 → 復原 → 事後檢討；Rev. 3（2025-04）已整合進 CSF 2.0 六功能。詳見 [`../sop/dfir-sop.md`](../sop/dfir-sop.md)。

## 常用開源 / Key open-source

| 工具 | 用途 | 連結 |
|---|---|---|
| **Wazuh** | SIEM + EDR | [wazuh.com](https://wazuh.com/) |
| **Suricata** | IDS/IPS | [suricata.io](https://suricata.io/) |
| **Zeek** | 網路監控 | [zeek.org](https://zeek.org/) |
| **Sigma** | 通用偵測規則格式 | [github](https://github.com/SigmaHQ/sigma) |
| **MISP** | 威脅情資共享 | [misp-project.org](https://www.misp-project.org/) |
| **Velociraptor** | 端點鑑識/獵捕 | [github](https://github.com/Velocidex/velociraptor) |

## 各主題深入 / Deep dives

| 主題 | 檔案 |
|---|---|
| DFIR（事件回應完整流程） | [`dfir.md`](dfir.md) ＋ [`../sop/dfir-sop.md`](../sop/dfir-sop.md) |
| 威脅獵捕與偵測工程 | [`threat-hunting.md`](threat-hunting.md) |
| 惡意程式分析 | [`malware-analysis.md`](malware-analysis.md) ＋ [`../sop/malware-analysis-sop.md`](../sop/malware-analysis-sop.md) |
| 威脅情資 CTI（完整版） | [`cti.md`](cti.md) |
| SOC / SIEM / 偵測工程 | [`soc-siem.md`](soc-siem.md) |
| SOAR 自動化回應 | [`soar.md`](soar.md) |
| 郵件安全（SPF/DKIM/DMARC/釣魚分析） | [`email-security.md`](email-security.md) |
| 身分與存取管理（防禦） | [`iam-defense.md`](iam-defense.md) |
| 系統強化（CIS/STIG） | [`hardening.md`](hardening.md) |
| 網路架構與零信任 | [`zero-trust.md`](zero-trust.md) |
| 欺敵與蜜罐 | [`deception.md`](deception.md) |
| 勒索復原與備援 BCP/DR | [`ransomware-recovery.md`](ransomware-recovery.md) |
| 延伸數位鑑識（雲/行動/證據保全） | [`../sop/forensics-extended.md`](../sop/forensics-extended.md) |
| 對手與網路犯罪生態 | [`adversary-ecosystem.md`](adversary-ecosystem.md) |
| 資訊操作與認知作戰分析（FIMI） | [`influence-ops.md`](influence-ops.md) |

企業防禦機制總覽見 [`../enterprise/defense.md`](../enterprise/defense.md)。

## 深入 / Go deeper

- [fabacab / awesome-cybersecurity-blueteam](https://github.com/fabacab/awesome-cybersecurity-blueteam)
- [MITRE D3FEND](https://d3fend.mitre.org/) · [CIS Controls](https://www.cisecurity.org/controls)
