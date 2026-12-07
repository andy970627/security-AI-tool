# 🏢 企業資安攻防機制 / Enterprise Security

真實企業怎麼**防守**、又怎麼**主動測試自己的防守**。這一區把 CTF/紅藍隊技能接到產業實務——也是「未來用這份庫解決各項資安問題」的落點。

| 檔案 | 內容 |
|---|---|
| [`defense.md`](defense.md) | 企業**防禦**機制：縱深防禦各層（IAM、網路、端點、SIEM/SOC、SOAR、DLP、IR…） |
| [`attack-testing.md`](attack-testing.md) | 企業**攻擊測試**機制：弱掃、滲透測試、紅隊、紫隊、BAS、對手模擬、Bug Bounty |

## 攻與防怎麼合起來 / Attack ↔ Defense loop

```
   攻擊測試（紅/紫隊、BAS）找出破口
            │  發現
            ▼
   防禦機制（SOC/EDR/SIEM）偵測並修補
            │  驗證
            ▼
   再測一次 → 持續循環（continuous validation）
```

- **藍隊**建防線、**紅隊**驗證它擋不擋得住、**紫隊**讓兩邊即時對帳一起變強。
- 全部對照 [MITRE ATT&CK](https://attack.mitre.org/)（攻擊技術）與 [MITRE D3FEND](https://d3fend.mitre.org/)（防禦對策）講同一種語言。

## 你的 CTF 技能怎麼用在企業 / From CTF to enterprise

| CTF / 競賽練到的 | 企業對應職能 |
|---|---|
| Web/Pwn/Reverse 攻擊 | 滲透測試員、紅隊、漏洞研究 |
| Forensics / 鑑識 | DFIR、SOC 分析師 |
| 攻防賽（守服務） | 藍隊、SOC、事件回應 |
| 漏洞管理 / CVE | 弱點管理、產品資安 |

## 治理框架 / Governance frameworks

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)（識別/保護/偵測/回應/復原）
- [CIS Controls](https://www.cisecurity.org/controls) · [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
- [ISO/IEC 27001](../compliance/iso27001.md)（ISMS，見 compliance 區）
- [MITRE ATT&CK](https://attack.mitre.org/) / [D3FEND](https://d3fend.mitre.org/)

> ⚠️ 攻擊測試一律需**書面授權**與交戰規則（RoE），見 [`../DISCLAIMER.md`](../DISCLAIMER.md) 與 [`attack-testing.md`](attack-testing.md)。
