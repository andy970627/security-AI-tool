# 電信與行動網路安全 / Telecom & Mobile Network Security

> **僅限自有實驗網路或授權研究；發射/干擾頻譜受《電信管理法》管制。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。無線實體層見 [`bluetooth-rf-sdr.md`](bluetooth-rf-sdr.md)。對應神盾盃國防/關基。

行動網路（2G→5G）與其訊令協定是關基的一環。多數研究用**實驗室自建基站/核心網**或被動分析，不碰公網。

## 面向 / Domains

| 世代/面向 | 風險 |
|---|---|
| **SS7 / Diameter**（2G/3G/4G 訊令） | 跨網訊令被濫用：定位、攔簡訊（含 OTP）、拒服 |
| **GTP**（行動核心） | 漫遊介面濫用、資訊洩漏 |
| **SIM / eSIM** | SIM 交換（social，見初始入侵）、小程式攻擊 |
| **5G** | SBA（服務化架構）API、網路切片隔離、SUCI/SUPI 身分保護、假基站降級 |
| **假基站 IMSI catcher** | 誘連、降級到弱加密（研究用自建） |

## 工具/實驗 / Tools & labs

| 工具 | 用途 | 連結 |
|---|---|---|
| **srsRAN** | 開源 4G/5G RAN（實驗室） | [github](https://github.com/srsran/srsRAN_Project) |
| **Open5GS** | 開源 4G/5G 核心網 | [github](https://github.com/open5gs/open5gs) |
| **YateBTS / OsmoBTS** | 實驗基站 | [osmocom](https://osmocom.org/) |
| **Wireshark** | 解 SS7/Diameter/GTP/NAS | [site](https://www.wireshark.org/) |

## SOP（自建實驗網）

```
1. 搭實驗核心＋RAN（Open5GS + srsRAN），用測試 SIM，隔離不接公網
2. 被動分析：Wireshark 解訊令，理解附著/鑑別/切片流程
3. 面向研究：訊令濫用、切片隔離、身分保護（SUCI）在實驗網重現
4. 防禦對照：訊令過濾（SS7 firewall）、漫遊政策、假基站偵測
```

## 深入 / Go deeper

- [3GPP 規範](https://www.3gpp.org/specifications)
- [GSMA 安全文件](https://www.gsma.com/security/)
