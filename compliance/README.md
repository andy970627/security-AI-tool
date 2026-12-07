# 📜 合規、CVE 與漏洞管理 / Compliance, CVE & Vulnerability Management

把「找漏洞、修漏洞、管風險」做成制度化的那一塊。也是你問的「找出沒修補的漏洞、提醒更新」的**合法版本**所在。

| 檔案 | 內容 |
|---|---|
| [`iso27001.md`](iso27001.md) | ISO 27001 / 27002 資安管理制度（ISMS）、Annex A 控制、台灣法規對照 |
| [`cve-vulnerability-mgmt.md`](cve-vulnerability-mgmt.md) | CVE / CWE / CVSS、NVD / KEV / EPSS、漏洞管理生命週期、**監控自有資產** |
| [`responsible-disclosure.md`](responsible-disclosure.md) | 發現他人漏洞怎麼**合法通報**（TWCERT/CC、協調式揭露） |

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
