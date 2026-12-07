# CTF — Forensics（數位鑑識 / Digital Forensics）

從檔案、封包、記憶體、磁碟映像裡把藏起來的 flag 挖出來。攔封包流程另見 [`../sop/packet-capture-sop.md`](../sop/packet-capture-sop.md)。

## 常見題型 / Common tasks

| 類別 | 說明 |
|---|---|
| **檔案分析** | 檔頭魔術位元組、夾帶檔案、改副檔名 |
| **隱寫 Steganography** | 藏在圖片/音訊的 LSB、metadata、頻譜 |
| **封包 PCAP** | 從網路流量還原檔案/對話/憑證 |
| **記憶體鑑識** | 從 RAM dump 找行程、密碼、注入 |
| **磁碟/檔案系統** | 刪除檔還原、檔案 carving |
| **Metadata** | EXIF、文件內嵌資訊 |

## 核心工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Wireshark / tshark** | 封包分析（必備） | [wireshark.org](https://www.wireshark.org/) |
| **Volatility 3** | 記憶體鑑識框架 | [github](https://github.com/volatilityfoundation/volatility3) |
| **binwalk** | 找/抽夾帶檔案（韌體、圖片內藏） | [github](https://github.com/ReFirmLabs/binwalk) |
| **foremost / scalpel** | 檔案 carving（依檔頭還原） | 內建於 Kali |
| **exiftool** | 讀/改 metadata | [exiftool.org](https://exiftool.org/) |
| **steghide / zsteg / stegsolve** | 隱寫偵測與抽取 | [zsteg](https://github.com/zed-0xff/zsteg) |
| **Aperi'Solve** | 線上一鍵跑多種隱寫分析 | [aperisolve.com](https://www.aperisolve.com/) |
| **Autopsy / Sleuth Kit** | 磁碟鑑識 GUI/CLI | [autopsy.com](https://www.autopsy.com/) · [sleuthkit.org](https://www.sleuthkit.org/) |
| 輔助 | `strings` `file` `xxd` `hexdump` `pngcheck` | 內建 |

## 速查 / Quick approach

1. **萬物先 `file` + `strings` + `binwalk`**：常常 flag 就在字串裡，或有夾帶檔。
2. **圖片**：exiftool 看 metadata → zsteg/stegsolve 看 LSB → Aperi'Solve 一次掃。
3. **PCAP**：Wireshark →「Follow TCP/HTTP Stream」、`File > Export Objects` 抽檔案。
4. **記憶體**：`vol -f dump.raw windows.pslist` 等外掛，找行程/命令列/檔案。
5. **磁碟**：binwalk / foremost carve，或 Autopsy 瀏覽。

## 深入 / Go deeper

- [Volatility 外掛文件](https://volatility3.readthedocs.io/)
- [Wireshark 教學](https://www.wireshark.org/docs/)
- [stego 技巧整理（HackTricks）](https://book.hacktricks.xyz/)
