# 硬體除錯與側通道 / Hardware Debug & Side-Channel

> **僅限自有硬體。** 這是韌體逆向（[`../sop/firmware-re-sop.md`](../sop/firmware-re-sop.md)）的下一層：直接對晶片取韌體、觀察物理訊號。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。對應 IoT/嵌入式、神盾盃關基。

當軟體層拿不到韌體或要繞過保護時，走硬體：從除錯埠取映像、用故障注入跳過檢查、用側通道還原金鑰。

## 除錯/取映像介面 / Debug & extraction

| 介面 | 用途 | 工具 |
|---|---|---|
| **UART** | 序列主控台，常有 root shell 或 bootloader | USB-TTL、`screen`/`picocom`、JTAGulator 找腳位 |
| **JTAG / SWD** | 晶片級除錯、讀寫記憶體 | OpenOCD、Bus Pirate、J-Link、ST-Link |
| **SPI/I²C 快閃** | 直接讀外部 flash（映像在此） | flashrom + CH341A/`flashrom` 夾具 |
| **eMMC** | 讀板載儲存 | eMMC 讀卡座、芯片離板 |

## 故障注入與側通道 / Fault & side-channel

| 技術 | 原理 | 工具 |
|---|---|---|
| **電壓/時脈 glitch** | 瞬間干擾讓 CPU 跳過一條指令（如繞過驗證） | **ChipWhisperer**、PicoEMP |
| **功耗分析 DPA/CPA** | 耗電量與處理的資料相關，統計還原金鑰 | ChipWhisperer |
| **時序攻擊** | 執行時間洩漏秘密（分支/比較） | 自製量測 |
| **電磁 EM** | 近場電磁輻射同功耗分析 | H-field 探頭 + SDR/示波器 |

## SOP（自有硬體）

```
1. 拆板辨識：找晶片型號、datasheet；找 UART/JTAG 測試點
2. UART 優先：接 USB-TTL（常 115200 8N1），看有無 shell / bootloader 中斷
3. 取映像：UART/JTAG 讀不到就直接 SPI flash 讀（flashrom），離線分析韌體
4. 保護研究：若有 secure boot / 讀出保護，評估 glitch（ChipWhisperer 練習靶）
5. 側通道：對自有加密實作用 ChipWhisperer 跑 CPA，體會洩漏與常數時間防護
```

## 防禦 / Defense

- 量產關閉 UART shell / JTAG（熔絲鎖 debug），啟用 flash 讀出保護與 secure boot。
- 加密實作用**常數時間**、加遮罩（masking）抗 DPA。
- 關鍵資產用 Secure Element / TPM，不把金鑰放一般 flash。

## 深入 / Go deeper

- [ChipWhisperer 教學](https://chipwhisperer.readthedocs.io/)
- [Hardware Hacking（Joe Grand 資源）](http://www.grandideastudio.com/portfolio/security/)
