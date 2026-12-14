# 藍牙 / RF / SDR 安全 / Bluetooth, RF & SDR

> **僅限自有裝置或授權範圍；多數頻段發射受《電信管理法》管制，被動接收為主。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。對應神盾盃國防/關基、IoT 題。

無線不只 Wi-Fi。IoT、門禁、車鑰、工控遙測大量用 **BLE、Zigbee、Sub-GHz（315/433/868/915 MHz）** 與其他 RF。SDR（Software-Defined Radio，軟體定義無線電）能接收並解調幾乎任意頻段。

## 工具 / Tools

| 工具/硬體 | 用途 | 連結 |
|---|---|---|
| **HackRF One** | 1 MHz–6 GHz 收發 SDR | [site](https://greatscottgadgets.com/hackrf/) |
| **RTL-SDR** | 便宜接收型 SDR（學習首選） | [site](https://www.rtl-sdr.com/) |
| **GNU Radio** | 訊號處理/解調流程圖 | [site](https://www.gnuradio.org/) |
| **Universal Radio Hacker (URH)** | 無線協定逆向（解調/解碼/重放） | [github](https://github.com/jopohl/urh) |
| **nRF Connect / bettercap** | BLE 掃描/列舉/互動 | [bettercap](https://www.bettercap.org/) |
| **Flipper Zero** | Sub-GHz/NFC/RFID/IR 多功能研究工具 | [site](https://flipperzero.one/) |
| **Ubertooth One** | BLE 封包嗅探 | [github](https://github.com/greatscottgadgets/ubertooth) |

## 攻擊面 / What to test（自有裝置）

| 技術 | 面向 |
|---|---|
| **BLE** | 未加密/Just Works 配對、GATT 特徵可被讀寫、重放、裝置冒充 |
| **Sub-GHz 重放** | 固定碼遙控（舊車庫門/插座）可錄下重放；滾動碼較難 |
| **Zigbee** | 金鑰管理弱、入網過程可被嗅探（智慧家庭） |
| **協定逆向** | 用 URH 從原始訊號還原編碼/訊框，理解私有協定 |

## SOP（自有裝置研究）

```
1. 測頻：RTL-SDR + GQRX/URH 找裝置在哪個頻段、哪種調變
2. 錄製：URH 錄下一次操作的原始訊號
3. 解調/解碼：URH 自動偵測 ASK/FSK，還原位元與訊框結構
4. 驗證：對自有裝置重放，確認編碼理解是否正確
5. BLE：bettercap ble.recon 列舉自有裝置 GATT，看哪些可未授權讀寫
```

## 防禦 / Defense

- BLE 用 LE Secure Connections（非 Just Works），敏感特徵要授權/加密。
- RF 遙控用滾動碼或加密挑戰-回應，勿用固定碼。
- 裝置端做訊號/時序異常偵測。

## 深入 / Go deeper

- [RTL-SDR 快速上手指南](https://www.rtl-sdr.com/rtl-sdr-quick-start-guide/)
- [GNU Radio 教學](https://wiki.gnuradio.org/index.php/Tutorials)
