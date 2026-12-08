# 📜 合規、CVE 與漏洞管理 / Compliance, CVE & Vulnerability Management

把「找漏洞、修漏洞、管風險」做成制度化的那一塊。也是你問的「找出沒修補的漏洞、提醒更新」的**合法版本**所在。

| 檔案 | 內容 |
|---|---|
| [`iso27001.md`](iso27001.md) | ISO 27001 / 27002 資安管理制度（ISMS）、Annex A 控制、台灣法規對照 |
| [`cve-vulnerability-mgmt.md`](cve-vulnerability-mgmt.md) | CVE / CWE / CVSS、NVD / KEV / EPSS、漏洞管理生命週期、**監控自有資產** |
| [`responsible-disclosure.md`](responsible-disclosure.md) | 發現他人漏洞怎麼**合法通報**（TWCERT/CC、協調式揭露） |
| [`taiwan-law.md`](taiwan-law.md) | 台灣法規：刑法妨害電腦使用罪章、資安法、個資法（合法邊界） |
| [`intl-regulations.md`](intl-regulations.md) | 國際：GDPR / NIS2 / CRA / DORA / PCI DSS 4.0.1 |
| [`risk-management.md`](risk-management.md) | 風險管理：NIST RMF / CSF 2.0 / ISO 27005 / FAIR |
| [`framework-crosswalk.md`](framework-crosswalk.md) | 框架對照：CSF 2.0 × ISO 27001 × CIS v8.1 |
| [`privacy-engineering.md`](privacy-engineering.md) | 隱私工程：去識別化、差分隱私、DPIA |
| [`security-awareness.md`](security-awareness.md) | 人因與資安意識：釣魚演練、安全文化 |
| [`bug-bounty.md`](bug-bounty.md) | 漏洞賞金與協同揭露實務（合法變現） |

## 一句話定位 / In one line

- **攻擊面**（紅隊/CTF）負責「找得到洞」；
- **這一區**負責「有系統地追洞、評風險、排修補」，並確保**對外的動作都在授權與法律內**。

## 「找出未修補漏洞並提醒」怎麼做才合法

| 情境 | 合法做法 |
|---|---|
| **你自己/公司的資產** | 訂閱 CVE 公告、對自有資產做授權掃描、排程修補（見 `cve-vulnerability-mgmt.md`） |
| **你被書面授權測試的目標** | 在授權範圍內掃描並回報給對方 |
| **第三方系統（你無授權）** | **不要自己掃**。若已知有漏洞，走 `responsible-disclosure.md` 經 TWCERT/CC 通報 |

> 主動去掃描不屬於你、也沒授權的系統「想提醒對方」，在台灣仍可能構成《刑法》妨害電腦使用罪，見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。
