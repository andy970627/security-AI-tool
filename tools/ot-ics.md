# OT / ICS / SCADA 安全 / Operational Technology Security

> **絕不對真實產線/營運中的 OT 系統做主動掃描——設備可能當機、造成實體危害。只在模擬器或自建實驗室操作。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。
>
> 對應 **神盾盃（中科院）國防／關鍵基礎設施主題** 與台灣關鍵基礎設施政策。流程見 [`../sop/ot-ics-sop.md`](../sop/ot-ics-sop.md)。

OT（Operational Technology，操作技術）＝控制實體設備的系統，如發電、供水、製造的 PLC/SCADA。術語：**ICS**（Industrial Control System，工業控制系統）、**SCADA**（監控與資料擷取）、**PLC**（可程式邏輯控制器，現場控制器）。與 IT 最大差異：**可用性與安全（safety）最優先**，很多協定無認證、設備禁不起一般掃描。

## 常見協定 / Protocols

| 協定 | 用途 | 特性 |
|---|---|---|
| Modbus/TCP | 讀寫暫存器 | 無認證、明文 |
| DNP3 | 電力/水務遙測 | 可選安全擴充 |
| S7comm | 西門子 PLC | 專有 |
| EtherNet/IP (CIP) | 工廠自動化 | 常見 |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Nmap ICS NSE** | `s7-info`/`modbus-discover`/`enip-info` 列舉（**僅對模擬器**） | [nmap NSE](https://nmap.org/nsedoc/) |
| **Conpot** | ICS 蜜罐（也可當學習靶） | [github](https://github.com/mushorg/conpot) |
| **CISA Malcolm** | 網路流量分析套件，含 OT 協定解析 | [github](https://github.com/cisagov/Malcolm) |
| **OpenPLC** | 開源 PLC，建安全實驗室 | [site](https://autonomylogic.com/) |
| **pymodbus** | Python 寫 Modbus 腳本 | [github](https://github.com/pymodbus-dev/pymodbus) |
| **GRASSMARLIN** | 被動 ICS 網路測繪（NSA，已少維護，作 legacy 參考） | [github](https://github.com/nsacyber/GRASSMARLIN) |

## 原則：被動優先 / Passive-first

```
1. 先被動：鏡像流量用 Malcolm/Zeek 解析，測繪資產與協定，不主動發包
2. 必要時才在「模擬器」上小心主動列舉（OpenPLC/Conpot），絕不碰真實產線
3. 對應 MITRE ATT&CK for ICS 的戰術（抑制回應、操控流程等）
4. 防禦：IT/OT 網段隔離（Purdue 模型）、單向閘道、白名單、異常偵測
```

## 實驗室走查 / Lab walkthrough

- 用 **OpenPLC** 架一個 Modbus 從站，再用 pymodbus 當主站讀寫暫存器，感受「無認證協定＝誰連上誰就能改」：
  ```python
  from pymodbus.client import ModbusTcpClient
  c = ModbusTcpClient("127.0.0.1", port=502)
  c.read_holding_registers(0, count=10)   # 讀
  ```
- 再用 nmap `--script modbus-discover` 對自己的 OpenPLC 列舉，並用 Malcolm 被動解析流量。
- 教學資源：**CISA ICS 訓練**（免費）、GRFICSv2 工控模擬靶場：[github](https://github.com/Fortiphyd/GRFICSv2)。

## 深入 / Go deeper

- [MITRE ATT&CK for ICS](https://attack.mitre.org/matrices/ics/)
- [CISA ICS 資源](https://www.cisa.gov/topics/industrial-control-systems) · [awesome-industrial-control-system-security](https://github.com/hslatman/awesome-industrial-control-system-security)

## 深化：標準與偵測 / Deepening — standards & detection

- **IEC 62443**：工控資安的國際標準族（分區 zones/管道 conduits、安全等級 SL），是 OT 治理與採購的共同語言。
- **ATT&CK for ICS**：工控專用的 TTP 矩陣，對應偵測與紫隊驗證。
- **被動偵測**：用 **Zeek 的 ICS/OT 解析器**（Modbus/DNP3/S7 等）與專用 IDS（如 Malcolm、Security Onion）做**只讀**流量基線與異常偵測——OT 環境優先被動，主動掃描可能癱瘓老舊 PLC。
- **分段**：OT/IT 之間用單向閘道（data diode）或嚴格防火牆分區，對照 IEC 62443 的 zones/conduits。

| 參考 | 連結 |
|---|---|
| ATT&CK for ICS | [attack.mitre.org/matrices/ics](https://attack.mitre.org/matrices/ics/) |
| Malcolm（CISA 網路流量分析，含 OT） | [github](https://github.com/cisagov/Malcolm) |
