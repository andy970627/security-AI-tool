# 資安工具與 CTF 作戰手冊 / Security Tools & CTF Playbook

> 一份以 **CTF 實戰** 為主、涵蓋 **紅隊／藍隊**、**企業攻防機制**、各面向 **SOP**、**ISO 27001／CVE** 與台灣資安競賽（AIS3、金盾獎、神盾盃、HITCON、My First CTF）準備方向的整理庫。
>
> A curated, CTF-first knowledge base covering **red / blue team**, **enterprise security**, operational **SOPs**, **ISO 27001 / CVE** vulnerability management, and prep for Taiwan security competitions.

---

## ⚠️ 合法使用聲明 / Legal Use — 先讀這段

**本專案僅供教育、CTF 競賽、「取得書面授權」的滲透測試，以及防禦研究使用。**
This repository is for education, CTF, **authorized** penetration testing, and defensive research only.

- 對**不屬於你、也沒有書面授權**的系統進行掃描、入侵或攻擊，在台灣違反**《中華民國刑法》第 36 章 妨害電腦使用罪（第 358～363 條）**，可處徒刑，**出於好意也一樣違法**。
- 發現他人系統有漏洞，**不要自行掃描或驗證**，請走**負責任揭露**：透過 [TWCERT/CC](https://www.twcert.org.tw/) 或廠商官方管道私下通報。詳見 [`compliance/responsible-disclosure.md`](compliance/responsible-disclosure.md)。
- 完整條款見 [`DISCLAIMER.md`](DISCLAIMER.md)。使用本庫即代表你同意自負法律責任。

> Never scan, access, or attack systems you do not own or lack **written authorization** for. In Taiwan this violates the Criminal Code (Computer Crimes, Art. 358–363) — good intentions are no defense.

---

## 📂 目錄 / Table of Contents

| 區塊 Section | 內容 Contents |
|---|---|
| 🎯 [`ctf/`](ctf/) | **主力**：CTF 六大類題型（Web / Pwn / Reverse / Crypto / Forensics / Misc）工具 + 速查表 |
| 🔴 [`red-team/`](red-team/) | 紅隊：偵查、初始入侵、提權、橫向移動、C2，對照 MITRE ATT&CK |
| 🔵 [`blue-team/`](blue-team/) | 藍隊：偵測、SIEM、IDS/IPS、DFIR、系統強化、威脅情資 |
| 🏢 [`enterprise/`](enterprise/) | **企業攻防**：防禦機制（SOC/EDR/SIEM/Zero Trust）＋攻擊測試（紅/紫隊、BAS、Bug Bounty） |
| ☁️ [`cloud/`](cloud/) | **雲端**：IAM/組態稽核（Prowler/ScoutSuite）、容器與 Kubernetes |
| 🧪 [`appsec/`](appsec/) | **應用安全**：AI/LLM（對應神盾盃）、API、行動、DevSecOps、供應鏈 |
| 🧰 [`tools/`](tools/) | 工具清單：虛擬機、逆向（含**低階基礎**）、Web 分析、注入、封包、匿名/隱藏 IP、OT/ICS、OSINT |
| 📋 [`sop/`](sop/) | 標準流程：逆向 SOP、**找漏洞/各平台 RE/程式分析**、Web 攻擊、攔封包、滲透方法論、DFIR、CTF 流程 |
| 📜 [`compliance/`](compliance/) | ISO 27001 對照、CVE 追蹤與漏洞管理、負責任揭露流程 |
| 📚 [`references/`](references/) | 一手來源與**國外學術論文**（逆向與漏洞發掘，8 類） |
| 🏆 [`exams/`](exams/) | 台灣競賽：AIS3、HITCON、金盾獎、神盾盃…＋**知識點/工具對應**＋**報名提醒系統** |
| 🏋️ [`labs/`](labs/) | **實務練習**：逆向 8 題自製練習（含提示分級、走查、解答腳本）＋外部進階路線 |
| 🎭 [`roles/`](roles/) | **多角色分工**：指揮官、紅/藍/紫隊、逆向研究、工具專家、法規合規角色卡＋交接卡＋RACI，附 Claude Code 子代理（`.claude/agents/`） |
| 🧵 [`network-track/`](network-track/) | **深度網路拆解專修 track**：把網路逐層逐欄位拆到底、手寫 parser、協定逆向、內網橫移機制、流量偵測（深度層＋自製練習，分批建置中） |
| 🏛️ [`architecture-review/`](architecture-review/) | **架構審查專修 track**：底層架構與寫法規範＋可操作審查清單與評分表，用來判讀任一專案的架構是否合理 |

> 🧭 **不知道從哪開始？** 頂層決策樹 [`SECURITY-PLAYBOOK.md`](SECURITY-PLAYBOOK.md) 依「我現在要做什麼」把你導到對的 SOP（攻／守／逆向分析三條鏈）。

---

## 🧩 用這份庫解決資安問題 / Solve problems with it

| 你想做的事 | 去哪裡 |
|---|---|
| 打某類 CTF 題 | [`ctf/`](ctf/) 對應題型 + [`sop/ctf-playbook.md`](sop/ctf-playbook.md) |
| 做一次授權滲透測試 | [`sop/pentest-methodology.md`](sop/pentest-methodology.md) + [`tools/`](tools/) + [`red-team/`](red-team/) |
| 分析可疑程式（逆向） | [`sop/reverse-engineering-sop.md`](sop/reverse-engineering-sop.md) + [`tools/reverse-engineering.md`](tools/reverse-engineering.md) + [`tools/virtualization.md`](tools/virtualization.md) |
| 打底層基礎（架構/ABI/記憶體/緩解） | [`tools/re-foundations.md`](tools/re-foundations.md) |
| 動手練逆向（8 題由淺到深） | [`labs/re/`](labs/re/) |
| 很深度地拆網路／逆向協定／看懂內網機制 | [`network-track/`](network-track/)（含手寫 parser 練習 [`network-track/labs/`](network-track/labs/)） |
| 判讀一個專案的架構合不合理 | [`architecture-review/`](architecture-review/)（規範＋審查清單與評分表） |
| 對 app/binary 找漏洞點（capstone） | [`sop/vuln-discovery-from-re-sop.md`](sop/vuln-discovery-from-re-sop.md) + [`sop/program-analysis-techniques.md`](sop/program-analysis-techniques.md) |
| 逆 Android / iOS / 韌體 | [`sop/android-re-sop.md`](sop/android-re-sop.md)、[`ios-re-sop.md`](sop/ios-re-sop.md)、[`firmware-re-sop.md`](sop/firmware-re-sop.md) |
| 找逆向/漏洞研究的論文依據 | [`references/re-papers.md`](references/re-papers.md) |
| 看懂一段流量 / pcap | [`sop/packet-capture-sop.md`](sop/packet-capture-sop.md) + [`ctf/forensics.md`](ctf/forensics.md) |
| 防守 / 偵測（藍隊） | [`blue-team/`](blue-team/) + [`enterprise/defense.md`](enterprise/defense.md) |
| 測自己組織的防線（授權） | [`enterprise/attack-testing.md`](enterprise/attack-testing.md) |
| 追蹤/修補已知漏洞（自有資產） | [`compliance/cve-vulnerability-mgmt.md`](compliance/cve-vulnerability-mgmt.md) |
| 合法通報他人系統的漏洞 | [`compliance/responsible-disclosure.md`](compliance/responsible-disclosure.md) |
| 打 AD 網域 / 提權 / 打進內網另一段 | [`red-team/active-directory.md`](red-team/active-directory.md)、[`privilege-escalation.md`](red-team/privilege-escalation.md)、[`lateral-movement.md`](red-team/lateral-movement.md) |
| 稽核/攻防自有雲端或 K8s | [`cloud/`](cloud/) |
| 測 API 或 AI/LLM 應用 | [`appsec/api-security.md`](appsec/api-security.md)、[`appsec/ai-llm-security.md`](appsec/ai-llm-security.md) |
| 被駭後查證與善後 | [`sop/dfir-sop.md`](sop/dfir-sop.md) + [`blue-team/dfir.md`](blue-team/dfir.md) |
| 分析可疑樣本（惡意程式） | [`blue-team/malware-analysis.md`](blue-team/malware-analysis.md) |
| 評估工控 OT/ICS（模擬器） | [`tools/ot-ics.md`](tools/ot-ics.md) |
| 公開情報蒐集（OSINT） | [`tools/osint.md`](tools/osint.md) |
| 準備某個比賽 | [`exams/`](exams/) + [`exams/knowledge-tool-map.md`](exams/knowledge-tool-map.md) |
| 多角色分工（紅/藍/紫隊、指揮官，含 Claude 子代理） | [`roles/`](roles/) |

> 📊 **完整能力覆蓋清單（能力 × 狀態 × 對應檔 × 對應競賽）見 [`CAPABILITY-MATRIX.md`](CAPABILITY-MATRIX.md)。**

---

## 🚀 快速開始 / Quick Start

1. **建環境**：裝一套攻擊發行版（[Kali](https://www.kali.org/) 或 [Parrot](https://www.parrotsec.org/)）在虛擬機裡，逆向另開 [FLARE-VM](https://github.com/mandiant/flare-vm) 或 [REMnux](https://remnux.org/)。見 [`tools/virtualization.md`](tools/virtualization.md)。
2. **打 CTF**：從 [`ctf/README.md`](ctf/README.md) 的流程開始，照題型挑工具。
3. **學方法**：解不出來回去看 [`sop/`](sop/) 的方法論。
4. **備賽**：看 [`exams/`](exams/) 對應你要報名的競賽；報名截止提醒見 [`exams/reminders.md`](exams/reminders.md)。

---

## 🧭 怎麼使用這份整理 / How to use

- **工具是手段，方法才是核心**：先想流程（[`sop/`](sop/)），再挑工具（[`tools/`](tools/)）。
- **想深入某一類**：每個檔底部都有「深入 / Go deeper」連到上游大型清單。
- **保持合法**：任何「主動對外」的動作前，先確認你**擁有或已被書面授權**。

---

## 🙏 來源與致謝 / Credits & Sources

本庫站在這些公開整理的肩膀上，深入請直接看原始清單：

- [Hack-with-Github / Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking) · [enaqx / awesome-pentest](https://github.com/enaqx/awesome-pentest)
- [apsdehal / awesome-ctf](https://github.com/apsdehal/awesome-ctf) · [infosecn1nja / Red-Teaming-Toolkit](https://github.com/infosecn1nja/Red-Teaming-Toolkit)
- [fabacab / awesome-cybersecurity-blueteam](https://github.com/fabacab/awesome-cybersecurity-blueteam)
- [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/) · [HackTricks](https://book.hacktricks.xyz/) · [MITRE ATT&CK](https://attack.mitre.org/) · [PTES](http://www.pentest-standard.org/)

---

## 📄 授權 / License

本庫**原創文件**採 [CC BY-SA 4.0](LICENSE)。所列工具與引用清單各自保有其原授權。

> 整理用途：個人學習與競賽備戰。This is a personal study & competition-prep collection.
