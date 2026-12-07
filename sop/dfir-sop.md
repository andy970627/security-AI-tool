# SOP：事件回應流程 / Incident Response

> 防禦性流程，對應 **NIST SP 800-61 Rev. 3（2025-04 定案）**。工具細節見 [`../blue-team/dfir.md`](../blue-team/dfir.md)。

一條可重複的事件回應（IR）流程，從發現異常到結案改善。遇到真實事件時照這個走，別臨場亂翻。

> **r3 的改變**：Rev. 3（取代 2012 的 Rev. 2）不再把 IR 當成固定的「準備→偵測→遏制→根除→復原→檢討」線性階段，而是把 IR 整合進 **NIST CSF 2.0 的六大功能**（Govern 治理、Identify 識別、Protect 保護、Detect 偵測、Respond 回應、Recover 復原），強調 IR 是**持續的風險管理循環**、要有治理與事前準備貫穿全程。下面保留實務上好用的處置步驟，並標註對應的 CSF 2.0 功能。

## 處置流程（對應 CSF 2.0 功能）/ IR mapped to CSF 2.0

### 1. 準備 Preparation（CSF: Govern + Identify + Protect）
- 事前：IR 計畫與聯絡清單、日誌集中（SIEM）、端點遙測（Sysmon/EDR）、備份與演練。
- 工具就位：KAPE、Velociraptor、分析 VM、證據保管流程。

### 2. 偵測與分析 Detection & Analysis（CSF: Detect）
- 來源：SIEM 告警、EDR、使用者通報、威脅情資。
- 分流：判斷真偽與範圍——哪些主機/帳號、何時開始、什麼手法。
- **揮發性優先**：記憶體、連線、程序先於關機採集。

```
KAPE 採集受害主機工件 → Plaso 產時間軸 → Timesketch 檢視
Volatility3 分析記憶體 → 確認初始入侵點與時間線
```

### 3. 遏制 Containment（CSF: Respond）
- 短期：隔離主機（網段/EDR 隔離）、停用被盜帳號、封鎖 C2。
- 保全證據後再動作；記錄每個處置的時間與執行人。

### 4. 根除 Eradication（CSF: Respond）
- 移除惡意程式、持續化（排程/服務/Run key/WMI）、關閉被利用的漏洞。
- 用 Velociraptor 以 IOC 跨主機群確認沒有殘留。

### 5. 復原 Recovery（CSF: Recover）
- 從乾淨備份還原、重設憑證（含受影響網域的 krbtgt，若 AD 被入侵）、加強監控後再上線。

### 6. 事後檢討 Lessons Learned（CSF: Govern，回饋改善）
- 時間線與根因、哪裡偵測太慢、補哪些偵測規則（交偵測工程，見 [`../blue-team/threat-hunting.md`](../blue-team/threat-hunting.md)）。
- 更新 IR 計畫與 playbook。

## 證據處理 / Evidence handling
- 保管鏈（chain of custody）：誰、何時、對什麼做了什麼，全程記錄。
- 用雜湊固定證據完整性；在副本上分析，保留原始映像。

## 檢核清單 / Checklist
- [ ] 揮發性資料已採集（記憶體、連線、程序）
- [ ] 時間線建立、初始入侵點確認
- [ ] 範圍界定（主機/帳號/資料）
- [ ] 遏制動作與時間記錄
- [ ] 持續化與惡意程式清除並跨主機驗證
- [ ] 憑證重設、乾淨還原
- [ ] 偵測規則補強、報告與檢討完成

## 深入 / Go deeper
- [NIST SP 800-61 Rev. 3（2025-04）](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [SANS Incident Handler's Handbook](https://www.sans.org/white-papers/33901/)
