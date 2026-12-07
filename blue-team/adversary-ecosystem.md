# 對手與網路犯罪生態 / Adversaries & Cybercrime Ecosystem

> 了解「誰在打、怎麼運作」是威脅情資與威脅建模的基礎。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。情資流程見 [`cti.md`](cti.md)。

防禦要知道對手長什麼樣。對手不是單一駭客，而是分工的生態：國家級 APT、勒索產業鏈、初始存取掮客（IAB）。

## 對手類型 / Threat actors

| 類型 | 動機 | 特徵 |
|---|---|---|
| **國家級 APT** | 情報、破壞、地緣 | 資源多、長期潛伏、客製工具 |
| **勒索集團** | 金錢 | 雙重勒索（加密＋外洩威脅）、RaaS |
| **駭客行動主義** | 意識形態 | 洩密、毀損、DDoS |
| **內部威脅** | 不滿/利益/疏忽 | 已有存取，最難防 |
| **組織犯罪** | 金錢 | 詐騙、洗錢、盜卡 |

## 勒索產業鏈 / Ransomware economy

```
初始存取掮客(IAB) → 賣入口給
勒索即服務(RaaS) 營運者 → 提供勒索程式與後台給
加盟者(affiliate) → 實際入侵、部署、談判
配套：洗錢、資料外洩網站、談判服務
```

> 這種分工讓技術門檻降低、規模擴大。防禦著力點：**切斷初始存取**（釣魚/VPN 設備/弱憑證）與**阻斷橫向與資料外洩**。

## 怎麼用於防禦 / Use for defense

- **對手畫像**：依產業/地緣判斷最可能的對手與其 TTP（接 ATT&CK）。
- **威脅情資**：追蹤相關團體的 IOC/TTP，優先防他們常用的技術（見 [`cti.md`](cti.md)）。
- **威脅建模**：把「誰會打我、怎麼打」放進設計（見 [`../sop/threat-modeling.md`](../sop/threat-modeling.md)）。

## 資源 / Resources

| 來源 | 說明 | 連結 |
|---|---|---|
| **MITRE ATT&CK Groups** | 已知對手團體與 TTP | [attack.mitre.org/groups](https://attack.mitre.org/groups/) |
| **CISA Advisories** | 政府威脅公告 | [cisa.gov](https://www.cisa.gov/news-events/cybersecurity-advisories) |
| **Ransomware.live / DFIR Report** | 勒索趨勢與真實案例 | [thedfirreport.com](https://thedfirreport.com/) |

## 深入 / Go deeper

- [MITRE ATT&CK Groups](https://attack.mitre.org/groups/)
- [ENISA Threat Landscape](https://www.enisa.europa.eu/topics/cyber-threats/threats-and-trends)
