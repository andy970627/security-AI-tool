# 逆向底層基礎與學習梯 / RE Foundations & Learning Ladder

> 這一頁是「把逆向深度拉到最高」的地基：要能**流暢讀組語、理解程式在記憶體裡怎麼跑**，才談得上在各種 app 裡找到漏洞點。工具見 [`reverse-engineering.md`](reverse-engineering.md)、流程見 [`../sop/reverse-engineering-sop.md`](../sop/reverse-engineering-sop.md)、找漏洞見 [`../sop/vuln-discovery-from-re-sop.md`](../sop/vuln-discovery-from-re-sop.md)。全程以教育/CTF/授權為前提，見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

## 為什麼要懂底層 / Why low-level first

反編譯器（Ghidra/IDA）給你的是「接近 C 的猜測」，不是真相。要判斷一個 `memcpy` 的長度可不可控、一個溢位能不能被利用、最佳化把邊界檢查吃掉了沒，都得回到**組語、呼叫慣例、記憶體佈局**。這頁列出該建立的概念，以及免費但紮實的學習資源。

## 一、必懂概念 / Core concepts

### CPU 架構 Architecture
| 主題 | 重點 | 為什麼對找漏洞重要 |
|---|---|---|
| **x86-64** | 暫存器（rax/rdi/rsi…）、旗標、定址模式 | 桌面/伺服器目標的底色，讀 disasm 的基本功 |
| **ARM / AArch64**（A32/T32/A64） | 不同暫存器與條件執行、Thumb | 手機與 IoT 幾乎都是 ARM，呼叫慣例不同 |
| 位元組序 Endianness | little/big endian | 韌體/嵌入式載入位址與資料判讀 |

### 呼叫慣例 Calling conventions
辨識「哪個暫存器/堆疊位置是第幾個引數、回傳在哪」，才能把反編譯出的 sink 接回「攻擊者可控的輸入」。
| ABI | 傳參 | 場景 |
|---|---|---|
| **System V AMD64**（Linux/macOS） | rdi, rsi, rdx, rcx, r8, r9 → 其餘上堆疊 | Linux ELF |
| **Microsoft x64** | rcx, rdx, r8, r9 → 其餘上堆疊；shadow space | Windows PE |
| **AAPCS64**（ARM64） | x0–x7 | Android/iOS native、IoT |

### 記憶體佈局 Memory
- **堆疊 Stack**：prologue/epilogue、區域變數、回傳位址、紅區（red zone）。溢位、canary 都在這。
- **堆積 Heap**：glibc **ptmalloc/tcache**、Windows **LFH**。UAF、double-free、堆積整形（heap grooming）與現代利用的核心。

### 檔案格式 Internals
- **ELF**（Linux）：段/節、匯入匯出、重定位、**PLT/GOT**、TLS。
- **PE**（Windows）：匯入表、節、資源、TLS callback（反除錯常用）。
- **Mach-O**（macOS/iOS）：load command、`__objc`/Swift metadata、程式碼簽章、entitlements。

> 載入器行為、hook 點、加殼偵測、攻擊面列舉全都從這裡讀出來。

### 編譯器與最佳化 Compiler & optimization
認得被最佳化後的樣子：inline、向量化、**switch 跳表**、RTTI/**vtable**、name mangling（C++）。這決定你能不能在 stripped binary 裡還原出原始碼層級的結構，也常是「邊界檢查被最佳化掉」的地方。

### 緩解機制 Mitigations（要會辨識，才判斷可利用性）
ASLR、DEP/NX、Stack Canary、**RELRO**（Full/Partial）、CFG/CFI、ARM 的 **PAC/BTI**。用 `checksec` 快速看一個 ELF 開了哪些。

```bash
checksec --file=./target     # pwntools 內含；看 NX/Canary/PIE/RELRO
```

## 二、免費學習梯 / Free learning ladder（由淺到深）

| 資源 | 是什麼／為什麼 | 連結 | 備註 |
|---|---|---|---|
| **Begin.RE** | x86 逆向入門，最低門檻起步 | [begin.re](https://www.begin.re/) | 入門 |
| **OpenSecurityTraining2 (OST2)** | 最紮實的免費結構化課程：Arch1001 x86-64、Arch1002 ARM、Arch2001/2021 C/C++ 去混淆、Dbg 系列（GDB/WinDbg/IDA/Binja）、RE3201 惡意程式、Arch4001 韌體。**深度骨幹首選** | [ost2.fyi](https://ost2.fyi) | 網域是 `ost2.fyi`（舊 `.info` 是 v1 封存） |
| **pwn.college** | ASU 的闖關式 RE＋二進位利用 dojo，瀏覽器內實驗 | [pwn.college](https://pwn.college) | 2025 內容在線 |
| **Azeria Labs** | ARM 組語與 ARM 利用教學的經典（免費系列 1–7） | [azeria-labs.com](https://azeria-labs.com) | ARM 必讀 |
| **RPISEC / MBE** | 大學課程 CSCI 4968：x86 RE→漏洞分析→經典 Linux 利用 | [github](https://github.com/RPISEC/MBE) | ⚠ 停更 ~2021、32-bit/舊緩解；打基礎用 |
| **Nightmare** | 90+ CTF pwn/RE 題＋逐題 writeup | [guyinatuxedo.github.io](https://guyinatuxedo.github.io/) | 進階 CTF 練習 |
| **LiveOverflow** | 直覺導向的二進位利用/逆向影片 | [liveoverflow.com](https://liveoverflow.com) | 建立直覺 |
| **maxkersten.nl** | 免費惡意程式二進位分析課（含 Ghidra 自動化、報告） | [binary-analysis-course](https://maxkersten.nl/binary-analysis-course/) | 惡意分析取向 |
| **OALabs** | 實戰惡意程式 RE（IDA/WinDbg、解殼、C2 設定萃取） | [openanalysis.net](https://www.openanalysis.net/) | 惡意分析取向 |

> 動手練：本庫自製 8 題見 [`../labs/re/`](../labs/re/)，外部進階路線見 [`../labs/re/ladder.md`](../labs/re/ladder.md)。

## 三、建議路線 / Suggested path

```
Begin.RE 熱身 → OST2 Arch1001（x86-64）+ Dbg 系列 → pwn.college 闖關
→ Azeria（ARM，為手機/IoT 鋪路）→ RPISEC/MBE 打漏洞分析基礎
→ Nightmare 練 CTF → 進 sop/vuln-discovery-from-re-sop.md 做漏洞發掘
```

## 深入 / Go deeper
- 書：《Practical Malware Analysis》《Practical Binary Analysis》《The Art of Software Security Assessment》
- 清單：[tylerha97/awesome-reversing](https://github.com/tylerha97/awesome-reversing)（經典、較舊）、[ReversingID/awesome-reversing](https://github.com/ReversingID/awesome-reversing)、[0xor0ne/awesome-list](https://github.com/0xor0ne/awesome-list)
- 論文依據見 [`../references/re-papers.md`](../references/re-papers.md)
