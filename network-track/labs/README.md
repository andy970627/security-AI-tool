# 🔬 網路拆解實務練習 / Network-Track Labs

> 10 題自製練習，重點在**手讀原始位元組、自己寫 parser / 偵測邏輯**（不是靠 Wireshark 按一按）。全部在本機離線解，不碰任何真實網路。對應模組：net1–3＝M1 封包剖析（[`../01-packet-dissection.md`](../01-packet-dissection.md)）；net4–6＝M2 協定逆向（[`../02-protocol-reverse.md`](../02-protocol-reverse.md)）；net7–10＝M3–M6 的**防禦向**分析（NTLMSSP 解析、beacon 偵測、ARP 欺騙偵測、TLS 握手剖析）。
> 這些 pcap 都是自製的假流量，不含惡意程式；但仍養成習慣：**不明來源的 pcap 先進 VM 再分析**（見 [`../../tools/virtualization.md`](../../tools/virtualization.md)）。

## 開始 / Setup

```bash
cd network-track/labs
python3 gen.py        # 產生 pcaps/net1.pcap … net10.pcap（只需 Python 3 標準庫）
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
| 4 | `pcaps/net4.pcap` | 未文件化二進位協定（**magic+type+length** 框架） | 逆出訊息框架、辨 length/type 欄位、抽特定型別訊息 |
| 5 | `pcaps/net5.pcap` | 每封包尾端有**校驗和**，夾雜壞校驗的誘餌 | 差分分析辨出校驗和（payload 位元組和）、用它挑真封包再依序重組 |
| 6 | `pcaps/net6.pcap` | 雙向**握手狀態機**、依訊息型別 | 分方向、配對請求/回應、依型別取 flag、避開 ERROR 誘餌 |
| 7 | `pcaps/net7.pcap` | **NTLMSSP** Type 1/2/3（M3，防禦向） | 掃 magic、辨 message type、解 **SecurityBuffer**（len/offset）取欄位 |
| 8 | `pcaps/net8.pcap` | 雜訊中的週期性 **C2 beacon**（M4，防禦向） | 依 (src,dst) 分組、算連線間隔**變異係數**找最規律者 |
| 9 | `pcaps/net9.pcap` | **ARP 欺騙**與其造成的 MITM（M5，防禦向） | 解 ARP、找一 IP↔兩 MAC 衝突、認攻擊者、讀被導向的明文 |
| 10 | `pcaps/net10.pcap` | **TLS ClientHello** 逐欄位（M6，防禦向） | record→handshake→extensions(TLV)，抽 SNI/套件、取廠商 ext |

> net1–3＝M1 封包剖析；net4–6＝M2 協定逆向；net7–10＝M3–M6 防禦向分析。flag 格式一律 `NETLAB{...}`。解出來後可用 `tshark -r pcaps/netN.pcap` 對照你 parser 的結果。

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

<details><summary>Level 4 — 逆出二進位框架</summary>

1. 把這條 TCP stream 的 payload 接起來看 hex。注意每隔一段就重複出現同樣 4 個 byte——那是訊息開頭的 magic。
2. magic 之後幾個 byte 固定、一個像「剩餘長度」：試著把「magic(4)｜type(1)｜flags(1)｜length(2, 大端)｜payload[length]」套上去，看能不能整齊切出一則一則。
3. 切好後，flag 在 type==0x03 的訊息裡（分三段），其他 type 是雜訊。把 0x03 的 payload 依序接起來。
</details>

<details><summary>Level 5 — 辨出校驗和</summary>

1. 這些是 UDP datagram。開頭兩個 byte 像序號，最後一個 byte 每包都不同——可能是校驗和。
2. 差分：拿掉頭尾，對中間 payload 試常見算法。這題 `最後一個 byte == (payload 所有位元組相加) & 0xFF`。
3. 有幾個封包的校驗和對不上（誘餌）。只留校驗和正確的，依開頭序號排序，接起來就是 flag。
</details>

<details><summary>Level 6 — 重建握手狀態機</summary>

1. 這是一來一回的雙向流量。先用 IP 來源把 client→server 和 server→client 分開。
2. 每則訊息是 `type(1)｜length(2, 大端)｜payload`。把 server 回的訊息依型別列出來，會看到像 HELLO→CHALLENGE→AUTH→GRANT→DATA 的握手順序。
3. flag 在 server 的 GRANT(0x13) 與 DATA(0x15) 兩則，依序接起來。type 0x1F 是走錯路徑才會收到的 ERROR，裡面的 `NETLAB{...}` 是誘餌，別拿。
</details>

<details><summary>Level 7 — 解 NTLMSSP SecurityBuffer（防禦向）</summary>

1. 在 TCP payload 裡找 magic `NTLMSSP\x00`。它之後的第 8 個 byte 起是 message type（小端 u32）：1=Negotiate、2=Challenge、3=Authenticate。
2. Type 3 裡每個欄位是一個 SecurityBuffer＝`len(u16 小端)｜maxlen(u16)｜offset(u32, 自訊息起算)`。UserName 欄位固定在訊息 offset 36。
3. 讀出 UserName 的 len 與 offset，到該位置取字串、用 UTF-16LE 解碼就是 flag。（體會：domain/user/workstation 都明文可讀，正是 relay 能成立的背景。）
</details>

<details><summary>Level 8 — 找週期性 beacon（防禦向）</summary>

1. 看不出內容也沒關係——這題靠**時間**。把封包依 (來源IP, 目的IP) 分組，記下每組的封包時間（pcap record 的時間戳）。
2. 對每組算相鄰時間的間隔，再算間隔的**變異係數**（標準差 ÷ 平均）。正常使用者很不規律（係數大），C2 心跳很規律（係數接近 0）。
3. 取封包數夠多且係數最小的那組＝beacon；把它的 payload 依時間接起來就是 flag。
</details>

<details><summary>Level 9 — 偵測 ARP 欺騙（防禦向）</summary>

1. 挑出 ARP 封包（EtherType `0x0806`）。ARP reply（opcode 2）裡 sender IP ↔ sender MAC 是一組宣稱。
2. 建 IP→MAC 對應表；若某個 IP（這題是閘道 192.168.0.1）對到**兩個不同 MAC**，就是欺騙。sender IP==target IP 的 gratuitous reply 來自攻擊者。
3. 之後有一個「victim→閘道 IP」的明文封包，乙太目的地卻是攻擊者 MAC（流量被導走）。讀它的 payload 就拿到被竊的 flag。
</details>

<details><summary>Level 10 — 拆 TLS ClientHello（防禦向）</summary>

1. TCP payload 是一個 TLS record：`type(1)=0x16｜version(2)｜length(2 大端)`，之後是 handshake。
2. handshake：`type(1)=0x01(ClientHello)｜length(3)`，body 依序是 client_version(2)、random(32)、session_id(len 前綴)、cipher_suites(2-byte 長度前綴)、compression(1-byte 長度前綴)、extensions(2-byte 長度前綴)。
3. extensions 是一串 TLV（`type(u16)｜len(u16)｜data`）。SNI 在 type `0x0000`、flag 在廠商 type `0xFF01`。走到它取 data 即可。
</details>

## 練完之後 / Next

- 用真實樣本練同樣的手感：[Wireshark SampleCaptures](https://wiki.wireshark.org/SampleCaptures)、[Malware-Traffic-Analysis.net](https://www.malware-traffic-analysis.net/)（惡意樣本一律在 VM 內）。
- 每題寫三行筆記：卡在哪、怎麼突破、下次先試什麼。
- 進階：把 net4–6 逆出的結構寫成 Wireshark Lua dissector 或 Kaitai `.ksy`，讓它可重複套（見 [`../02-protocol-reverse.md`](../02-protocol-reverse.md) §5）。
- net7–10 練的是**防禦向**手感：看得懂結構，才寫得出對的偵測。接著用真實樣本練同樣的事：[Malware-Traffic-Analysis.net](https://www.malware-traffic-analysis.net/)（惡意流量一律在 VM 內分析）。
- 六個深度模組（M1–M6）皆已建置；延伸方向見各模組頁的「深入」。
- 台灣賽事的 Forensics/封包題型對照見 [`../../exams/knowledge-tool-map.md`](../../exams/knowledge-tool-map.md)。
