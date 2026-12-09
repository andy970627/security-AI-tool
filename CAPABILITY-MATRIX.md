# 能力覆蓋矩陣 / Capability Matrix

> 這份庫「涵蓋到哪、還缺什麼」的全景圖。狀態：✅ 已有專檔｜🟡 概覽/片段｜⏳ 規劃中（Batch 2）。
> 最後更新：2026-12-07（Batch 7 冷門延伸，缺口全數補齊）。授權使用前提見 [`DISCLAIMER.md`](DISCLAIMER.md)。

## 一、既有核心能力（本任務前已建）

| 能力 | 狀態 | 檔案 | 競賽對應 |
|---|---|---|---|
| CTF Web | ✅ | [`ctf/web.md`](ctf/web.md) | AIS3/金盾/神盾/HITCON/pico |
| CTF Pwn（二進位利用） | ✅ | [`ctf/pwn.md`](ctf/pwn.md) | AIS3/HITCON/DEF CON |
| CTF Reverse（逆向） | ✅ | [`ctf/reverse.md`](ctf/reverse.md) | 全部 |
| CTF Crypto（密碼學） | ✅ | [`ctf/crypto.md`](ctf/crypto.md) | AIS3/金盾/神盾 |
| CTF Forensics（鑑識） | ✅ | [`ctf/forensics.md`](ctf/forensics.md) | 金盾/HITCON CR |
| CTF Misc | ✅ | [`ctf/misc.md`](ctf/misc.md) | 全部 |
| 紅隊總覽（ATT&CK） | ✅ | [`red-team/README.md`](red-team/README.md) | Hack the Tainan |
| 藍隊總覽（SIEM/IDS/DFIR/CTI） | ✅ | [`blue-team/README.md`](blue-team/README.md) | HITCON Cyber Range |
| 企業防禦（縱深防禦） | ✅ | [`enterprise/defense.md`](enterprise/defense.md) | — |
| 企業攻擊測試（紅/紫/BAS） | ✅ | [`enterprise/attack-testing.md`](enterprise/attack-testing.md) | — |
| 虛擬機/環境 | ✅ | [`tools/virtualization.md`](tools/virtualization.md) | 全部 |
| 逆向工具 | ✅ | [`tools/reverse-engineering.md`](tools/reverse-engineering.md) | 全部 |
| Web 分析工具 | ✅ | [`tools/web-analysis.md`](tools/web-analysis.md) | 全部 |
| 注入攻擊 | ✅ | [`tools/injection.md`](tools/injection.md) | Web 類 |
| 封包/網路 | ✅ | [`tools/network-packet.md`](tools/network-packet.md) | Forensics |
| 匿名/隱藏 IP | ✅ | [`tools/anonymity.md`](tools/anonymity.md) | — |
| 滲透方法論/各 SOP | ✅ | [`sop/`](sop/) | Hack the Tainan |
| ISO 27001 / CVE / 負責任揭露 | ✅ | [`compliance/`](compliance/) | — |
| 台灣競賽總表＋報名提醒 | ✅ | [`exams/`](exams/) | 全部 |

## 二、本次 Batch 1 新增（14 能力、✅）

| 能力 | 狀態 | 檔案 | 競賽對應 |
|---|---|---|---|
| AD 網域攻擊 | ✅ | [`red-team/active-directory.md`](red-team/active-directory.md) | Hack the Tainan、OSCP 類 |
| 服務列舉 | ✅ | [`red-team/enumeration.md`](red-team/enumeration.md) | 攻防賽通用 |
| 提權（Linux+Windows） | ✅ | [`red-team/privilege-escalation.md`](red-team/privilege-escalation.md) | 攻防賽通用 |
| 橫向移動 / pivoting | ✅ | [`red-team/lateral-movement.md`](red-team/lateral-movement.md) | Hack the Tainan |
| 密碼 / 憑證攻擊 | ✅ | [`red-team/credential-attacks.md`](red-team/credential-attacks.md) | 攻防賽通用 |
| C2 / 後滲透 | ✅ | [`red-team/c2-post-exploitation.md`](red-team/c2-post-exploitation.md) | 紅隊 |
| AI / LLM 安全 | ✅ | [`appsec/ai-llm-security.md`](appsec/ai-llm-security.md) | **神盾盃 AI** |
| API 安全 | ✅ | [`appsec/api-security.md`](appsec/api-security.md) | 現代 Web |
| 雲端安全 | ✅ | [`cloud/README.md`](cloud/README.md) | — |
| 容器 / Kubernetes | ✅ | [`cloud/container-k8s.md`](cloud/container-k8s.md) | — |
| DFIR 完整流程 | ✅ | [`blue-team/dfir.md`](blue-team/dfir.md) ＋ [`sop/dfir-sop.md`](sop/dfir-sop.md) | **HITCON Cyber Range** |
| 威脅獵捕 / 偵測工程 | ✅ | [`blue-team/threat-hunting.md`](blue-team/threat-hunting.md) | HITCON Cyber Range |
| 惡意程式分析 | ✅ | [`blue-team/malware-analysis.md`](blue-team/malware-analysis.md) ＋ [`sop/malware-analysis-sop.md`](sop/malware-analysis-sop.md) | HITCON CR、CTF Reverse |
| OT / ICS / SCADA | ✅ | [`tools/ot-ics.md`](tools/ot-ics.md) ＋ [`sop/ot-ics-sop.md`](sop/ot-ics-sop.md) | **神盾盃 國防/關基** |
| OSINT（整併） | ✅ | [`tools/osint.md`](tools/osint.md) ＋ [`sop/osint-sop.md`](sop/osint-sop.md) | CTF Misc |

