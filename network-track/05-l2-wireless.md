# M5 · 底層與無線 / Layer-2 & Wireless Internals（深度）

> 既有 [`../tools/wireless.md`](../tools/wireless.md)（Wi-Fi 稽核）、[`../tools/network-devices.md`](../tools/network-devices.md)（DNS/BGP/邊界設備）是廣度；本頁補**第二層（L2，資料連結層）攻擊的機制與偵測**——這些攻擊利用的是乙太網路與交換器協定「設計上就信任同網段」的假設。
>
> ⚠️ **僅限自有網路或書面授權範圍。** 本頁只給**原理與偵測/防禦**，不給可直接施作的攻擊步驟；在他人網路施放這些會涉《刑法》妨害電腦使用罪與《電信管理法》。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

## 0. 為什麼 L2 是軟肋

IP 層有一堆驗證，但**同一個 L2 網段內**，交換器與主機大多「誰說什麼就信什麼」：ARP 沒有認證、802.1Q tag 只是幾個 byte、STP 選根橋也不驗身分。所以攻擊者只要**接得上同網段**，就能用這些結構弱點做中間人或跨越分段。防線是：網段切割、交換器埠安全、監控這些協定的異常。

## 1. ARP 欺騙 / ARP spoofing

**ARP**（位址解析協定）把 IP 對應到 MAC。封包結構（28 bytes，疊在乙太之上，EtherType `0x0806`）：

| 欄位 | 說明 |
|---|---|
| Hardware/Protocol type | 1=乙太、0x0800=IPv4 |
| opcode | 1=request、2=reply |
| sender MAC / sender IP | **宣稱**自己是誰 |
| target MAC / target IP | 問誰/回誰 |

- **機制**：主機收到 ARP reply 就更新快取，**不驗證是否真的問過**（甚至 gratuitous ARP 主動宣告也收）。攻擊者送偽造 reply 說「閘道 IP 的 MAC 是我」，受害者之後把流量送給攻擊者＝中間人。
- **為何可怕**：一旦 MITM，明文流量全看得到、可改（這也是 M6 要你「看加密流量」的理由——加密讓 ARP 欺騙拿不到內容）。
- **偵測**：同一個 IP 在短時間對應到**兩個不同 MAC**（衝突）、大量 gratuitous ARP、ARP reply 多於 request。工具：arpwatch、交換器的 Dynamic ARP Inspection（DAI）。練習 net9 就是從 pcap 抓這個衝突。

## 2. VLAN hopping

**VLAN**（虛擬區網）用 802.1Q tag（乙太 EtherType `0x8100` 後插 4 bytes，含 12-bit VLAN ID）把一條實體線切成多個邏輯網段。跨 VLAN 本該經路由器/防火牆，hopping 讓封包繞過：

- **Switch spoofing**：攻擊者假裝自己是交換器（DTP 協商 trunk），把自己的埠變成能看所有 VLAN 的 trunk。防禦：關閉 DTP 自動協商、存取埠明確設 `access`。
- **Double tagging**：封包疊兩層 802.1Q tag；第一台交換器剝掉外層後，內層把封包送進另一個 VLAN（單向）。防禦：原生 VLAN 不用於使用者埠、明確標記所有 trunk。
- **偵測/強化**：埠安全、停用未用埠、private VLAN、監控非預期的 trunk 協商。

## 3. DNS 欺騙與其他 L2/鄰近攻擊

- **DNS spoofing**（區網內）：MITM 後或搶答 DNS，把網域指到攻擊者。偵測：同一查詢得到不一致回應、回應來源異常。DNS 衛生見 [`../tools/network-devices.md`](../tools/network-devices.md)。
- **STP 操弄**：偽造低 priority 的 BPDU 讓自己成為根橋，改變流量路徑。防禦：BPDU Guard、Root Guard。
- **DHCP 欺騙/starvation**：偽造 DHCP server 發惡意閘道/DNS。防禦：DHCP Snooping。
- **LLMNR/NBT-NS/mDNS 毒化**：Windows 名稱解析退回廣播時搶答、擷取認證（與 M3 的 Responder 同源）。防禦：關閉 LLMNR/NBT-NS。

## 4. 802.1X / NAC 與 MACsec

- **802.1X**：埠級網路存取控制（NAC），接上網路要先通過認證（EAP over LAN）才放行。
- **繞過風險（原理）**：若認證只在「連線建立時」做一次、之後不綁定，攻擊者可在已認證裝置與交換器之間插入橋接；或濫用未納管的 MAB（MAC 認證繞過）。防禦：**MACsec（802.1AE）** 做 L2 逐封包加密與完整性，讓插入/竊聽失效；配合動態授權與持續驗證（呼應零信任，見 [`../blue-team/zero-trust.md`](../blue-team/zero-trust.md)）。
- **偵測**：同一埠突然出現多個 MAC、認證後行為異常、MACsec 完整性失敗事件。

## 5. 偵測對應表 / Detection map

| 攻擊 | 關鍵訊號 | 強化 |
|---|---|---|
| ARP 欺騙 | 一 IP↔多 MAC、大量 gratuitous ARP | Dynamic ARP Inspection、靜態 ARP(關鍵主機)、arpwatch |
| VLAN hopping | 非預期 trunk 協商、雙層 tag | 關 DTP、明確 access/trunk、原生 VLAN 隔離 |
| STP 操弄 | 意外的根橋變更、異常 BPDU | BPDU Guard、Root Guard |
| DHCP 欺騙 | 非授權 DHCP offer | DHCP Snooping |
| 802.1X 繞過 | 單埠多 MAC、認證後異常 | MACsec、埠安全、持續驗證 |

## 做中學 / Practice

→ [`labs/README.md`](labs/README.md) 的 **net9**（防禦向）：一個 pcap 裡有正常 ARP，也有偽造的 ARP reply 把閘道 IP 指向攻擊者 MAC。找出「一個 IP 對應兩個 MAC」的衝突、認出攻擊者，再看隨後被導向攻擊者 MAC 的那個明文封包，理解 ARP 欺騙如何直接造成 MITM。已驗證可解。

## 深入 / Go deeper

- [Cisco — Layer 2 安全最佳實務](https://www.cisco.com/)（埠安全、DAI、DHCP Snooping、BPDU/Root Guard）。
- Wi-Fi 深入見 [`../tools/wireless.md`](../tools/wireless.md)、RF/藍牙見 [`../tools/bluetooth-rf-sdr.md`](../tools/bluetooth-rf-sdr.md)。
- IEEE 802.1Q（VLAN）、802.1X（NAC）、802.1AE（MACsec）規格。
