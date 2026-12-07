# 企業攻擊測試機制 / Offensive Security Testing

企業主動用「攻擊」來驗證防禦有沒有效。**全部需書面授權與交戰規則（RoE）**（見 [`../DISCLAIMER.md`](../DISCLAIMER.md)）。紅隊基礎見 [`../red-team/README.md`](../red-team/README.md)、方法論見 [`../sop/pentest-methodology.md`](../sop/pentest-methodology.md)。

## 測試型態（由淺到深）/ Types

| 型態 | 做什麼 | 特點 |
|---|---|---|
| **弱點評估 VA** | 掃描列出已知弱點 | 廣、自動化、不深入利用 |
| **滲透測試 PT** | 實際利用弱點、示範影響 | 分外部/內部/Web/行動/無線 |
| **紅隊 Red Team** | 模擬特定對手、目標導向、隱匿 | 測「能不能達成 + 藍隊發不發現」 |
| **紫隊 Purple Team** | 紅藍同桌、即時回饋 | 攻防協作、持續改善偵測 |
| **BAS（攻擊模擬）** | 自動化、持續重放攻擊技術 | 驗證偵測/阻擋是否退化 |
| **對手模擬 Adversary Emulation** | 照 ATT&CK 重現某 APT 全鏈 | 威脅情資驅動 |
| **Bug Bounty / VDP** | 開放外部研究者找洞（事先授權） | 群眾外包、持續 |

## BAS / 對手模擬工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **MITRE Caldera** | 自動化對手模擬框架（多階段） | [github](https://github.com/mitre/caldera) |
| **Atomic Red Team** | 對照 ATT&CK 的**單技術點**小測試 | [github](https://github.com/redcanaryco/atomic-red-team) |
| **Infection Monkey** | 開源 BAS，模擬橫向移動/破口 | [github](https://github.com/guardicore/monkey) |
| **Metasploit** | 漏洞利用框架（PT 常用） | [metasploit.com](https://www.metasploit.com/) |
| **Prowler / ScoutSuite** | 雲端組態稽核 | [Prowler](https://github.com/prowler-cloud/prowler) · [ScoutSuite](https://github.com/nccgroup/ScoutSuite) |
| **CIS-CAT / Lynis** | 主機組態基準稽核 | [Lynis](https://cisofy.com/lynis/) |

> 搭配用：**Atomic Red Team** 做快速、細顆粒的技術點驗證；**Caldera** 測 SOC 擋不擋得住一整串多階段入侵。

## 持續驗證循環 / Continuous validation

```
照 ATT&CK 選技術 → BAS/紅隊執行 → 看藍隊有沒有偵測/阻擋
      → 補偵測規則或修補 → 重跑驗證 → 循環
```

這就是紫隊的精神：不是一次性測完就算，而是**持續**確保防線沒退化。

## 交戰規則 / Rules of Engagement（必備）

授權書要寫清楚：標的、時間窗、允許手法（可否釣魚/DoS）、緊急聯絡、資料處理、是否可提權/橫向。沒授權不做。

## 你的 CTF 技能怎麼接 / From CTF

CTF 的 Web/Pwn/Reverse → 滲透測試與紅隊；攻防賽守服務 → 紫隊/藍隊驗證。企業端多了**流程、授權、報告、持續性**。

## 深入 / Go deeper

- [infosecn1nja / Red-Teaming-Toolkit](https://github.com/infosecn1nja/Red-Teaming-Toolkit)
- [MITRE ATT&CK](https://attack.mitre.org/) · [Caldera 文件](https://caldera.readthedocs.io/)
