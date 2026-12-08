# M1 · 封包與協定剖析 / Packet & Protocol Dissection（深度）

> 廣度型工具清單與抓包流程見 [`../tools/network-packet.md`](../tools/network-packet.md) 與 [`../sop/packet-capture-sop.md`](../sop/packet-capture-sop.md)；本頁只做**深度**：把一個封包從第一個位元組讀到最後一個，並能**自己寫 parser**（解析器，把原始位元組還原成有意義的欄位）。
>
> ⚠️ **僅限自有網路、隔離實驗室或書面授權範圍抓包**。對照練習在 [`labs/`](labs/)。

## 0. 心法：為什麼要會手讀位元組

GUI（如 Wireshark）幫你把欄位切好，但真正「拆到底」的能力是：**看著一串 hex（十六進位）就能說出每個 byte 是哪一層的哪個欄位**。原因有三：

- 私有/畸形/被截斷的流量，GUI 解不出來，只能手讀。
- 要寫自動化（抽 IOC、重組檔案、偵測規則）就得自己 parse。
- 協定逆向（M2）的前提，是先能把「已知協定」拆乾淨。

一個 pcap 檔的結構（classic 格式）是**巢狀的**：

```
pcap 檔
└─ Global header（24 bytes，一次）
   └─ 每個封包：Record header（16 bytes）＋ 封包內容
      └─ 封包內容（linktype=1 時）：Ethernet → IPv4/IPv6 → TCP/UDP → payload
```

## 1. pcap 容器格式 / The pcap container

**Global header（24 bytes，小端範例）**：

| offset | 長度 | 欄位 | 說明 |
|---|---|---|---|
| 0 | 4 | magic | `a1b2c3d4`＝微秒、小端；`d4c3b2a1`＝檔案是大端寫的（magic 告訴你之後的位元組序） |
| 4 | 2+2 | version | 通常 2.4 |
| 8 | 4 | thiszone | GMT 校正，通常 0 |
| 12 | 4 | sigfigs | 通常 0 |
| 16 | 4 | snaplen | 每包最多擷取多少 bytes |
| 20 | 4 | network | **linktype**：1＝Ethernet，101＝raw IP，113＝Linux SLL |

> 重點：**magic 決定整個檔案的 endianness（位元組序）**，linktype 決定每個封包從哪一層開始。新一代 **pcapng** 用 Block 結構（多 interface、註解），但原理相同；先吃透 classic 格式。

**Record header（每個封包前 16 bytes）**：`ts_sec`、`ts_usec`、`incl_len`（實際存了幾 bytes）、`orig_len`（線上原本多長）。`incl_len < orig_len` 代表被 snaplen 截斷。

手刻讀取（對照 [`labs/solutions/solve1.py`](labs/solutions/solve1.py) 的 `read_pcap`）：

```python
import struct
magic = struct.unpack("<I", data[:4])[0]   # 先讀 magic 決定位元組序
off = 24                                     # 跳過 global header
while off + 16 <= len(data):
    incl = struct.unpack("<I", data[off+8:off+12])[0]
    frame = data[off+16:off+16+incl]         # 一個封包的原始 bytes
    off += 16 + incl
```

## 2. Ethernet II（linktype=1 時的最外層，14 bytes）

| offset | 長度 | 欄位 |
|---|---|---|
| 0 | 6 | 目的 MAC |
| 6 | 6 | 來源 MAC |
| 12 | 2 | EtherType：`0x0800`=IPv4、`0x86DD`=IPv6、`0x0806`=ARP、`0x8100`=802.1Q VLAN tag |

> `0x8100`（VLAN tag）會在這裡多插 4 bytes，往後的 offset 全部要位移——這正是 M5「VLAN hopping」要利用的結構。EtherType < 0x0600 時那兩個 byte 其實是長度（舊式 802.3），也是手讀才看得出的細節。

## 3. IPv4 header（20 bytes，無選項時）

| offset | 長度 | 欄位 | 拆解重點 |
|---|---|---|---|
| 0 | 1 | Version/IHL | 高 4 bits=版本(4)，**低 4 bits=IHL**，乘 4 才是 header 長度（有選項時 >20） |
| 1 | 1 | DSCP/ECN | 服務類別 |
| 2 | 2 | Total Length | **整個 IP 封包長度**（含 payload）；用它切出 payload 尾端 |
| 4 | 2 | Identification | 分片重組用 |
| 6 | 2 | Flags/Fragment Offset | 高 3 bits 旗標（DF/MF），低 13 bits 分片位移 |
| 8 | 1 | TTL | 每經一跳減 1，可推測跳數/OS |
| 9 | 1 | Protocol | **6=TCP、17=UDP、1=ICMP**；決定下一層怎麼解 |
| 10 | 2 | Header Checksum | 只保護 IP header（16-bit 一補數和） |
| 12 | 4 | 來源 IP |
| 16 | 4 | 目的 IP |

兩個最容易被初學者寫錯的地方：**(a) 用 IHL 算 header 長度才知道 payload 從哪開始**（不是寫死 20）；**(b) 用 Total Length 切 payload 尾端**，因為乙太可能有 padding。

