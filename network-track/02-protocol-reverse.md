# M2 · 協定逆向 / Protocol Reverse Engineering（深度）

> 當協定**沒有文件**（私有協定、二進位格式、IoT/嵌入式裝置、遊戲或惡意程式的自訂通訊）時，怎麼只靠流量反推出它的結構與行為。前置能力是 M1（[`01-packet-dissection.md`](01-packet-dissection.md)）——要先能把已知協定拆乾淨，才有辦法逆未知的。
>
> ⚠️ **只逆你自有、或獲授權分析的流量/裝置**；分析惡意樣本一律在隔離 VM（[`../tools/virtualization.md`](../tools/virtualization.md)）。嵌入式/韌體對照見 [`../sop/firmware-re-sop.md`](../sop/firmware-re-sop.md)。

## 0. 心法：逆協定在逆什麼

一個協定要還原的，其實是三件事：

1. **訊息框架（framing）**：一段位元組流怎麼切成一則一則訊息（固定長度？長度前綴？分隔符？magic？）。
2. **欄位結構（fields）**：一則訊息內部怎麼切欄位，每欄的型別、寬度、位元組序（endianness）、意義。
3. **狀態機（state machine）**：訊息之間的順序與因果——握手、請求/回應配對、哪個訊息改變了連線狀態。

逆向的根本手法是**差分分析（differential analysis）**：讓目標做一個已知的小動作、抓流量，只改一個變數再抓一次，比對哪些位元組變了。變的位元組對應你改的語意，不變的是框架/常數。

## 1. 先框架，後欄位 / Find the framing first

拿到一段不明流量，先問「一則訊息到哪結束」。四種常見框架與辨法：

| 框架 | 線索 | 怎麼確認 |
|---|---|---|
| **固定長度** | 每則訊息等長、封包大小規律 | 同類訊息長度恆定 |
| **長度前綴** | 開頭幾個 byte 的數值≈後面剩餘長度 | 找「某欄位值 == 之後位元組數」的關係（大端/小端都試） |
| **分隔符** | 反覆出現的 `\n`、`\x00`、`\r\n` | 用該 byte 切，看切出來是否對齊 |
| **magic + 標頭** | 每則訊息開頭固定幾個 byte | 掃出高頻出現在訊息起點的常數（如 ASCII tag、`0xAA55`） |

> 練習 net4 就是「magic + type + length」框架：先認出每則都以 `RVP1` 開頭，就知道如何切。

## 2. 切欄位與推型別 / Delimit fields & infer types

框架定了，再切訊息內部。工具是差分：

- **固定 vs 變動區**：多抓幾則同類訊息疊起來，**不變的位元組是常數/版本/型別標記**，**變動的是資料/序號/時間/長度**。
- **endianness（位元組序）**：看一個會遞增的欄位（序號、時間戳）。`00 01`→`00 02` 是大端；`01 00`→`02 00` 是小端。
- **整數寬度**：遞增欄位進位時看它橫跨幾個 byte（255→256 時哪個 byte 翻動）。
- **型別推斷**：可列印範圍多半是文字；集中在 0x00–0x1F 多是旗標/列舉；看起來像 Unix 時間（~0x68…大端）的是時間戳；長度欄位＝其值等於後段長度。
- **對齊/填充**：欄位常對齊到 2/4 byte，中間的 `00` 可能是 padding 或保留欄位。

## 3. 長度、型別、校驗和 / Length, type, checksum

這三種欄位最常見也最關鍵：

- **長度欄位**：值隨 payload 長度變化、且等於其後位元組數。找到它，框架就解了（練習 net4）。
- **型別/操作碼（type/opcode）**：小範圍列舉值，決定 payload 怎麼解；同一型別的訊息版面一致。
- **校驗和（checksum）/CRC**：通常在訊息尾端或固定位置，payload 改一個 byte 它就跟著變，但長度不變。辨法：對「payload → 疑似校驗欄」試常見算法——位元組和的低 8 bits、XOR、CRC-16/CRC-32。對上了就能驗證、甚至偽造合法訊息（練習 net5 是「尾端一個 byte＝payload 位元組和」）。

