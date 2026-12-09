# 🧵 深度網路拆解專修 track / Deep Network Dissection Track

> **把網路「拆到底」的一條專修路線。** 目標：從一條原始位元組流，逐層逐欄位讀懂它、為沒有文件的協定自己寫 parser（解析器）、看懂內網是怎麼被一步步逆向與橫移的，並能從流量裡偵測這些行為。
>
> 這條 track 是**深度層**：只做「很深度的技術內容＋動手練習」，不重抄本庫既有的廣度型清單。每個模組都先指到既有頁面當地基，再往下鑽。
>
> ⚠️ **合法前提**：所有主動對外、抓包、中間人、橫移動作都**只限自有網路、隔離實驗室、CTF 靶機，或書面授權範圍**。攻擊性段落一律只給**原理＋偵測/防禦**，不給可直接濫用的攻擊配方。法律邊界見 [`../compliance/taiwan-law.md`](../compliance/taiwan-law.md)、總則見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

## 這條 track 在整體中的位置

- 導航總圖：[`../SECURITY-PLAYBOOK.md`](../SECURITY-PLAYBOOK.md)（攻方鏈第 6 步「橫向」、守方鏈第 3 步「偵測」都會回到這裡深化）。
- 能力現況：[`../CAPABILITY-MATRIX.md`](../CAPABILITY-MATRIX.md)。
- 練習心法與 RE track 對照：形式上對稱於 [`../labs/re/`](../labs/re/)（自製題＋三層提示＋解答走查＋驗證可解）。

## 六大模組與進度 / Modules

| # | 模組 | 內容焦點 | 既有地基（廣度，不重做） | 狀態 |
|---|---|---|---|---|
| **M1** | [封包與協定剖析](01-packet-dissection.md) | pcap 容器、TCP/IP 逐層逐欄位、手寫 parser、tshark 欄位抽取、Scapy 剖析、串流重組 | [`tools/network-packet.md`](../tools/network-packet.md)、[`sop/packet-capture-sop.md`](../sop/packet-capture-sop.md)、[`ctf/forensics.md`](../ctf/forensics.md) | ✅ 本批 |
| **M2** | [協定逆向](02-protocol-reverse.md) | 無文件/二進位/IoT 協定：從流量反推框架、欄位邊界、endianness、長度/型別/校驗和、重建狀態機 | （本庫尚無，新建）；韌體面見 [`sop/firmware-re-sop.md`](../sop/firmware-re-sop.md) | ✅ 本批 |
| **M3** | [內網橫移內部機制](03-lateral-internals.md) | Kerberos 票據結構、NTLM relay/coercion 原理、BloodHound 圖論、pivoting/tunneling 的封包視角 | [`red-team/lateral-movement.md`](../red-team/lateral-movement.md)、[`active-directory.md`](../red-team/active-directory.md)、[`credential-attacks.md`](../red-team/credential-attacks.md) | ✅ 本批 |
| **M4** | [流量分析與偵測](04-traffic-detection.md) | NetFlow/IPFIX、Zeek/Suricata、C2 beaconing 與隧道的統計特徵、JA3/JA4、加密下的偵測 | [`blue-team/threat-hunting.md`](../blue-team/threat-hunting.md)（偏主機/Sigma）、[`soc-siem.md`](../blue-team/soc-siem.md) | ✅ 本批 |
| **M5** | [底層與無線](05-l2-wireless.md) | L2 攻擊機制：VLAN hopping、ARP/DNS 欺騙、STP、802.1X/NAC 繞過的原理與偵測 | [`tools/wireless.md`](../tools/wireless.md)（Wi-Fi）、[`network-devices.md`](../tools/network-devices.md)（DNS/BGP/邊界） | ✅ 本批 |
| **M6** | [加密流量](06-encrypted-traffic.md) | TLS 握手逐欄位、憑證鏈、授權環境 MITM 的機制、指紋化（JA3/JA4/HASSH）、看得見什麼看不見什麼 | [`sop/packet-capture-sop.md` §5](../sop/packet-capture-sop.md)、[`appsec/crypto-weaknesses.md`](../appsec/crypto-weaknesses.md) | ✅ 本批 |

> 做法：分批推進，每批（一個模組的深度內容＋對應練習）完成就開草稿 PR 停下給你審，再接下一批。

## 怎麼用這條 track / How to use

1. **先讀模組的深度頁**，把「每個欄位為什麼在那裡」弄懂——這是拆解的地基。
2. **再做對應練習**（[`labs/`](labs/)）：全部在本機離線解，養成「不靠 GUI 猜、能手寫 parser」的手感。
3. **卡住回頭看地基頁與 PLAYBOOK**，別亂試工具。
4. 每題解完寫三行筆記（卡在哪、怎麼突破、下次先試什麼），累積成自己的套路。

## 需要的工具 / Prerequisites

- **Python 3**（手寫 parser 用；練習只需標準庫，`scapy` 選配）。
- **Wireshark / tshark**（讀 pcap、對照自己 parser 的結果）。
- 隔離環境：建議 Linux VM，見 [`../tools/virtualization.md`](../tools/virtualization.md)。
- 練習檔用 `python3 labs/gen.py` 產生到 `labs/pcaps/`（本庫 `.gitignore` 不收 `*.pcap`，避免誤收真實抓包），產生後可直接用 Wireshark 開來邊看邊寫 parser。

## 練習 / Labs

目前提供 10 題自製練習，重點在**手讀原始位元組、自己寫 parser / 偵測邏輯**：net1–3（M1）pcap 容器→逐層→分流重組→TLV→亂序＋XOR；net4–6（M2）逆框架→辨校驗和→重建狀態機；net7–10（M3–M6，**防禦向**）解 NTLMSSP SecurityBuffer→用時間型態抓 C2 beacon→偵測 ARP 欺騙與 MITM→手拆 TLS ClientHello。題目、三層提示、解答走查見 [`labs/README.md`](labs/README.md)，全部已在本機驗證可解。
