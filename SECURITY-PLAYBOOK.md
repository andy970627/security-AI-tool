# 整體資安作戰手冊 / Security Playbook（決策樹 master）

> **一張圖找到「現在該走哪條 SOP」。** 這頁只做導航與串接，細節全在各 SOP。能力全景見 [`CAPABILITY-MATRIX.md`](CAPABILITY-MATRIX.md)；合法前提見 [`DISCLAIMER.md`](DISCLAIMER.md)——任何主動對外行為都需**擁有或書面授權**，野外漏洞走 [`compliance/responsible-disclosure.md`](compliance/responsible-disclosure.md)。

## 我現在要做什麼？ / Start here

| 我要… | 走這條 |
|---|---|
| 打一場 CTF | [攻方鏈](#攻方鏈--offense) 的對應題型＋[`sop/ctf-playbook.md`](sop/ctf-playbook.md) |
| 做一次授權滲透測試 | [攻方鏈](#攻方鏈--offense) 全流程 |
| 逆向一個程式 / app 找漏洞 | [逆向/分析鏈](#逆向分析鏈--reverse--analysis) |
| 防守 / 被駭後處理 | [守方鏈](#守方鏈--defense) |
| 驗證自己組織的防線 | [`enterprise/attack-testing.md`](enterprise/attack-testing.md)（紫隊/BAS） |
| 備某個競賽 | [`exams/knowledge-tool-map.md`](exams/knowledge-tool-map.md) |
| 多人／多角色分工（紅/藍/紫隊、指揮） | [角色分工](#角色分工--roles)＋[`roles/README.md`](roles/README.md) |
| 很深度地拆解網路／逆向協定／看懂內網機制 | [深度網路拆解 track](network-track/README.md)（封包逐欄位、手寫 parser、協定逆向、橫移機制、流量偵測） |
| 判讀一個專案的架構合不合理（安全架構審查） | [架構審查 track](architecture-review/README.md)（底層架構規範＋可操作審查清單與評分表） |

---

## 攻方鏈 / Offense（授權滲透 / 紅隊 / CTF 攻防）

方法論總綱見 [`sop/pentest-methodology.md`](sop/pentest-methodology.md)（PTES）；對照 [MITRE ATT&CK](https://attack.mitre.org/)。

```
0. 授權與範圍（RoE）── 沒授權不做，見 DISCLAIMER
0b. OPSEC 自查 ─────→ tools/opsec.md（演練前評估自己匿蹤/會否被溯源）
1. 偵查 Recon ───────→ sop/osint-sop.md、tools/osint.md（被動/公開）
1b. 初始入侵 ───────→ red-team/initial-access.md（社交工程/釣魚/AiTM，授權內）
2. 列舉 Enumeration ─→ red-team/enumeration.md（服務/版本/帳號）
3. 找破口 ──────────→ Web: ctf/web.md + sop/web-attack-sop.md
                       Web 進階(身分/走私): appsec/web-advanced-auth.md
                       行動 App: appsec/mobile.md｜智能合約: appsec/web3.md
                       密碼學誤用: appsec/crypto-weaknesses.md
                       API/雲/容器: appsec/、cloud/（AWS/GCP/Azure 分檔）
                       網路設備/VPN: tools/network-devices.md
                       無線/實體/硬體: tools/wireless.md、bluetooth-rf-sdr.md、physical-rfid.md、hardware-sidechannel.md
                       二進位/app 漏洞: 逆向/分析鏈 ↓
4. 利用 Exploit ────→ ctf/pwn.md（記憶體利用）、tools/injection.md
                       進階(kernel/瀏覽器/逃逸): red-team/advanced-exploitation.md、tools/virtualization-escape.md
5. 提權 PrivEsc ────→ red-team/privilege-escalation.md
6. 橫向 Lateral ────→ red-team/lateral-movement.md（pivoting）
                       AD: red-team/active-directory.md
                       憑證: red-team/credential-attacks.md
                       封包/機制深度: network-track/（Kerberos票據、relay、pivot 的流量視角）
7. 後滲透 / C2 ─────→ red-team/c2-post-exploitation.md（規避僅概念＋偵測: red-team/evasion.md）
8. 報告 Report ────→ sop/report-template.md（CVSS v4.0、修補建議）
```

---

## 守方鏈 / Defense（藍隊 / 事件回應）

企業縱深防禦總覽見 [`enterprise/defense.md`](enterprise/defense.md)；藍隊基礎見 [`blue-team/README.md`](blue-team/README.md)。

```
0. 身分與架構 ────→ blue-team/iam-defense.md（身分邊界）、zero-trust.md（NIST 800-207）
1. 預防/強化 ──────→ enterprise/defense.md、blue-team/hardening.md（CIS/STIG）、compliance/
2. 情資驅動 ──────→ blue-team/cti.md（STIX/TAXII、ATT&CK 對應缺口）
3. 偵測/獵捕 ──────→ blue-team/threat-hunting.md、soc-siem.md（SIEM/偵測工程/分流）
                       網路流量深度: network-track/（NetFlow/Zeek/Suricata、C2 beacon、JA3/JA4）
4. 欺敵補強 ──────→ blue-team/deception.md（蜜罐/honeytoken，高信度告警）
5. 事件回應 IR ───→ sop/dfir-sop.md + blue-team/dfir.md（NIST 800-61 r3 / CSF 2.0）
6. 自動化回應 ────→ blue-team/soar.md（playbook，破壞性動作設人工關卡）
7. 惡意程式分析 ──→ blue-team/malware-analysis.md + sop/malware-analysis-sop.md
8. 鑑識 ──────────→ sop/forensics-extended.md（雲/行動/證據保全）
9. 復原/韌性 ─────→ blue-team/ransomware-recovery.md（3-2-1-1-0、BCP/DR）
10. 情資/修補回饋 ─→ compliance/cve-vulnerability-mgmt.md、blue-team/email-security.md（入口防護）
```

---

## 逆向/分析鏈 / Reverse & Analysis

先打地基，再按目標類型取得/載入，最後走漏洞發掘管線。

```
地基 ─────────────→ tools/re-foundations.md（架構/呼叫慣例/記憶體/緩解）
通用流程 ─────────→ sop/reverse-engineering-sop.md（triage→靜態→動態→重建）
依目標類型取得：
  原生 ELF/PE ────→ 直接
  Android ────────→ sop/android-re-sop.md
  iOS ────────────→ sop/ios-re-sop.md
  韌體/IoT ───────→ sop/firmware-re-sop.md（工控另見 tools/ot-ics.md）
  惡意程式 ───────→ sop/malware-analysis-sop.md
找漏洞 capstone ──→ sop/vuln-discovery-from-re-sop.md
                    （攻擊面→危險 sink→污點→可達→實驗室 PoC→揭露）
技術工具箱 ───────→ sop/program-analysis-techniques.md、tools/fuzzing.md
                    （污點/符號執行/fuzzing/相似度/模擬/LLM 輔助）
論文依據 ─────────→ references/re-papers.md
實務練習 ─────────→ labs/re/（8 題自製＋外部進階路線）
```

---

## 角色分工 / Roles

同一個任務拆給不同角色，各走上面一條鏈，用統一交接卡串起來。詳見 [`roles/README.md`](roles/README.md)（Claude Code 子代理在 `.claude/agents/`）。

```
指揮官 ──→ 授權/RoE、分派 ············ roles/commander.md
紅隊 ────→ 攻方鏈，產出攻擊紀錄 ······ roles/red-team.md
紫隊 ────→ 攻擊紀錄 × 告警對帳 ········ roles/purple-team.md
藍隊 ────→ 守方鏈，補規則與重測 ······ roles/blue-team.md
逆向研究 ─→ 逆向/分析鏈，產出漏洞或 IOC ···· roles/re-researcher.md（練習 labs/re/）
工具專家 ─→ 選型、驗證來源、維護環境 ········ roles/tool-specialist.md
法規合規 ─→ 授權審查、通報判斷、揭露 ········ roles/compliance-officer.md
```

---

## 貫穿全程的原則 / Cross-cutting

- **合法第一**：主動對外動作前確認擁有或書面授權；法律邊界見 [`compliance/taiwan-law.md`](compliance/taiwan-law.md)；野外漏洞 → [負責任揭露](compliance/responsible-disclosure.md)、[賞金](compliance/bug-bounty.md)。
- **先流程、後工具**：卡住時回來看這張圖與對應 SOP，別亂試工具。
- **先建模、後動手**：設計或規劃攻防前先做威脅建模（[`sop/threat-modeling.md`](sop/threat-modeling.md)）；開發面安全見 [`appsec/secure-coding.md`](appsec/secure-coding.md)、[`appsec/devsecops.md`](appsec/devsecops.md)、[`appsec/supply-chain.md`](appsec/supply-chain.md)。要判讀一個專案的架構是否合理（分層/邊界/機密/相依等結構層面）見 [`architecture-review/`](architecture-review/README.md)。
- **留紀錄**：指令、時間、結果——給報告與藍隊對帳用。
- **實驗室隔離**：惡意樣本與高風險操作一律在隔離 VM，見 [`tools/virtualization.md`](tools/virtualization.md)。
- **能力現況**：哪些已建、哪些待補，見 [`CAPABILITY-MATRIX.md`](CAPABILITY-MATRIX.md)。
