# CTF — Misc（雜項 / Miscellaneous）

放不進其他類的題目：OSINT、腳本、跳脫沙箱、特殊編碼、程式解謎等。

## 常見題型 / Common tasks

| 類別 | 說明 |
|---|---|
| **OSINT** | 從公開資訊（圖片地點、社群、whois）找線索 |
| **Jail / Sandbox Escape** | 跳脫受限的 Python/Bash/shell 環境 |
| **Scripting / PPC** | 大量運算或互動，要寫程式自動答題 |
| **奇異編碼** | Base 系列、Brainfuck、摩斯、QR/條碼、Esolang |
| **音訊/訊號** | 頻譜藏字、DTMF、SSTV |
| **雜學** | git 歷史、Docker layer、環境變數、區塊鏈入門 |

## 核心工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **CyberChef** | 編碼/解碼/辨識瑞士刀 | [gchq.github.io](https://gchq.github.io/CyberChef/) |
| **Python (pwntools)** | 寫互動/自動化腳本 | [docs](https://docs.pwntools.com/) |
| **exiftool** | 圖片/檔案 metadata（OSINT） | [exiftool.org](https://exiftool.org/) |
| **GTFOBins** | 查某指令能不能跳脫/提權 | [gtfobins.github.io](https://gtfobins.github.io/) |
| **OSINT Framework** | OSINT 工具導覽 | [osintframework.com](https://osintframework.com/) |
| **Audacity / Sonic Visualiser** | 音訊頻譜分析 | [sonicvisualiser.org](https://www.sonicvisualiser.org/) |

## 速查 / Quick approach

- **不明字串**：丟 CyberChef「Magic」自動辨識編碼。
- **Python jail**：找沒被擋的內建（`__builtins__`、`__import__`、`()` 構造），GTFOBins 查指令。
- **大量互動**：用 pwntools 連線自動收發。
- **OSINT**：反查圖片（Google Lens）、看 EXIF 的 GPS、查 whois / 社群足跡；**只用公開資訊，別去打帳號**。
- **音訊**：開頻譜圖（spectrogram）常直接看到字。

## 深入 / Go deeper

- [CyberChef 操作技巧](https://github.com/gchq/CyberChef/wiki)
- [Python sandbox escape 整理（HackTricks）](https://book.hacktricks.xyz/)
- [OSINT 練習 — TraceLabs / OSINT Dojo](https://www.tracelabs.org/)
