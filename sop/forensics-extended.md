# SOP：延伸數位鑑識 / Extended Digital Forensics

> 防禦/調查導向。CTF forensics 見 [`../ctf/forensics.md`](../ctf/forensics.md)；主機 IR 見 [`dfir-sop.md`](dfir-sop.md)。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

把鑑識從「單機磁碟/記憶體」延伸到**雲端、行動裝置、網路**，並把**證據保全**做到能用於調查與（必要時）法律程序。

## 證據保全（通用）/ Evidence integrity

```
1. 保管鏈 chain of custody：誰、何時、對什麼、做了什麼，全程記錄
2. 先採揮發性（記憶體、連線、程序）再動持久性
3. 寫入防護＋雜湊固定（擷取當下與事後比對 SHA-256）
4. 在副本/映像上分析，原件封存
5. 時區與時間來源一致（NTP），時間軸才可信
```

## 各領域重點 / Per-domain

| 領域 | 採什麼 | 工具 |
|---|---|---|
| **雲端鑑識** | API 稽核日誌（CloudTrail/Azure/GCP）、快照、IAM 事件 | 雲原生日誌＋匯出快照離線分析 |
| **行動鑑識** | 邏輯/檔案系統擷取、app 資料、定位 | ALEAPP/iLEAPP、（商用 Cellebrite/GrayKey） |
| **記憶體** | 行程、注入、連線、金鑰 | Volatility3 |
| **磁碟/工件** | MFT、登錄、prefetch、瀏覽痕跡 | Autopsy、KAPE、plaso |
| **網路** | pcap、NetFlow、Zeek 日誌 | Wireshark、Zeek、（見 [`packet-capture-sop.md`](packet-capture-sop.md)） |

## 雲端鑑識注意 / Cloud caveats

- 證據多在**供應商日誌**：先確認日誌有開、保存期夠（事前準備的一環）。
- 資源易逝：先**快照**受影響磁碟/實例再動，IAM/金鑰事件要一起拉。
- 責任分擔：基礎設施層歸供應商，設定與資料層歸你。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Autopsy** | 磁碟鑑識 GUI | [github](https://github.com/sleuthkit/autopsy) |
| **Volatility3** | 記憶體鑑識 | [github](https://github.com/volatilityfoundation/volatility3) |
| **KAPE** | 快速工件採集 | [kroll](https://www.kroll.com/kape) |
| **ALEAPP / iLEAPP** | Android/iOS 工件解析 | [github](https://github.com/abrignoni/ALEAPP) |
| **Timesketch** | 時間軸協作分析 | [github](https://github.com/google/timesketch) |

## 深入 / Go deeper

- [NIST SP 800-86（鑑識整合 IR）](https://csrc.nist.gov/pubs/sp/800/86/final)
- [DFIR Report（真實案例）](https://thedfirreport.com/)
