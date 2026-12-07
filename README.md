# 資安工具與 CTF 作戰手冊 / Security Tools & CTF Playbook

> 一份以 **CTF 實戰** 為主、涵蓋 **紅隊／藍隊**、各面向 **SOP**、**ISO 27001／CVE** 與台灣資安競賽（AIS3、金盾獎、神盾盃、My First CTF）準備方向的整理庫。
>
> A curated, CTF-first knowledge base covering **red team / blue team**, operational **SOPs**, **ISO 27001 / CVE** vulnerability management, and prep for Taiwan security competitions.

---

## ⚠️ 合法使用聲明 / Legal Use — 先讀這段

**本專案僅供教育、CTF 競賽、「取得書面授權」的滲透測試，以及防禦研究使用。**
This repository is for education, CTF, **authorized** penetration testing, and defensive research only.

- 對**不屬於你、也沒有書面授權**的系統進行掃描、入侵或攻擊，在台灣違反**《中華民國刑法》第 36 章 妨害電腦使用罪（第 358～363 條）**，可處徒刑，**出於好意也一樣違法**。
- 發現他人系統有漏洞，**不要自行掃描或驗證**，請走**負責任揭露**：透過 [TWCERT/CC](https://www.twcert.org.tw/) 或廠商官方管道私下通報。詳見 [`compliance/responsible-disclosure.md`](compliance/responsible-disclosure.md)。
- 完整條款見 [`DISCLAIMER.md`](DISCLAIMER.md)。使用本庫即代表你同意自負法律責任。

> Never scan, access, or attack systems you do not own or lack **written authorization** for. In Taiwan this violates the Criminal Code (Computer Crimes, Art. 358–363) — good intentions are no defense. Report found vulnerabilities only through responsible disclosure.

---

## 📂 目錄 / Table of Contents

| 區塊 Section | 內容 Contents |
|---|---|
| 🎯 [`ctf/`](ctf/) | **主力**：CTF 六大類題型（Web / Pwn / Reverse / Crypto / Forensics / Misc）工具 + 速查表 |
| 🔴 [`red-team/`](red-team/) | 紅隊：偵查、初始入侵、提權、橫向移動、C2、對照 MITRE ATT&CK |
| 🔵 [`blue-team/`](blue-team/) | 藍隊：偵測、SIEM、IDS/IPS、DFIR、系統強化、威脅情資 |
| 🧰 [`tools/`](tools/) | 工具清單：虛擬機、逆向、Web 分析、注入、封包、匿名/隱藏 IP |
| 📋 [`sop/`](sop/) | 標準流程：逆向 SOP、Web 攻擊 SOP、攔封包 SOP、滲透測試方法論、CTF 解題流程 |
| 📜 [`compliance/`](compliance/) | ISO 27001 對照、CVE 追蹤與漏洞管理、負責任揭露流程 |
| 🏆 [`exams/`](exams/) | 台灣競賽/考試：AIS3、My First CTF、金盾獎、神盾盃 準備方向 |

---

## 🚀 快速開始 / Quick Start

1. **建環境**：裝一套攻擊發行版（[Kali](https://www.kali.org/) 或 [Parrot](https://www.parrotsec.org/)）在虛擬機裡，逆向另外開 [FLARE-VM](https://github.com/mandiant/flare-vm)（Windows）或 [REMnux](https://remnux.org/)（Linux）。見 [`tools/virtualization.md`](tools/virtualization.md)。
2. **打 CTF**：從 [`ctf/README.md`](ctf/README.md) 的流程開始，照題型挑工具。
3. **學方法**：解不出來時回去看 [`sop/`](sop/) 的方法論，不要只試工具。
4. **備賽**：看 [`exams/`](exams/) 對應你要報名的競賽。

---

## 🧭 怎麼使用這份整理 / How to use

- **工具是手段，方法才是核心**：每個 `sop/` 檔都是「遇到這類題／這種目標，先做什麼、再做什麼」的流程。先想流程，再挑工具。
- **想深入某一類**：每個檔案底部都有「深入 / Go deeper」連到上游大型清單，這份庫是入口，不是全集。
- **保持合法**：任何「主動對外」的動作（掃描、連線、測試）前，先確認你**擁有或已被書面授權**。

---

## 🙏 來源與致謝 / Credits & Sources

本庫站在這些公開整理的肩膀上，深入請直接看原始清單：
This base builds on these public curations — go to the originals for depth:

- [Hack-with-Github / Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking) — 總索引
- [enaqx / awesome-pentest](https://github.com/enaqx/awesome-pentest) — 滲透測試
- [apsdehal / awesome-ctf](https://github.com/apsdehal/awesome-ctf) — CTF 工具
- [infosecn1nja / Red-Teaming-Toolkit](https://github.com/infosecn1nja/Red-Teaming-Toolkit) — 紅隊
- [fabacab / awesome-cybersecurity-blueteam](https://github.com/fabacab/awesome-cybersecurity-blueteam) — 藍隊
- [OWASP Web Security Testing Guide (WSTG)](https://owasp.org/www-project-web-security-testing-guide/) — Web 測試
- [HackTricks](https://book.hacktricks.xyz/) — 攻擊方法大全
- [MITRE ATT&CK](https://attack.mitre.org/) — 攻擊戰術框架
- [PTES](http://www.pentest-standard.org/) — 滲透測試執行標準

---

## 📄 授權 / License

本庫**原創文件**採 [CC BY-SA 4.0](LICENSE)。所列工具與引用清單各自保有其原授權。
Original documentation under CC BY-SA 4.0; listed tools and referenced lists retain their own licenses.

> 整理用途：個人學習與競賽備戰。This is a personal study & competition-prep collection.