## 三、逆向深化新增（RE deepening、✅）

> 把逆向從「CTF 解題」拉到「理解底層 code、對各種 app 找漏洞點」。原 CTF Reverse／逆向工具兩列仍 ✅，以下為新增深度能力。

| 能力 | 狀態 | 檔案 | 競賽對應 |
|---|---|---|---|
| 低階基礎＋學習梯（架構/ABI/記憶體/緩解） | ✅ | [`tools/re-foundations.md`](tools/re-foundations.md) | CTF Reverse/Pwn |
| 從逆向找漏洞（capstone 管線） | ✅ | [`sop/vuln-discovery-from-re-sop.md`](sop/vuln-discovery-from-re-sop.md) | CTF Pwn、漏洞研究 |
| 程式分析技術（污點/符號/fuzzing/相似度/LLM） | ✅ | [`sop/program-analysis-techniques.md`](sop/program-analysis-techniques.md) | CTF Pwn、漏洞研究 |
| Android App 逆向 | ✅ | [`sop/android-re-sop.md`](sop/android-re-sop.md) | 行動安全 |
| iOS App 逆向 | ✅ | [`sop/ios-re-sop.md`](sop/ios-re-sop.md) | 行動安全 |
| 韌體 / IoT 逆向 | ✅ | [`sop/firmware-re-sop.md`](sop/firmware-re-sop.md) | **神盾盃 國防/關基**、IoT |
| 逆向強化 SOP（原生加深） | ✅ | [`sop/reverse-engineering-sop.md`](sop/reverse-engineering-sop.md) | 全部 |
| 逆向/漏洞研究論文庫 | ✅ | [`references/re-papers.md`](references/re-papers.md) | 研究 |
| 頂層決策樹（整體資安 SOP） | ✅ | [`SECURITY-PLAYBOOK.md`](SECURITY-PLAYBOOK.md) | 全部 |

## 四、多角色分工（Roles、7 角色 ✅）

> 每個角色＝職責＋SOP＋工具＋交接物；同時提供 Claude Code 子代理定義（`.claude/agents/`）。

| 能力 | 狀態 | 檔案 | 競賽對應 |
|---|---|---|---|
| 分工總覽／交接卡／RACI | ✅ | [`roles/README.md`](roles/README.md) | 全部 |
| 指揮官（授權閘門、分派、總報告） | ✅ | [`roles/commander.md`](roles/commander.md) ＋ `sec-commander` | 團隊賽 |
| 紅隊角色 | ✅ | [`roles/red-team.md`](roles/red-team.md) ＋ `sec-red-team` | Hack the Tainan、攻防賽 |
| 藍隊角色 | ✅ | [`roles/blue-team.md`](roles/blue-team.md) ＋ `sec-blue-team` | HITCON Cyber Range |
| 紫隊角色（對帳、缺口清單） | ✅ | [`roles/purple-team.md`](roles/purple-team.md) ＋ `sec-purple-team` | 攻防賽 |
| 逆向/漏洞研究角色 | ✅ | [`roles/re-researcher.md`](roles/re-researcher.md) ＋ `sec-re-researcher` | CTF Reverse/Pwn、漏洞研究 |
| 逆向實務練習（8 題自製＋進階路線） | ✅ | [`labs/re/`](labs/re/) | CTF Reverse |
| 工具專家角色（選型、完整性驗證、維護） | ✅ | [`roles/tool-specialist.md`](roles/tool-specialist.md) ＋ `sec-tool-specialist` | 全部 |
| 法規合規角色（資安法 2025-12-01 施行版、個資法 2025 修正、刑法） | ✅ | [`roles/compliance-officer.md`](roles/compliance-officer.md) ＋ `sec-compliance-officer` | — |

