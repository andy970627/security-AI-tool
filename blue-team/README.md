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
| **偵測工程** | 寫偵測規則 | [Sigma](https://github.com/SigmaHQ/sigma)、[YARA](https://github.com/VirusTotal/yara) |
| **威脅獵捕 Hunting** | 主動找潛伏威脅 | 對照 ATT&CK、假設驅動 |
| **事件回應 DFIR** | 處理與鑑識事件 | Volatility、Velociraptor、TheHive |
| **威脅情資 CTI** | 蒐集 IOC/對手情報 | MISP、OpenCTI |
| **弱點管理** | 修補漏洞 | 見 [`../compliance/cve-vulnerability-mgmt.md`](../compliance/cve-vulnerability-mgmt.md) |

## 偵測邏輯 / Detection mindset

1. **知道正常長怎樣**（baseline），異常才看得出來。
2. **對照 ATT&CK**：每個攻擊技術 → 對應可觀測的日誌/行為 → 寫成偵測規則。
3. **縱深防禦**：一層被突破還有下一層（邊界、網段、端點、身分、資料）。
4. **假設已被入侵**（assume breach）：重點放在**快速偵測與回應**，不只防堵。

## 事件回應流程 / IR（NIST SP 800-61）

準備 → 偵測與分析 → 遏制 → 根除 → 復原 → 事後檢討。

## 常用開源 / Key open-source

| 工具 | 用途 | 連結 |
|---|---|---|
| **Wazuh** | SIEM + EDR | [wazuh.com](https://wazuh.com/) |
| **Suricata** | IDS/IPS | [suricata.io](https://suricata.io/) |
| **Zeek** | 網路監控 | [zeek.org](https://zeek.org/) |
| **Sigma** | 通用偵測規則格式 | [github](https://github.com/SigmaHQ/sigma) |
| **MISP** | 威脅情資共享 | [misp-project.org](https://www.misp-project.org/) |
| **Velociraptor** | 端點鑑識/獵捕 | [github](https://github.com/Velocidex/velociraptor) |

## 深入 / Go deeper

- [fabacab / awesome-cybersecurity-blueteam](https://github.com/fabacab/awesome-cybersecurity-blueteam)
- [MITRE D3FEND](https://d3fend.mitre.org/) · [CIS Controls](https://www.cisecurity.org/controls)
