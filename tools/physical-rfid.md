# 實體安全與 RFID/NFC / Physical Security & RFID/NFC

> **僅限自有門禁卡/標籤或授權紅隊演練。** 複製他人門禁卡、未授權進入在台灣可涉刑法侵入住居、妨害電腦使用罪章。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

實體層常是最弱環節：一張可複製的門禁卡、一個沒鎖的機櫃，就繞過所有網路防線。紅隊的實體入侵評估與 CTF hardware 題都涉及此。

## RFID/NFC 基礎 / Frequencies

| 頻段 | 常見卡 | 風險 |
|---|---|---|
| **125 kHz（LF）** | EM4100、HID Prox | 多為**唯讀無認證**，極易複製 |
| **13.56 MHz（HF/NFC）** | MIFARE Classic、DESFire、NTAG | Classic 的 Crypto1 已破；DESFire EV2/3 較安全 |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Proxmark3** | RFID/NFC 讀取/複製/模擬（研究標準工具） | [github](https://github.com/RfidResearchGroup/proxmark3) |
| **Flipper Zero** | 攜帶式 RFID/NFC/Sub-GHz/iButton | [site](https://flipperzero.one/) |
| **libnfc / mfoc / mfcuk** | MIFARE Classic 金鑰還原 | [github](https://github.com/nfc-tools/mfoc) |
| **lock-picking set** | 機械鎖研究（合法持有依地而異） | — |

## 攻擊面 / What to test（自有卡/授權）

| 項目 | 說明 |
|---|---|
| LF 卡複製 | 125 kHz 唯讀卡可直接讀出 ID 寫入空白卡 |
| MIFARE Classic | Crypto1 弱，mfoc/mfcuk 可還原金鑰再複製（nested/darkside 攻擊） |
| 門禁重放/模擬 | Proxmark 可模擬一張卡，測試讀卡機是否只認 ID |
| 尾隨/實體繞過 | tailgating、鎖具、門感測器弱點（演練範圍內） |

## SOP（自有門禁卡稽核）

```
1. 辨卡：proxmark3> hf search / lf search，確認頻段與卡型
2. 讀取：對自有卡 dump（LF 讀 ID；HF MIFARE 用 mfoc 還原金鑰）
3. 評估：這張卡是否只靠 ID？有無加密與雙向認證？
4. 建議：淘汰 125 kHz 與 MIFARE Classic，改 DESFire EV3 + 讀卡機端驗證
```

## 防禦 / Defense

- 門禁改用**有雙向認證與加密**的卡（DESFire EV2/EV3、SEOS），停用唯讀 LF 與 Classic。
- 讀卡機不可只比對 UID；多因子（卡＋PIN/生物）。
- 實體：防尾隨閘門、機櫃上鎖、監視與巡檢。

## 深入 / Go deeper

- [Proxmark3 Wiki](https://github.com/RfidResearchGroup/proxmark3/wiki)
- [NIST SP 800-116（PIV 實體存取）](https://csrc.nist.gov/pubs/sp/800/116/r1/final)