## 五、規劃清單狀態（全數完成 ✅）

> 盤點時列出的待建缺口，Batch 2–7 已全部建檔，無剩餘 ⏳ 項目。

## 六、Batch 2 攻擊面補洞新增（✅）

> 對照 CyBOK v1.1 的 Physical/Hardware、Network、Web、AAA、Applied Crypto 等領域補齊攻擊面。實作步驟一律限授權或自有環境。

| 能力 | 狀態 | 檔案 | CyBOK 領域 |
|---|---|---|---|
| OPSEC 與溯源/歸因 | ✅ | [`tools/opsec.md`](tools/opsec.md) | Adversarial Behaviours |
| 初始入侵（社交工程/釣魚/AiTM） | ✅ | [`red-team/initial-access.md`](red-team/initial-access.md) | Malware & Attack Tech |
| 無線 Wi-Fi | ✅ | [`tools/wireless.md`](tools/wireless.md) | Physical Layer & Telecom |
| 藍牙 / RF / SDR | ✅ | [`tools/bluetooth-rf-sdr.md`](tools/bluetooth-rf-sdr.md) | Physical Layer & Telecom |
| 實體安全與 RFID/NFC | ✅ | [`tools/physical-rfid.md`](tools/physical-rfid.md) | Physical Layer |
| 硬體除錯與側通道 | ✅ | [`tools/hardware-sidechannel.md`](tools/hardware-sidechannel.md) | Hardware Security |
| Web 進階：身分協定（OAuth/JWT/SAML）＋走私/快取/原型鏈 | ✅ | [`appsec/web-advanced-auth.md`](appsec/web-advanced-auth.md) | Web & Mobile Security |
| 密碼學實作弱點＋後量子遷移(PQC) | ✅ | [`appsec/crypto-weaknesses.md`](appsec/crypto-weaknesses.md) | Applied Cryptography |

## 七、Batch 3 應用安全與供應鏈新增（✅）

> 對照 CyBOK v1.1 的 Software Security、Secure Software Lifecycle、Web & Mobile 等領域。實作步驟限授權或自有環境。

| 能力 | 狀態 | 檔案 | CyBOK 領域 |
|---|---|---|---|
| 安全程式設計與程式碼審查（ASVS 5.0） | ✅ | [`appsec/secure-coding.md`](appsec/secure-coding.md) | Secure Software Lifecycle |
| DevSecOps（SAST/DAST/SCA/IaC/secrets） | ✅ | [`appsec/devsecops.md`](appsec/devsecops.md) | Secure Software Lifecycle |
| 供應鏈安全（SBOM/簽章/相依混淆） | ✅ | [`appsec/supply-chain.md`](appsec/supply-chain.md) | Secure Software Lifecycle |
| 威脅建模（STRIDE/pytm） | ✅ | [`sop/threat-modeling.md`](sop/threat-modeling.md) | Security Operations & Incident Mgmt |
| 行動 App 安全（MASVS/Frida） | ✅ | [`appsec/mobile.md`](appsec/mobile.md) | Web & Mobile Security |
| Web3 / 智能合約 | ✅ | [`appsec/web3.md`](appsec/web3.md) | Software Security |
| Fuzzing / 漏洞研究 | ✅ | [`tools/fuzzing.md`](tools/fuzzing.md) | Software Security |
| AI/LLM 深化（Agent/MCP/對抗式 ML） | ✅ | [`appsec/ai-llm-security.md`](appsec/ai-llm-security.md)（深化節） | Web & Mobile / AML |

## 八、Batch 4 藍隊營運新增（✅）

> 對照 CyBOK v1.1 的 Security Operations & Incident Management。DFIR 已更新至 **NIST SP 800-61 Rev. 3（2025-04，CSF 2.0 重構）**。防禦導向，實作限自有環境。