> 校驗和一旦逆出來，還能反過來當**過濾真假封包**的依據：校驗不過的往往是雜訊、重送錯誤或誘餌。

## 4. 重建狀態機 / Reconstruct the state machine

單則訊息看懂後，看訊息**之間**：

1. **分方向**：用五元組/IP 來源把 client→server 與 server→client 分開。
2. **配對請求與回應**：常靠相同的 transaction ID、或時間上的緊鄰一來一回。
3. **排訊息型別的順序**：典型握手像 `HELLO → CHALLENGE → AUTH → GRANT → DATA …`；畫成狀態圖（狀態＋觸發訊息＋轉移）。
4. **找狀態相依**：哪些訊息只在前一步成功後才出現（例：認證通過才給資料）。錯誤/重置訊息（ERROR/RST）標出失敗轉移——別把錯誤路徑的內容當正解（練習 net6 的 `ERROR` 就是誘餌）。

畫得出這張狀態圖，等於拿到了這個協定的「非官方規格書」，之後能寫 client、寫 parser、寫偵測規則。

## 5. 工具 / Tools

| 工具 | 用途 |
|---|---|
| **Wireshark 自訂 dissector（Lua）** | 把逆出來的結構寫成 dissector，讓 Wireshark 幫你逐欄位顯示、驗證假設 |
| **Scapy 自訂 layer** | 定義 `Packet` 子類別與 `fields_desc`，互動式剖析與構造自訂協定 |
| **Kaitai Struct** | 用 `.ksy` 宣告式描述二進位格式，產生多語言 parser、附 Web IDE 視覺化 |
| **CyberChef** | 快速試 endianness、校驗和、編碼、XOR 等「配方」 |
| **二進位 diff（vbindiff / radiff2 / Python）** | 差分分析不同樣本，找變動/不變區 |
| **010 Editor + Templates** | 用樣板套到十六進位、互動標欄位（商業，有替代） |

> 做法：先用 CyberChef/Python 手工驗假設 → 結構穩了寫成 Kaitai `.ksy` 或 Wireshark Lua dissector，讓它可重複套到所有樣本。

## 6. IoT / 嵌入式特例

裝置常用公開但「現場被改過」的協定，先比對標準再找差異：

- 常見底層：**MQTT**（發布/訂閱）、**CoAP**（UDP 上的輕量 REST）、**Modbus/DNP3**（工控，見 [`../tools/ot-ics.md`](../tools/ot-ics.md)）、BLE GATT（[`../tools/bluetooth-rf-sdr.md`](../tools/bluetooth-rf-sdr.md)）。
- **流量 ↔ 韌體雙向對照**：在流量裡卡住時，從韌體裡找封包處理函式（`recv`/`parse` 附近的常數、magic、欄位 offset），兩邊互相印證——這是 M2 和逆向鏈的接點（[`../sop/firmware-re-sop.md`](../sop/firmware-re-sop.md)、[`../sop/vuln-discovery-from-re-sop.md`](../sop/vuln-discovery-from-re-sop.md)）。

## 做中學 / Practice

→ [`labs/README.md`](labs/README.md) 的 **net4–net6**：
- net4 逆出 `magic + type + length` 框架、抽特定型別訊息。
- net5 辨出尾端校驗和、用它挑真封包再依序重組。
- net6 重建握手狀態機，依方向與型別取 flag、避開錯誤路徑誘餌。

全部已在本機驗證可解。

## 深入 / Go deeper

- [Kaitai Struct 文件與格式庫](https://kaitai.io/)、[Wireshark Lua dissector 教學](https://wiki.wireshark.org/Lua/Dissectors)。
- [Scapy — 自訂協定層](https://scapy.readthedocs.io/en/latest/build_dissect.html)。
- 樣本流量練手：[Wireshark SampleCaptures](https://wiki.wireshark.org/SampleCaptures)、[PCAP-based CTF（如 picoCTF forensics）](https://picoctf.org/)。
- 學術/系統化逆向：協定狀態機推斷（protocol state fuzzing／自動化逆向）是研究熱點，延伸見 [`../references/re-papers.md`](../references/re-papers.md)。
