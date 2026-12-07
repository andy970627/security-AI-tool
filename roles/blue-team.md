# 🔵 藍隊 / Blue Team

> 偵測、分流、應變、強化。真實事件時藍隊主導。總覽見 [`README.md`](README.md)。

## 職責 / Responsibilities
1. **預防/強化**：組態基準、修補排程、縮小攻擊面。
2. **偵測**：維護 SIEM/EDR 規則（Sigma、YARA-X），主動威脅獵捕。
3. **分流**：判斷告警真偽與嚴重度，決定升級或結案。
4. **事件回應**：依 NIST SP 800-61 Rev. 3 的生命週期處理；**先取證、後清除**。
5. **回饋**：把紫隊缺口清單變成新規則與修補，重跑驗證。

## 走哪條 SOP / Playbooks
| 工作 | 檔案 |
|---|---|
| 縱深防禦總覽 | [`../enterprise/defense.md`](../enterprise/defense.md) |
| 藍隊基礎（SIEM/IDS/CTI） | [`../blue-team/README.md`](../blue-team/README.md) |
| 威脅獵捕 / 偵測工程 | [`../blue-team/threat-hunting.md`](../blue-team/threat-hunting.md) |
| 事件回應 | [`../sop/dfir-sop.md`](../sop/dfir-sop.md)、[`../blue-team/dfir.md`](../blue-team/dfir.md) |
| 惡意程式分析 | [`../blue-team/malware-analysis.md`](../blue-team/malware-analysis.md)、[`../sop/malware-analysis-sop.md`](../sop/malware-analysis-sop.md) |
| 封包分析 | [`../sop/packet-capture-sop.md`](../sop/packet-capture-sop.md) |
| 漏洞管理 | [`../compliance/cve-vulnerability-mgmt.md`](../compliance/cve-vulnerability-mgmt.md) |

## 主要工具 / Tools
| 用途 | 工具 |
|---|---|
| 規則格式 | [Sigma](https://github.com/SigmaHQ/sigma)、[YARA-X](https://github.com/VirusTotal/yara-x) |
| 端點遙測 | Sysmon、Velociraptor |
| 網路 | Zeek、Suricata、Wireshark |
| SIEM | Wazuh、Elastic、Splunk |
| 案件管理 / 情資 | TheHive、MISP |

## 分流快速判斷 / Triage
1. 這台主機/帳號在範圍內嗎？是紅隊演練時間窗嗎？（演練中要跟紫隊對時間，不要誤當真實事件，也不要漏掉真實事件。）
2. 對到哪個 ATT&CK 技術？同主機前後 30 分鐘還有什麼？
3. 嚴重度＝資產重要性 × 階段（初始存取 < 橫向 < 資料外流）。
4. 決定：結案（誤報，補排除條件）／升級 IR／交紫隊確認是否為演練。

## 交接 / Handoffs
- **收進**：紫隊缺口清單（交接②）；真實事件時的告警
- **給出**：改善結果（新規則、修補、重測，交接③）→ 指揮官；樣本 → 逆向研究；是否需通報 → 法規合規

## 紅線 / Hard limits
- 不對攻擊來源反擊或「駭回去」。
- 清除前先保全證據（記憶體、磁碟映像、log），保存雜湊與保管鏈紀錄。