| 能力 | 狀態 | 檔案 | CyBOK 領域 |
|---|---|---|---|
| 威脅情資 CTI（STIX/TAXII、鑽石模型） | ✅ | [`blue-team/cti.md`](blue-team/cti.md) | Security Operations |
| SOC / SIEM / 偵測工程 | ✅ | [`blue-team/soc-siem.md`](blue-team/soc-siem.md) | Security Operations |
| SOAR 自動化回應 | ✅ | [`blue-team/soar.md`](blue-team/soar.md) | Security Operations |
| 郵件安全（SPF/DKIM/DMARC/釣魚分析） | ✅ | [`blue-team/email-security.md`](blue-team/email-security.md) | Security Operations |
| IAM 防禦（MFA/PAM/條件式存取） | ✅ | [`blue-team/iam-defense.md`](blue-team/iam-defense.md) | AAA |
| 系統強化（CIS/STIG） | ✅ | [`blue-team/hardening.md`](blue-team/hardening.md) | OS & Virtualisation |
| 網路架構與零信任（SP 800-207） | ✅ | [`blue-team/zero-trust.md`](blue-team/zero-trust.md) | Network Security |
| 欺敵與蜜罐 | ✅ | [`blue-team/deception.md`](blue-team/deception.md) | Security Operations |
| 勒索復原與備援（3-2-1-1-0、BCP/DR） | ✅ | [`blue-team/ransomware-recovery.md`](blue-team/ransomware-recovery.md) | Risk Management |
| 延伸數位鑑識（雲/行動/證據保全） | ✅ | [`sop/forensics-extended.md`](sop/forensics-extended.md) | Forensics |
| DFIR 更新至 NIST 800-61 Rev. 3 | ✅ | [`sop/dfir-sop.md`](sop/dfir-sop.md) | Security Operations |

## 九、Batch 5 雲與底層深化新增（✅）

> 對照 CyBOK v1.1 的 Distributed Systems、OS & Virtualisation、Network、Hardware、Cyber-Physical 等領域。實作限自有或授權環境。

| 能力 | 狀態 | 檔案 | CyBOK 領域 |
|---|---|---|---|
| AWS 安全（IAM/S3/IMDS/稽核） | ✅ | [`cloud/aws.md`](cloud/aws.md) | Distributed Systems |
| GCP 安全（服務帳號/IAM 繼承） | ✅ | [`cloud/gcp.md`](cloud/gcp.md) | Distributed Systems |
| Azure/Entra 安全（角色/應用註冊） | ✅ | [`cloud/azure.md`](cloud/azure.md) | Distributed Systems / AAA |
| 網路基礎設施（VPN/路由器/DNS/BGP） | ✅ | [`tools/network-devices.md`](tools/network-devices.md) | Network Security |
| 虛擬化/沙箱逃逸 | ✅ | [`tools/virtualization-escape.md`](tools/virtualization-escape.md) | OS & Virtualisation |
| 進階利用（kernel＋瀏覽器/JS 引擎） | ✅ | [`red-team/advanced-exploitation.md`](red-team/advanced-exploitation.md) | Software & Platform Security |
| OS 內部機制（Windows/macOS） | ✅ | [`tools/os-internals.md`](tools/os-internals.md) | OS & Virtualisation |
| 電信與行動網路（SS7/5G） | ✅ | [`tools/telecom-5g.md`](tools/telecom-5g.md) | Physical Layer & Telecom |
| 車用安全（CAN/UDS） | ✅ | [`tools/automotive.md`](tools/automotive.md) | Cyber-Physical Systems |
| AV/EDR 規避（僅概念＋偵測） | ✅ | [`red-team/evasion.md`](red-team/evasion.md) | Malware & Attack Tech |
| OT/ICS 深化（IEC 62443＋被動偵測） | ✅ | [`tools/ot-ics.md`](tools/ot-ics.md) | Cyber-Physical Systems |

## 十、Batch 6 GRC、法規與人新增（✅）

> 對照 CyBOK v1.1 的 Law & Regulation、Risk Management & Governance、Human Factors、Privacy & Online Rights、Adversarial Behaviours。法規以官方最新條文為準。

