# 工具清單 / Tools

按用途分類的常用資安工具。**工具是中性的，合不合法看你對誰用、有沒有授權**（見 [`../DISCLAIMER.md`](../DISCLAIMER.md)）。

| 分類 | 檔案 | 內容 |
|---|---|---|
| 🖥️ 虛擬機 / 環境 | [`virtualization.md`](virtualization.md) | VMware、VirtualBox、Docker、Kali、Parrot、FLARE-VM、REMnux |
| 🔬 逆向工程 | [`reverse-engineering.md`](reverse-engineering.md) | 反編譯、除錯、各平台逆向工具 |
| 🌐 Web 分析 | [`web-analysis.md`](web-analysis.md) | 攔截代理、掃描、偵查、指紋 |
| 💉 注入攻擊 | [`injection.md`](injection.md) | SQLi、命令注入、樣板注入等（限授權） |
| 📡 封包 / 網路 | [`network-packet.md`](network-packet.md) | 抓包、分析、中間人（限自有網路） |
| 🕶️ 隱藏 IP / 匿名 | [`anonymity.md`](anonymity.md) | Tor、proxychains、VPN（合法用途） |
| 🏭 OT / ICS / SCADA | [`ot-ics.md`](ot-ics.md) | 工控協定、模擬器、被動測繪（對應神盾盃） |
| 🔎 OSINT | [`osint.md`](osint.md) | 公開來源情報蒐集（被動） |
| 🛡️ OPSEC / 溯源 | [`opsec.md`](opsec.md) | 行為關聯、歸因、自我曝險盤點（防禦/研究） |
| 📶 無線 Wi-Fi | [`wireless.md`](wireless.md) | aircrack-ng、hcxtools、WPA2/3（限自有網路） |
| 📻 藍牙 / RF / SDR | [`bluetooth-rf-sdr.md`](bluetooth-rf-sdr.md) | BLE、Sub-GHz、HackRF、URH（限自有裝置） |
| 🔑 實體 / RFID / NFC | [`physical-rfid.md`](physical-rfid.md) | Proxmark3、門禁卡研究（限自有/授權） |
| 🔧 硬體除錯 / 側通道 | [`hardware-sidechannel.md`](hardware-sidechannel.md) | UART/JTAG、ChipWhisperer glitch/DPA（限自有） |
| 🐛 Fuzzing / 漏洞研究 | [`fuzzing.md`](fuzzing.md) | AFL++、libFuzzer、honggfuzz、boofuzz（限自有/授權） |
| 🌐 網路基礎設施 | [`network-devices.md`](network-devices.md) | VPN/路由器/DNS/BGP 安全（限自有/授權） |
| 📦 虛擬化/沙箱逃逸 | [`virtualization-escape.md`](virtualization-escape.md) | 容器/VM/沙箱逃逸（限自有） |
| 🪟 OS 內部機制 | [`os-internals.md`](os-internals.md) | Windows 內部、macOS 安全 |
| 📡 電信/行動網路 | [`telecom-5g.md`](telecom-5g.md) | SS7/5G、srsRAN/Open5GS（限實驗網） |
| 🚗 車用安全 | [`automotive.md`](automotive.md) | CAN/UDS、can-utils、ICSim（限自有/模擬） |
| 🛰️ 太空/衛星 | [`space-satellite.md`](space-satellite.md) | GNSS、SatDump（被動接收/實驗） |
| 🎮 遊戲安全/反作弊 | [`game-security.md`](game-security.md) | 記憶體、反作弊設計（限自有遊戲） |

> 這裡是**工具參考**；「遇到狀況先做什麼」的流程在 [`../sop/`](../sop/)。
> 現代攻擊面（雲端、容器/K8s、API、AI/LLM）見 [`../cloud/`](../cloud/) 與 [`../appsec/`](../appsec/)。

## 一次裝好 / Base install

多數工具在攻擊發行版裡預裝：

```bash
# Kali / Parrot 已內含大部分；補裝範例：
sudo apt update && sudo apt install -y \
  nmap wireshark burpsuite sqlmap ffuf gobuster \
  gdb radare2 binwalk exiftool proxychains4 tor
python3 -m pip install pwntools scapy
```

## 深入 / Go deeper

- [enaqx / awesome-pentest](https://github.com/enaqx/awesome-pentest)
- [Hack-with-Github / Awesome-Hacking](https://github.com/Hack-with-Github/Awesome-Hacking)