```python
ver_ihl = pkt[0]
ihl = (ver_ihl & 0x0F) * 4          # ← 一定要看低 4 bits
proto = pkt[9]
total_len = struct.unpack("!H", pkt[2:4])[0]
payload = pkt[ihl:total_len]        # ← 用 Total Length 收尾，避開 padding
```

## 4. TCP / UDP header

**TCP（20 bytes，無選項時）**：

| offset | 長度 | 欄位 | 重點 |
|---|---|---|---|
| 0 | 2 | 來源埠 |
| 2 | 2 | 目的埠 |
| 4 | 4 | Sequence number | **重組的關鍵**：payload 在 stream 裡的位移；亂序到達時靠它排序 |
| 8 | 4 | Acknowledgment number |
| 12 | 1 | Data Offset/保留 | **高 4 bits=data offset**，乘 4＝TCP header 長度（有選項時 >20） |
| 13 | 1 | Flags | `0x02`SYN `0x10`ACK `0x18`PSH+ACK `0x01`FIN `0x04`RST |
| 14 | 2 | Window |
| 16 | 2 | Checksum | 含 pseudo-header（來源/目的 IP、protocol、長度） |

```python
sport, dport, seq, ack = struct.unpack("!HHII", seg[:12])
data_off = (seg[12] >> 4) * 4        # ← 高 4 bits，別漏乘 4
payload = seg[data_off:]
```

**UDP** 簡單得多：來源埠、目的埠、長度、checksum（IPv4 下 checksum 可為 0＝不檢查），固定 8 bytes 後就是 payload。自訂二進位協定（M2、練習 net2）常直接疊在 UDP 上。

## 5. 串流重組 / Stream reassembly

單一封包很少裝得下完整訊息，拆解的核心是**把屬於同一條連線的 payload 接回去**：

1. **分流**：用五元組（來源 IP/埠、目的 IP/埠、protocol）把封包歸到各自的 stream。
2. **排序**：TCP 依 **seq** 排序（網路會亂序、重送、重疊）。重送要去重、重疊要以先到為準（這也是 IDS evasion 的老題目）。
3. **接合**：串起 payload 才看得到跨包的訊息、檔案、憑證。

Wireshark 的「Follow TCP Stream」就是在做這件事；但自己寫一次（練習 net1、net3）才會懂它在幫你處理什麼、什麼時候會出錯。

## 6. tshark 深用（對照驗證你的 parser）

寫完 parser，用 tshark 對答案——它能把任意欄位直接吐成欄：

```bash
# 把每個封包的五元組與 TCP 旗標印成表（-T fields 精準抽欄位）
tshark -r net1.pcap -T fields -e ip.src -e tcp.srcport -e ip.dst -e tcp.dstport -e tcp.flags

# 只看某條 stream 的 payload（tcp.stream 是 tshark 幫你分好的流編號）
tshark -r net1.pcap -q -z follow,tcp,raw,0

# 協定階層、誰跟誰講：先看全貌再鑽
tshark -r net1.pcap -q -z io,phs
tshark -r net1.pcap -q -z conv,tcp
```

常用 display filter：`tcp.port==443`、`ip.addr==10.0.0.5`、`tcp.flags.syn==1 && tcp.flags.ack==0`（找連線起點）、`tcp.analysis.retransmission`（找重送）。

## 7. Scapy 剖析（快速原型）

手刻 struct 適合學原理與寫穩定工具；`scapy` 適合快速互動剖析與構造：

```python
from scapy.all import rdpcap, IP, TCP, Raw
for p in rdpcap("net1.pcap"):
    if TCP in p and Raw in p:
        print(p[IP].src, p[TCP].sport, "->", p[IP].dst, p[TCP].dport, p[Raw].load[:40])
```

- 層以 `p[IP]`、`p[TCP]` 存取；`p.show()` 印出逐欄位樹。
- 自訂協定可定義 `Packet` 子類別與 `fields_desc` 讓 scapy 幫你拆（通往 M2）。
- 注意：scapy 預設不做 TCP 重組，跨包訊息仍要自己接（見第 5 節）。

## 做中學 / Practice

→ [`labs/README.md`](labs/README.md)：3 題自製練習，從 pcap 容器一路練到亂序重組＋破 XOR，全部手寫 parser、已驗證可解。

## 深入 / Go deeper

- RFC 791（IPv4）、RFC 9293（TCP，取代 793）、RFC 768（UDP）——欄位定義的一手來源。
- [pcap 檔案格式（IETF opsawg draft / Wireshark Wiki）](https://wiki.wireshark.org/Development/LibpcapFileFormat)、[pcapng 格式](https://github.com/pcapng/pcapng)。
- [Wireshark 使用者手冊](https://www.wireshark.org/docs/wsug_html_chunked/)、[Scapy 文件](https://scapy.readthedocs.io/)。
- 樣本流量：[Wireshark SampleCaptures](https://wiki.wireshark.org/SampleCaptures)、[Malware-Traffic-Analysis.net](https://www.malware-traffic-analysis.net/)（惡意樣本在 VM 內分析）。
