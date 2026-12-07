# 車用安全 / Automotive Security

> **僅限自有車輛/ECU 或授權研究。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。硬體面見 [`hardware-sidechannel.md`](hardware-sidechannel.md)。新興 CTF 賽題（車駭村）。

現代車是輪子上的電腦網路：數十個 ECU（電子控制單元）掛在 **CAN bus** 上，加上車載資通訊（telematics）與無線鑰匙，攻擊面很大。

## 面向 / Domains

| 面向 | 重點 |
|---|---|
| **CAN bus** | 廣播、無認證：可嗅探、重放、注入訊框（自有車/測試台） |
| **UDS（診斷）** | ISO 14229 診斷服務：讀寫記憶體、刷寫、安全存取（seed-key） |
| **無線鑰匙/PKE** | 中繼攻擊、滾動碼研究（見 bluetooth-rf-sdr.md） |
| **車載資通訊/IVI** | 行動網路、藍牙、USB、App 攻擊面 |
| **ECU 韌體** | 取韌體逆向（見 [`../sop/firmware-re-sop.md`](../sop/firmware-re-sop.md)） |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **can-utils** | Linux CAN 工具（candump/cansend） | [github](https://github.com/linux-can/can-utils) |
| **CANtact / CANable** | USB-CAN 介面硬體 | [canable.io](https://canable.io/) |
| **ICSim** | CAN 模擬儀表板（練習，無需真車） | [github](https://github.com/zombieCraig/ICSim) |
| **python-can / Scapy** | 腳本化 CAN | [python-can](https://github.com/hardbyte/python-can) |
| **caring-caribou** | 車用安全測試框架 | [github](https://github.com/CaringCaribou/caringcaribou) |

## SOP（模擬器/自有車測試台）

```
1. 先用 ICSim 練：candump 看訊框、找控制燈號/車速的 ID
2. 重放/注入：cansend 重放已擷取訊框，觀察效果（僅模擬/測試台）
3. 診斷：caring-caribou 探 UDS 服務、seed-key 機制
4. 韌體：取 ECU 韌體逆向（firmware-re-sop.md）
5. 防禦對照：CAN 入侵偵測、訊息認證（SecOC）、閘道分段
```

## 深入 / Go deeper

- [Car Hacking Village](https://www.carhackingvillage.com/)
- 《The Car Hacker's Handbook》（Craig Smith，No Starch）
