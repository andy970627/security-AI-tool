# Forensics — 最難題重解

> 鑑識題的難點在「資料很多、線索很細」：記憶體傾印裡的一條連線、幾千個封包裡的一次外洩、圖片 LSB 的幾十 bytes。能力＝熟練的切片工具 + 知道壞人會把東西藏哪。

## 代表最難題 / Landmark problems（⚪ 僅 writeup 脈絡）
- **記憶體鑑識**：Volatility 跑 process/網路/注入掃描，從 lsass/瀏覽器記憶體撈憑證或 flag；高難題常自訂結構要手寫 plugin。
- **流量綜合**：大 pcap 裡找出 C2 beacon、被隧道化的外洩（DNS/ICMP/HTTPS metadata），再解出被加密/編碼的 payload。
- **檔案雕刻/隱寫**：`binwalk`/`foremost` 雕出夾帶檔，影音/圖片多層隱寫。
- 官方題與解可在 [github.com/google/google-ctf](https://github.com/google/google-ctf) 的 forensics/misc 與各賽 writeup 找到；流量題打法對照本庫 [`../../sop/packet-capture-sop.md`](../../sop/packet-capture-sop.md)。

## 🟢 本機重現 — DNS 外洩 pcap + PNG LSB 隱寫 — [`repro/forensics/`](repro/forensics/)
兩個常見高頻手法做成可完整跑的題（**不依賴 scapy/Wireshark**）：
1. **DNS 子網域外洩**：出題者把 flag 以 hex 切塊，塞進一連串 `NN-<hex>.exfil.evil.corp` 的 DNS 查詢，純手刻寫成 pcap。解題（[`solve_forensics.py`](repro/forensics/solve_forensics.py)）用 `struct` 自己解 pcap→剝 Ethernet/IP/UDP→解 DNS qname→依序號重組。
2. **PNG LSB 隱寫**：flag 位元藏在像素最低位；解題用 PIL/numpy 取 LSB→`packbits`→截到 `\x00` 還原。
- **驗證輸出**：兩路都還原 `FLAG{f0r3ns1cs_dns_exf1l_plus_lsb_st3g0}`。
- **可遷移點**：① 看到規律的 DNS/ICMP 查詢先想「隧道外洩」，把 qname/payload 依序接起來再解碼；② 圖片題先掃 LSB、各通道、各 bit 平面，再看 metadata 與附加資料。

## 高難度 Forensics 判題法
| 證物 | 先用 | 找什麼 |
|---|---|---|
| 記憶體 dump | Volatility3 | pslist/netscan/malfind、憑證、命令列 |
| pcap | Wireshark/tshark、`follow stream` | 異常 DNS/ICMP、明文憑證、夾帶檔 |
| 可疑檔 | `file`/`binwalk`/`foremost` | 夾帶壓縮檔、魔術位元組、雕刻 |
| 圖片/音訊 | `zsteg`/`stegsolve`/頻譜 | LSB、bit 平面、頻譜藏字 |
| 磁碟映像 | Autopsy/Sleuthkit | 刪除檔、時間線、registry |

鑑識延伸見 [`../../sop/forensics-extended.md`](../../sop/forensics-extended.md)、DFIR 見 [`../../sop/dfir-sop.md`](../../sop/dfir-sop.md)。
