# 🔬 封包剖析實務練習 / Packet-Dissection Labs

> 3 題自製練習，重點在**手讀原始位元組、自己寫 parser**（不是靠 Wireshark 按一按）。全部在本機離線解，不碰任何真實網路。深度講解見 [`../01-packet-dissection.md`](../01-packet-dissection.md)。
> 這些 pcap 都是自製的假流量，不含惡意程式；但仍養成習慣：**不明來源的 pcap 先進 VM 再分析**（見 [`../../tools/virtualization.md`](../../tools/virtualization.md)）。

## 開始 / Setup

```bash
cd network-track/labs
python3 gen.py        # 產生 pcaps/net1.pcap net2.pcap net3.pcap（只需 Python 3 標準庫）
```

- ⚠️ **`gen.py` 裡寫死了每題的 flag ＝ 答案。練習時只開 `pcaps/`，別讀 `gen.py`。**（對稱於 [`../../labs/re/`](../../labs/re/) 的「只碰 bin、別讀 src」。）
- 工具：Python 3（`struct`）、`xxd`/`hexdump` 看 hex、Wireshark/tshark 對答案；`scapy` 選配。
- 目標：**自己寫 parser 解出 `NETLAB{...}`**，不要只用 Wireshark 的 Follow Stream（那是用來對答案的）。
- 提示分三層，**卡 15 分鐘才看下一層**。完整解答走查在 [`solutions/`](solutions/)（雷）。

## 題目一覽 / Levels

| # | 檔案 | 主題 | 練的技能 |
|---|---|---|---|
| 1 | `pcaps/net1.pcap` | 明文自訂協定、flag 跨多包且夾雜其他連線 | pcap 容器 → 乙太/IPv4(IHL)/TCP(data offset) 逐層解、用五元組**分流**、依序**重組** |
| 2 | `pcaps/net2.pcap` | UDP 上的二進位 **TLV** 協定（type/length/value） | 抽 UDP payload、手寫 **TLV parser**、大端 u16 長度、別被誘餌 type 騙 |
| 3 | `pcaps/net3.pcap` | TCP **亂序**到達 + 單位元組 **XOR** 混淆 | 依 **seq** 重組、用已知明文破單位元組 XOR |

> flag 格式一律 `NETLAB{...}`。解出來後可用 `tshark -r pcaps/netN.pcap` 對照你 parser 的結果。

## 提示 / Hints

<details><summary>Level 1 — 明文重組</summary>

1. 先看檔頭：pcap global header 是 24 bytes，之後每包前有 16 bytes 的 record header。linktype=1，所以封包從 Ethernet 開始（14 bytes），再來 IPv4、TCP。
2. 不是每個封包都屬於同一條連線——先用五元組（來源/目的 IP＋埠）把屬於 `10.0.0.5:49000 → 10.0.0.9:7777` 的 payload 挑出來，其他是誘餌。
3. 解 IPv4 要用低 4 bits 的 IHL 算 header 長度、解 TCP 要用高 4 bits 的 data offset。把挑出的 payload 依序接起來，flag 在 `DATA: ` 開頭的行裡（分三段）。
</details>

<details><summary>Level 2 — TLV parser</summary>

1. 這包是 UDP（IP protocol=17）。先切到 UDP payload：IPv4 header（看 IHL）之後，UDP header 固定 8 bytes。
2. payload 是一連串 `type(1 byte) | length(2 bytes, 大端) | value[length]`。寫一個迴圈：讀 type、讀長度、照長度切出 value、位移到下一筆。
3. 有一筆 type `0x05` 的 value 長得像 `flag=...` 是**誘餌**；真正的 flag 在 type `0x07` 的 value。
</details>

<details><summary>Level 3 — 亂序 + XOR</summary>

1. 封包到達順序是亂的。先把每個 TCP 封包的 **seq**（序號）和 payload 讀出來。
2. 依 seq 由小到大排序再接起來，才是原始的位元組串——順序錯了後面都錯。
3. 接好的 bytes 被同一個 byte XOR 過。單位元組 XOR 只有 256 種金鑰，用已知會出現的明文 `NETLAB{` 當 crib，逐一試 key 直到明文出現（本題 key=0x5A）。
</details>

## 練完之後 / Next

- 用真實樣本練同樣的手感：[Wireshark SampleCaptures](https://wiki.wireshark.org/SampleCaptures)、[Malware-Traffic-Analysis.net](https://www.malware-traffic-analysis.net/)（惡意樣本一律在 VM 內）。
- 每題寫三行筆記：卡在哪、怎麼突破、下次先試什麼。
- 下一步是 **M2 協定逆向**：當協定「沒有文件」時，怎麼從流量反推欄位邊界與狀態機（規劃中）。
- 台灣賽事的 Forensics/封包題型對照見 [`../../exams/knowledge-tool-map.md`](../../exams/knowledge-tool-map.md)。
