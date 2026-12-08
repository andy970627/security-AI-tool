# 太空與衛星安全 / Space & Satellite Security

> **僅限自有設備、被動接收或授權研究；發射/干擾衛星頻段違法。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。SDR 基礎見 [`bluetooth-rf-sdr.md`](bluetooth-rf-sdr.md)。新興領域，關基與國防相關。

太空系統（衛星、地面站、GNSS 定位）是新興攻擊面。多數研究用**被動接收**公開下行訊號或自建實驗，不碰上行。

## 面向 / Domains

| 面向 | 重點 |
|---|---|
| **GNSS（GPS 等）** | 定位訊號弱，易受**干擾 jamming**與**欺騙 spoofing**（偽造位置/時間） |
| **衛星通訊下行** | 部分舊鏈路明文，可被動接收（研究用） |
| **地面段** | 地面站、TT&C、任務控制常是最弱的 IT 面（傳統資安） |
| **協定** | CCSDS（太空資料系統標準）、SatCom 協定 |
| **商業低軌** | 使用者終端、網路服務面的傳統攻擊面 |

## 被動研究 / Passive research

| 項目 | 工具 |
|---|---|
| 接收氣象/業餘衛星 | RTL-SDR + GNU Radio/SatDump |
| 解 APT/LRPT 影像 | SatDump |
| GNSS 分析 | GNSS-SDR（接收/分析，非發射） |
| 追蹤/預報過境 | gpredict、公開 TLE |

## 防禦著力點 / Defense

- **GNSS 抗欺騙**：多星系、慣性輔助、訊號一致性檢查、真實性驗證（如 Galileo OSNMA）。
- **地面段**：當成一般關鍵 IT 嚴格防護（分段、強身分、監控）。
- **鏈路**：加密與認證取代明文遙測。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **SatDump** | 衛星訊號解調/成像 | [github](https://github.com/SatDump/SatDump) |
| **GNSS-SDR** | 開源 GNSS 接收/研究 | [github](https://github.com/gnss-sdr/gnss-sdr) |
| **gpredict** | 衛星追蹤 | [github](https://github.com/csete/gpredict) |

## 深入 / Go deeper

- [Aerospace Village（DEF CON）](https://aerospacevillage.org/)
- [SPARTA（太空系統 TTP 框架）](https://sparta.aerospace.org/)
