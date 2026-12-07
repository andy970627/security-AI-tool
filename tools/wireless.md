# 無線安全 / Wi-Fi Security

> **僅限自有網路或書面授權範圍。** 監聽/干擾他人無線網路在台灣可涉《電信管理法》與刑法妨害電腦使用罪章。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。藍牙/RF/SDR 另見 [`bluetooth-rf-sdr.md`](bluetooth-rf-sdr.md)。

Wi-Fi 的攻擊面主要在**認證握手**與**用戶端行為**。需要支援 monitor mode 與封包注入的網卡（如 Atheros AR9271、RTL8812AU）。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **aircrack-ng 套件** | 抓握手、破 WPA-PSK、注入 | [site](https://www.aircrack-ng.org/) |
| **hcxdumptool / hcxtools** | 抓 PMKID、轉 hashcat 格式 | [github](https://github.com/ZerBea/hcxdumptool) |
| **hashcat** | 離線破 WPA2/WPA3 握手 | [site](https://hashcat.net/hashcat/) |
| **Kismet** | 無線偵測/測繪/IDS | [site](https://www.kismetwireless.net/) |
| **wifite2** | 自動化稽核流程 | [github](https://github.com/derv82/wifite2) |
| **Wireshark** | 802.11 封包分析 | [site](https://www.wireshark.org/) |

## 攻擊面 / What to test（自有網路）

| 項目 | 說明 |
|---|---|
| WPA2-PSK 握手破解 | 抓 4-way handshake 或 **PMKID**，離線字典/規則破弱密碼 |
| WPA3-SAE | 抗離線破解；研究 **Dragonblood** 降級/側通道（舊版韌體） |
| Evil Twin / Rogue AP | 偽造同名 AP 誘連（搭配 captive portal 釣憑證，需授權） |
| 去認證 Deauth | 802.11 管理幀未加密可被偽造（WPA3/PMF 緩解） |
| 企業網 WPA2-Enterprise | EAP 設定錯誤、不驗 RADIUS 憑證可被中間人 |

## SOP（自有網路稽核）

```
1. 網卡進 monitor mode：airmon-ng start wlan0
2. 掃描：airodump-ng wlan0mon（找自家 BSSID/channel）
3. 抓握手：鎖定 channel 抓 4-way handshake，或 hcxdumptool 抓 PMKID
4. 離線破：hashcat -m 22000（換算弱密碼，驗證自家密碼強度）
5. 偵測面：Kismet 看有無 rogue AP / deauth 異常
```

## 防禦 / Defense

- WPA3-SAE＋**PMF（802.11w，保護管理幀）**，關閉 WPS。
- 強 PSK（長、隨機）或 WPA2/3-Enterprise 且**用戶端驗證 RADIUS 憑證**。
- WIDS（Kismet/商用）偵測 rogue AP 與 deauth 洪水。

## 深入 / Go deeper

- [Aircrack-ng 文件](https://www.aircrack-ng.org/documentation.html)
- [Dragonblood（WPA3 分析）](https://papers.mathyvanhoef.com/dragonblood.pdf)