| 能力 | 狀態 | 檔案 | CyBOK 領域 |
|---|---|---|---|
| 台灣法規（刑法妨電/資安法/個資法） | ✅ | [`compliance/taiwan-law.md`](compliance/taiwan-law.md) | Law & Regulation |
| 國際法規（GDPR/NIS2/CRA/DORA/PCI） | ✅ | [`compliance/intl-regulations.md`](compliance/intl-regulations.md) | Law & Regulation |
| 風險管理（RMF/CSF2.0/ISO27005/FAIR） | ✅ | [`compliance/risk-management.md`](compliance/risk-management.md) | Risk Mgmt & Governance |
| 框架對照（CSF×ISO×CIS） | ✅ | [`compliance/framework-crosswalk.md`](compliance/framework-crosswalk.md) | Risk Mgmt & Governance |
| 隱私工程（去識別化/差分隱私/DPIA） | ✅ | [`compliance/privacy-engineering.md`](compliance/privacy-engineering.md) | Privacy & Online Rights |
| 人因與資安意識 | ✅ | [`compliance/security-awareness.md`](compliance/security-awareness.md) | Human Factors |
| 漏洞賞金與協同揭露 | ✅ | [`compliance/bug-bounty.md`](compliance/bug-bounty.md) | Law & Regulation |
| 對手與網路犯罪生態 | ✅ | [`blue-team/adversary-ecosystem.md`](blue-team/adversary-ecosystem.md) | Adversarial Behaviours |
| 資訊操作/認知作戰分析（FIMI） | ✅ | [`blue-team/influence-ops.md`](blue-team/influence-ops.md) | Adversarial Behaviours |
| 滲透報告範本（CVSS v4.0） | ✅ | [`sop/report-template.md`](sop/report-template.md) | — |
| 證照與學習路線 | ✅ | [`exams/cert-roadmap.md`](exams/cert-roadmap.md) | — |

## 十一、Batch 7 冷門延伸新增（✅）

> 對照 CyBOK v1.1 的 Formal Methods for Security、Cyber-Physical、Physical Layer 等，補齊長尾領域。

| 能力 | 狀態 | 檔案 | CyBOK 領域 |
|---|---|---|---|
| 形式化方法與驗證 | ✅ | [`references/formal-methods.md`](references/formal-methods.md) | Formal Methods for Security |
| 太空與衛星安全（GNSS/SatCom） | ✅ | [`tools/space-satellite.md`](tools/space-satellite.md) | Cyber-Physical / Physical Layer |
| 遊戲安全與反作弊 | ✅ | [`tools/game-security.md`](tools/game-security.md) | Software Security |
| OSINT 深化（SOCMINT/地理定位/影像鑑識） | ✅ | [`tools/osint.md`](tools/osint.md)（深化節） | Security Operations |

## 十二、歷屆最難題重解 × 競賽解題 SOP（✅）

> 各大賽公認最難題的手法拆解＋可直接改用的本機重現解題骨架，配套完整競賽作戰流程。

| 能力 | 狀態 | 檔案 | CyBOK 領域 |
|---|---|---|---|
| 歷屆最難題重解（總表＋圖例＋官方題源） | ✅ | [`ctf/hardest/README.md`](ctf/hardest/README.md) | Software/Crypto/Forensics |
| Crypto 最難題（Håstad/Franklin-Reiter/ECDSA nonce/HNP-LLL，本機重現） | ✅ | [`ctf/hardest/crypto.md`](ctf/hardest/crypto.md) | Cryptography |
| Reverse 最難題（Flare-On 式 VM，binary→z3，本機重現） | ✅ | [`ctf/hardest/reverse.md`](ctf/hardest/reverse.md) | Software Security |
| Pwn 最難題（leak→ret2libc ROP，本機重現） | ✅ | [`ctf/hardest/pwn.md`](ctf/hardest/pwn.md) | Software Security |
| Web 最難題（blind SQLi 等，本機重現） | ✅ | [`ctf/hardest/web.md`](ctf/hardest/web.md) | Web & Mobile Security |
| Forensics 最難題（DNS exfil/LSB，本機重現） | ✅ | [`ctf/hardest/forensics.md`](ctf/hardest/forensics.md) | Forensics |
| Misc 最難題（pyjail 逃逸，本機重現） | ✅ | [`ctf/hardest/misc.md`](ctf/hardest/misc.md) | Software Security |
| 本機重現解題骨架（6 類 8 題，一鍵重跑 PASS=8） | ✅ | [`ctf/hardest/repro/`](ctf/hardest/repro/) | — |
| 競賽解題 SOP（賽前→分題→打法→卡關→分工→覆盤） | ✅ | [`sop/competition-solving-sop.md`](sop/competition-solving-sop.md) | — |

## 怎麼讀這張表 / How to use
- 要備某個賽：看「競賽對應」欄挑檔。神盾盃特別補 AI/LLM 與 OT/ICS。
- 要補能力：⏳ 的就是還沒做的，依優先序逐批建。
- 這張表隨建檔更新；新增能力時同步改這裡的狀態。
