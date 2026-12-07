# 數位鑑識與事件回應 / DFIR

> 防禦性內容；處理證據請遵守保全與鏈管程序。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。完整流程見 [`../sop/dfir-sop.md`](../sop/dfir-sop.md)。

DFIR（Digital Forensics & Incident Response，數位鑑識與事件回應）＝被駭之後的查證與善後。藍隊核心技能，競賽（CyberDefenders、LetsDefend 類）與企業 IR 都需要一條可重複的流程。

## 工具 / Tools

| 階段 | 工具 | 用途 | 連結 |
|---|---|---|---|
| 分流採集 | **KAPE** | 快速擷取關鍵鑑識工件 | [Kroll](https://www.kroll.com/en/services/cyber-risk/incident-response-litigation-support/kroll-artifact-parser-extractor-kape) |
| 磁碟鑑識 | **Autopsy** | 圖形化磁碟分析 | [site](https://www.autopsy.com/) |
| 時間軸 | **Plaso / log2timeline** | 產出超級時間軸 | [github](https://github.com/log2timeline/plaso) |
| 時間軸檢視 | **Timesketch** | 協作式時間軸分析 | [github](https://github.com/google/timesketch) |
| 記憶體 | **Volatility 3** | 記憶體傾印分析 | [github](https://github.com/volatilityfoundation/volatility3) |
| 端點獵捕 | **Velociraptor** | 跨主機即時採集與獵捕 | [github](https://github.com/Velocidex/velociraptor) |

> KAPE 免費單機版需於 Kroll 註冊下載。

## 關鍵工件 / Key artifacts（Windows）

| 問題 | 看哪裡 |
|---|---|
| 執行過什麼程式 | Prefetch、Amcache、ShimCache、UserAssist |
| 持續化 | Run key、排程工作、服務、WMI 訂閱 |
| 橫向/登入 | Security log 4624/4625/4648、RDP 紀錄 |
| 檔案存取 | ShellBags、Jump Lists、LNK、$MFT |
| 外連/下載 | 瀏覽器歷史、SRUM、DNS 快取 |

## SOP（NIST SP 800-61 Rev. 3 對應）

```
準備 → 偵測與分析 → 遏制 → 根除 → 復原 → 事後檢討（Rev. 3 已把這些整合進 CSF 2.0 六功能，見 ../sop/dfir-sop.md）
實作鏈：
1. KAPE 對受害主機做 triage 採集（不關機，保全揮發性資料優先）
2. Plaso 吃採集結果產超級時間軸 → 匯入 Timesketch 檢視
3. Volatility3 分析記憶體（可疑程序、注入、網路連線）
4. Velociraptor 用 IOC 跨整個主機群獵捕同類感染
5. 彙整時間線與 IOC → 報告 → 補偵測規則（見 threat-hunting.md）
```

## 實驗室走查 / Lab walkthrough

- 下載公開鑑識樣本（記憶體映像、磁碟映像、pcap）：
  - **CyberDefenders**（藍隊實戰挑戰，含完整案例）：[site](https://cyberdefenders.org/)
  - **LetsDefend**（SOC 分析訓練）：[site](https://letsdefend.io/)
  - Volatility 的範例記憶體映像、Ali Hadi 的 DFIR challenges。
- 練法：拿一份有惡意程序的記憶體映像，用 Volatility3 的 `windows.pslist`/`windows.malfind`/`windows.netscan` 找出可疑程序與注入，寫成一條時間線。

```bash
vol -f mem.raw windows.pslist
vol -f mem.raw windows.malfind
vol -f mem.raw windows.netscan
```

## 深入 / Go deeper

- [SANS DFIR 海報與 cheatsheet](https://www.sans.org/posters/?focus-area=digital-forensics-incident-response)
- [Velociraptor 文件](https://docs.velociraptor.app/) · [Volatility3 文件](https://volatility3.readthedocs.io/)
